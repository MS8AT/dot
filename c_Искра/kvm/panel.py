"""Two local tool identities and an isolated web training field. Python 3.10+."""
from collections import deque
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import RLock, Thread, Timer
import argparse
import json
import os
import secrets
import sys
import time
import webbrowser

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import agent

HOST, PORT = "127.0.0.1", 18777
ORIGIN = f"http://{HOST}:{PORT}"
TYPES = {"html": "text/html; charset=utf-8", "svg": "image/svg+xml",
         "js": "text/javascript; charset=utf-8", "css": "text/css; charset=utf-8"}
ASSETS = ("index.html", "panel.css", "panel.js", "magic.js", "flake.js",
          "moroz.svg", "sneg.svg", "winter.svg")
ROLES = ("moroz", "sneg")
HUMAN = "human"
EXTRA = {"move": {"x", "y"}, "press": set(), "scroll": {"direction"},
         "grant": {"role"}, "take": set(), "pass": set(), "release": set(),
         "resume": set(), "demo": set()}
DEMO = (("moroz", "move", {"x": 50, "y": 56}),
        ("moroz", "press", {}), ("moroz", "scroll", {"direction": "down"}),
        ("moroz", "pass", {}), ("sneg", "move", {"x": 68, "y": 45}),
        ("sneg", "scroll", {"direction": "up"}), ("sneg", "release", {}))


def indicator(source):
    """Read only the three public indicator fields. The path is a startup option."""
    if source is None:
        return "stand"
    try:
        with source.open("rb") as f:
            row = json.loads(f.read(4097))
        when = datetime.fromisoformat(row["utc"].replace("Z", "+00:00"))
        if not -2 <= (datetime.now(timezone.utc) - when).total_seconds() <= 3:
            return "unknown"
        if row["visible"] is True and row["stage"] in ("moving", "arrived"):
            return "visible"
        return "hidden" if row["visible"] is False else "unknown"
    except (ValueError, TypeError, OSError, AttributeError, KeyError, RecursionError):
        return "unknown"


