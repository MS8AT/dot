"""python -IBX utf8 dual_mcp.py <папка с agent.py>. Требуется отдельная запущенная панель."""

import json
import subprocess
import sys
from contextlib import contextmanager
from datetime import timezone, datetime
from http.client import HTTPConnection
from pathlib import Path
from threading import Timer

TOOLS = {"winter_" + a for a in ("status", "move", "press", "scroll", "pass", "release")}
REPORT = {"ok": False, "mcp": {}, "steps": []}


def check(condition, label):
    if not condition:
        raise AssertionError(label)


def snapshot(data):
    # В отчёт проходят только проверенные значения этих пяти полей.
    s = data["state"]
    check(s["owner"] in ("human", "moroz", "sneg"), "owner")
    check(type(s["stopped"]) is bool, "stopped")
    check(all(type(s[k]) is int for k in ("turn", "row", "presses")), "counters")
    return {k: s[k] for k in ("owner", "turn", "row", "presses", "stopped")}


def record(step, data, accepted):
    check(data.get("ok") is accepted, "acceptance")
    state = snapshot(data) if accepted or "state" in data else None
    REPORT["steps"].append({"step": step, "accepted": accepted, "state": state})
    return state


@contextmanager
def client(script, role):
    REPORT["stage"] = role + ".initialize"
    proc = subprocess.Popen([sys.executable, "-IBX", "utf8", str(script), role],
                            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    ident = 0

    def rpc(method, **params):
        nonlocal ident
        message = {"jsonrpc": "2.0", "method": method, "params": params}
        notify = method == "notifications/initialized"
        if not notify:
            ident += 1
            message["id"] = ident
        proc.stdin.write(json.dumps(message).encode() + b"\n")
        proc.stdin.flush()
        if notify:
            return
        watchdog = Timer(10, proc.kill)
        watchdog.start()
        try:
            reply = json.loads(proc.stdout.readline(1_048_576))
        finally:
            watchdog.cancel()
        check(reply["jsonrpc"] == "2.0" and reply["id"] == ident and "result" in reply, "rpc")
        return reply["result"]

    def tool(action, accepted=True, **args):
        if action != "status" and "turn" not in args:
            args["turn"] = tool("status")["turn"]
        step = REPORT["stage"] = role + "." + action
        reply = rpc("tools/call", name="winter_" + action, arguments=args)
        check(reply["isError"] is (not accepted), "tool_outcome")
        data = json.loads(reply["content"][0]["text"])
        return record(step, data, accepted)

    try:
        info = rpc("initialize", protocolVersion="2025-06-18", capabilities={},
                   clientInfo={"name": "winter-test", "version": "1.0"})
        check(info["serverInfo"]["name"] == "winter-" + role, "profile")
        check(info["protocolVersion"] == "2025-06-18" and "tools" in info["capabilities"], "protocol")
        rpc("notifications/initialized")
        REPORT["stage"] = role + ".tools/list"
        names = [t["name"] for t in rpc("tools/list")["tools"]]
        check(len(names) == len(TOOLS) and set(names) == TOOLS, "tools")
        REPORT["mcp"][role] = {"initialized": True, "tools": sorted(names)}
        yield tool
    finally:
        try:
            proc.stdin.close()
            proc.wait(timeout=3)
        except (OSError, subprocess.TimeoutExpired):
            proc.kill()
            proc.wait()
        finally:
            proc.stdout.close()


def panel(action, accepted=True, **fields):
    if action not in ("status", "stop"):
        fields["turn"] = panel("status")["turn"]
    step = REPORT["stage"] = "panel." + action
    conn = HTTPConnection("127.0.0.1", 18777, timeout=3)
    try:
        conn.request("POST", "/api/panel", json.dumps({"action": action, **fields}),
                     {"Origin": "http://127.0.0.1:18777", "Content-Type": "application/json", "X-Iskra": "panel"})
        response = conn.getresponse()
        check(response.status in ((200,) if accepted else (200, 400, 403, 409)), "panel_http")
        return record(step, json.loads(response.read(1_048_576)), accepted)
    finally:
        conn.close()


def run(script):
    with client(script, "moroz") as moroz, client(script, "sneg") as sneg:
        start = moroz("status")
        check(sneg("status") == start == panel("status"), "same_initial_state")
        check(start["owner"] == "human" and not start["stopped"] and start["row"] == 11, "initial_state")
        grant = panel("grant", role="moroz")
        check(grant["owner"] == "moroz", "grant")
        check(moroz("move", x=50, y=56)["owner"] == "moroz", "move")
        pressed = moroz("press")
        check(pressed["presses"] == start["presses"] + 1 and pressed["row"] == 11, "one_press")
        check(moroz("scroll", direction="down")["row"] == 12, "scroll_down")
        passed = moroz("pass")
        check(passed["owner"] == "sneg", "pass")
        moroz("press", accepted=False)
        check(moroz("status") == passed == sneg("status"), "former_owner_blocked")
        check(sneg("scroll", direction="up")["row"] == 11, "scroll_up")
        check(sneg("release")["owner"] == "human", "release")
        stopped = panel("stop")
        check(stopped["stopped"] and stopped["owner"] == "human", "stop")
        sneg("press", accepted=False)
        panel("grant", accepted=False, role="moroz")
        check(panel("status") == stopped, "blocked_while_stopped")
        end = panel("resume")
        check(not end["stopped"] and end["owner"] == "human", "resume")
        check(panel("grant", role="moroz")["owner"] == "moroz", "grant_again")
        moroz("press", turn=grant["turn"], accepted=False)
        end = moroz("release")
        check(end["presses"] == pressed["presses"] and end["row"] == 11, "final_counters")
        check(moroz("status") == end == sneg("status"), "same_final_state")


if __name__ == "__main__":
    REPORT.update(start_utc=datetime.now(timezone.utc).isoformat(), stage="setup")
    try:
        run(Path(sys.argv[1]).resolve() / "agent.py")
        REPORT.update(ok=True, stage="done")
    except Exception as exc:
        REPORT["error"] = str(exc) if isinstance(exc, AssertionError) else type(exc).__name__
    REPORT["end_utc"] = datetime.now(timezone.utc).isoformat()
    print(json.dumps(REPORT, ensure_ascii=False))
    raise SystemExit(0 if REPORT["ok"] else 1)
