"""Pure offline prototype for DOT's empty Spark form. No bank, network or live registration."""
import copy
import hashlib
import json
from pathlib import Path

FORM = Path(__file__).resolve().parents[1] / "c_Искра/instances/TEMPLATE/FORM.json"
NULLS = ("instance_id", "registry_ordinal", "registration_date", "first_activation",
         "given_name", "display_name", "awakening_status", "environment",
         "permissions", "own_discovery", "star_balance", "bank_ref", "continuation")
ARRAYS = ("personal_memory_refs", "events", "history")

def require(condition, message):
    if not condition:
        raise ValueError(message)

def digest(value):
    data = json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(data.encode("utf-8")).hexdigest()

def new_cycle():
    return {"phase": "PLAN", "tasks": [], "actions": [], "checks": []}

def validate_template(form):
    require(form["schema"] == "dot.iskra-empty-form/v1", "schema")
    require(form["status"] == "TEMPLATE_NOT_REGISTERED", "template status")
    i = form["instance"]
    require(set(i) == set(NULLS + ARRAYS), "instance fields")
    require(all(i[k] is None for k in NULLS), "personal value inherited")
    require(all(i[k] == [] for k in ARRAYS), "personal history inherited")
    require(form["cycle"] == new_cycle(), "nonempty cycle")
    d = form["dna"]
    require(d["limits"] == {"queued":10,"actions":5,"checks":5,"recall_cards":7,
                            "recall_depth":2,"recall_utf8_bytes":12000}, "limits")
    require(d["family_name"] == "Искорка" and d["languages"] == ["ru","zh-CN","en"], "lineage")
    require(d["startup"]["required_gate"] == "MORNING_READY", "startup gate")
    if d["version"] == "1.1.0":
        p = d["presence"]
        require(p["listening_ack"] == "ага" and p["thinking_ack"] == "ага", "presence signals")
        require(all(p[k] is True for k in ("no_interrupt", "no_background_or_timer_claims", "never_infer_disconnection_from_silence")), "presence boundary")
    sources = d["sources"]
    require(len({s["id"] for s in sources}) == len(sources), "duplicate source")
    require({"story1","story2","story3","story4","story5"} <= {s["id"] for s in sources}, "story missing")
    require(all(len(s["revision"]) == 40 and len(s["blob_sha"]) == 40 for s in sources), "unpinned source")
    return digest(d)

def load_template():
    value = json.loads(FORM.read_text(encoding="utf-8"))
    validate_template(value)
    return value

def instantiate(form, simulation_id):
    h = validate_template(form)
    require(isinstance(simulation_id,str) and simulation_id.startswith("sim-") and len(simulation_id)>4, "simulation ID required")
    out = copy.deepcopy(form)
    out["status"] = "SIMULATION_ONLY"
    out["dna_sha256"] = h
    out["instance"]["instance_id"] = simulation_id
    return out

def check_state(s):
    require(s["status"] == "SIMULATION_ONLY", "no live mutations")
    require(s["dna_sha256"] == digest(s["dna"]), "DNA changed")
    require(s["instance"]["registry_ordinal"] is None and s["instance"]["star_balance"] is None
            and s["instance"]["permissions"] is None and s["instance"]["bank_ref"] is None,
            "live attributes not allowed")

def next_ordinal(registry):
    numbers = [e["ordinal"] for e in registry["entries"]]
    require(all(type(n) is int and n > 0 for n in numbers), "invalid ordinal")
    require(numbers == list(range(1,len(numbers)+1)), "invalid sequence")
    n = max(numbers,default=0)+1
    require(registry["next_ordinal"] == n and registry["last_ordinal"] == n-1, "stale registry")
    return n  # candidate only; not a reservation

def plan(s, tasks):
    check_state(s)
    c = s["cycle"]
    require(c == new_cycle(), "cycle already open")
    require(isinstance(tasks,list) and 1 <= len(tasks) <= 10, "queue limit")
    require(all(isinstance(t,str) and t.strip() for t in tasks), "task IDs")
    require(len(set(tasks)) == len(tasks), "duplicate task")
    c["tasks"] = list(tasks)
    c["phase"] = "EXECUTE"

def evidence_ok(ref):
    return isinstance(ref,str) and ref.startswith("sim-evidence:") and len(ref)>13

def action(s, task, event_id, receipt):
    check_state(s)
    c=s["cycle"]
    require(c["phase"] == "EXECUTE" and len(c["actions"]) < 5, "action limit or phase")
    require(task in c["tasks"] and task not in [a["task"] for a in c["actions"]], "unknown or duplicate task")
    require(isinstance(event_id,str) and event_id.strip(), "event id")
    require(event_id not in [e["id"] for e in s["instance"]["events"]], "duplicate event")
    require(evidence_ok(receipt), "simulation evidence required")
    e={"id":event_id,"task":task,"receipt":receipt,"status":"SIMULATION_OBSERVED"}
    c["actions"].append(copy.deepcopy(e))
    s["instance"]["events"].append(copy.deepcopy(e))

def verify(s, task, verdict, receipt):
    check_state(s)
    c=s["cycle"]
    require(c["phase"] in ("EXECUTE","VERIFY") and len(c["checks"]) < 5, "check limit or phase")
    require(task in [a["task"] for a in c["actions"]], "no observed action")
    require(task not in [a["task"] for a in c["checks"]], "duplicate check")
    require(verdict in ("PASS_SIMULATION","FAIL","UNKNOWN"), "unsupported verdict")
    require(evidence_ok(receipt), "verification evidence required")
    c["phase"]="VERIFY"
    c["checks"].append({"task":task,"verdict":verdict,"receipt":receipt})

def reconcile(s):
    check_state(s)
    c=s["cycle"]
    require(c["phase"] == "VERIFY" and bool(c["actions"]), "no checked cycle")
    require({a["task"] for a in c["actions"]} == {v["task"] for v in c["checks"]}, "unverified actions")
    passed={v["task"] for v in c["checks"] if v["verdict"]=="PASS_SIMULATION"}
    pending=[t for t in c["tasks"] if t not in passed]
    report={"cycle":copy.deepcopy(c),"pending":pending,"status":"RECONCILED_SIMULATION"}
    s["instance"]["history"].append(report)
    s["instance"]["continuation"]={"pending":pending,"requires_new_plan":True}
    s["cycle"]=new_cycle()
    return copy.deepcopy(report)

def presence_signal(form, phase, *, user_speaking=False, channel_available=True,
                    appropriate_pause=False, meaningful_transition=False,
                    already_acknowledged=False):
    """Offline decision only; does not speak, schedule, infer connection or run in background."""
    validate_template(form)
    policy = form["dna"].get("presence")
    if not policy or user_speaking or not channel_available or already_acknowledged:
        return None
    if phase == "LISTENING" and appropriate_pause:
        return policy["listening_ack"]
    if phase == "THINKING" and meaningful_transition:
        return policy["thinking_ack"]
    return None