class Field:
    def __init__(self, path=None, clock=time.monotonic):
        self.path, self.clock, self.lock = path, clock, RLock()
        self.keys = {r: secrets.token_hex(32) for r in ROLES}
        self.demo_keys = {r: secrets.token_hex(32) for r in ROLES}
        self.session = secrets.token_hex(6)
        self.owner, self.turn, self.stopped = HUMAN, 1, False
        self.row, self.presses, self.x, self.y = 11, 0, 50, 56
        self.seq, self.events = 0, deque(maxlen=18)
        self.until = self.last_panel = 0
        self.demo = None
        self.record(HUMAN, "start")

    def record(self, who, action, **details):
        self.seq += 1
        self.events.append(dict(id=self.seq, role=who, action=action, turn=self.turn,
                                utc=datetime.now(timezone.utc).strftime("%H:%M:%S"),
                                x=self.x, y=self.y, row=self.row, **details))

    def transfer(self, role):
        self.turn += 1
        self.owner = role
        self.until = self.clock() + 60 if role != HUMAN else 0
        if role == HUMAN:
            self.demo = None

    def check(self):
        if self.owner != HUMAN and (self.clock() >= self.until or
                                     self.clock() - self.last_panel > 5):
            old = self.owner
            self.transfer(HUMAN)
            self.record(old, "timeout")

    def state(self):
        return dict(session=self.session, owner=self.owner, turn=self.turn, stopped=self.stopped,
                    row=self.row, presses=self.presses, x=self.x, y=self.y,
                    events=list(self.events), seq=self.seq, demo=self.demo is not None,
                    seconds=max(0, int(self.until - self.clock() + .99)),
                    indicator=indicator(self.path))

    def process(self, who, data, internal=False):
        with self.lock:
            self.check()
            if who == HUMAN:
                self.last_panel = self.clock()
            def reply(code=200, message=None):
                return code, dict(ok=code == 200, state=self.state(), error=message)

            if not isinstance(data, dict) or who not in (HUMAN, *ROLES):
                return reply(400, "Неверный запрос.")
            if data == {"action": "status"}:
                return reply()
            if who in ROLES and (self.demo is not None) != internal:
                return reply(409, "У показа отдельный ход.")
            if who == HUMAN and data == {"action": "stop"}:
                self.stopped = True
                self.transfer(HUMAN)
                self.record(HUMAN, "stop")
                return reply()
            op = data.get("action")
            if (not isinstance(op, str) or op not in EXTRA or
                    set(data) != EXTRA[op] | {"action", "turn"} or type(data.get("turn")) is not int):
                return reply(400, "Проверь команду и её параметры.")
            if data["turn"] != self.turn:
                return reply(409, "Ход уже сменился.")
            if op == "resume" and who == HUMAN and self.stopped:
                self.stopped = False
                self.transfer(HUMAN)
            elif self.stopped:
                return reply(409, "Поле остановлено.")
            elif who == HUMAN and op == "take":
                self.transfer(HUMAN)
            elif who == HUMAN and op in ("grant", "demo"):
                if self.owner != HUMAN:
                    return reply(409, "Сначала верни ход себе.")
                role = data.get("role", "moroz")
                if role not in ROLES:
                    return reply(400, "Роль не найдена.")
                if op == "demo":
                    self.row = 11
                    self.demo = object()
                self.transfer(role)
                self.record(who, op, target=role)
                if op == "demo":
                    Thread(target=self.play, args=(self.demo, self.turn), daemon=True).start()
                return reply()
            elif self.owner != who:
                return reply(409, "Ход у другого участника.")
            elif op in ("pass", "release") and who in ROLES:
                role = HUMAN if op == "release" else ROLES[1 - ROLES.index(who)]
                self.transfer(role)
                self.record(who, op, target=role)
                return reply()
            elif op == "move":
                if any(type(data[k]) is not int or not 0 <= data[k] <= 100 for k in ("x", "y")):
                    return reply(400, "Нужны целые координаты от 0 до 100.")
                self.x, self.y = data["x"], data["y"]
            elif op == "press":
                self.presses += 1
            elif op == "scroll" and data["direction"] in ("up", "down"):
                before = self.row
                self.row = min(99, max(1, self.row + (1 if data["direction"] == "down" else -1)))
                self.record(who, op, direction=data["direction"], before=before)
                return reply()
            else:
                return reply(409, "Эта команда недоступна.")
            self.record(who, op)
            return reply()

    def play(self, run, turn):
        # Use the same authenticated loopback interface as an external role.
        # Pin every step to this run's turn, even if a new demo starts during I/O.
        for who, action, args in DEMO:
            time.sleep(.97 if action in ("pass", "scroll", "release") else .66)
            with self.lock:
                self.check()
                if self.demo is not run or self.turn != turn or self.owner != who:
                    return
            result = agent._post(self.demo_keys[who], dict(action=action, turn=turn, **args))
            if not result["ok"]:
                with self.lock:
                    if self.demo is run:
                        self.transfer(HUMAN)
                        self.record(who, "cancel")
                return
            turn = result["state"]["turn"]


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *_):
        pass

    def setup(self):
        super().setup()
        self.connection.settimeout(4)

    def send(self, status, obj, mime="application/json"):
        body = obj if isinstance(obj, bytes) else agent.encode(obj).encode()
        self.send_response(status)
        self.send_header("Content-Type", mime)
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Content-Security-Policy",
                         "default-src 'self'; object-src 'none'; frame-ancestors 'none'; "
                         "form-action 'none'; base-uri 'none'")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.end_headers()
        self.wfile.write(body)

    def valid_host(self):
        return self.headers.get_all("Host") == [f"{HOST}:{PORT}"]

    def refuse(self, status=403):
        self.send(status, {"ok": False, "error": "Запрос отклонён."})

    def do_GET(self):
        if not self.valid_host():
            return self.refuse()
        name = "index.html" if self.path == "/" else self.path[1:]
        if name not in ASSETS:
            return self.refuse(404)
        file = ROOT / "static" / name
        if file.resolve() != file or not file.is_file():
            return self.refuse(404)
        self.send(200, file.read_bytes(), TYPES[file.suffix[1:]])

    def do_POST(self):
        if (not self.valid_host() or "Transfer-Encoding" in self.headers or
                self.headers.get_all("Content-Type") != ["application/json"] or
                len(self.headers.get_all("Content-Length", [])) != 1):
            return self.refuse()
        field = self.server.field
        internal = False
        if self.path == "/api/panel" and self.headers.get_all("Origin") == [ORIGIN] and \
                self.headers.get_all("X-Iskra") == ["panel"]:
            who = HUMAN
        elif self.path == "/api/agent" and "Origin" not in self.headers:
            auth = self.headers.get("Authorization", "")
            who = next((r for r in ROLES if auth.isascii() and
                        secrets.compare_digest(auth, "Bearer " + field.keys[r])), None)
            if not who:
                who = next((r for r in ROLES if auth.isascii() and
                            secrets.compare_digest(auth, "Bearer " + field.demo_keys[r])), None)
                internal = True
            if not who:
                return self.refuse()
        else:
            return self.refuse()
        try:
            length = int(self.headers["Content-Length"])
            if not 0 < length <= 1024:
                return self.refuse(400)
            data = json.loads(self.rfile.read(length).decode(), object_pairs_hook=agent.unique_names)
        except (ValueError, RecursionError):
            return self.refuse(400)
        if who == HUMAN and data == {"action": "shutdown"}:
            self.send(*field.process(HUMAN, {"action": "stop"}))
            Thread(target=self.server.shutdown, daemon=True).start()
            return
        self.send(*field.process(who, data, internal))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--no-open", action="store_true")
    parser.add_argument("--indicator", type=Path)
    args = parser.parse_args()
    local = ROOT / "local"
    local.mkdir(mode=0o700, exist_ok=True)
    if local.resolve() != local:
        raise SystemExit("Проверьте папку local.")
    try:
        server = ThreadingHTTPServer((HOST, PORT), Handler)
    except OSError:
        print("Порт уже занят. Проверьте запущенную панель.")
        return 1
    with server:
        field = server.field = Field(args.indicator)
        generated = []
        try:
            for role, key in field.keys.items():
                path = local / (role + ".key")
                tmp = local / (secrets.token_hex(12) + ".tmp")
                with os.fdopen(os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), "w") as f:
                    f.write(key)
                tmp.replace(path)
                generated.append(path)
            print(ORIGIN, flush=True)
            if not args.no_open:
                Timer(.3, webbrowser.open, args=(ORIGIN,)).start()
            server.serve_forever(poll_interval=.25)
        except KeyboardInterrupt:
            pass
        finally:
            for path in generated:
                path.unlink(missing_ok=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
