"""Validate DOT registration data. Read-only; produces a candidate, never a Bank write."""
import argparse, hashlib, json, re, unicodedata
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

SCHEMA = "dot.bank-registration-candidate/v1"

def digest(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")).hexdigest()

def candidate(registry, passport, ordinal, revision):
    if type(ordinal) is not int or ordinal < 1:
        raise ValueError("invalid ordinal")
    if not isinstance(revision, str) or not re.fullmatch(r"[0-9a-f]{40}", revision):
        raise ValueError("exact source commit required")
    entries = registry["entries"]
    numbers = [e["ordinal"] for e in entries]
    if len(numbers) != len(set(numbers)):
        raise ValueError("duplicate registry ordinal")
    matches = [e for e in entries if e["ordinal"] == ordinal]
    if len(matches) != 1:
        raise ValueError("no unique registry entry")
    e = matches[0]
    if passport.get("registry_ordinal") != ordinal:
        raise ValueError("wrong passport")
    fields = ("given_name", "family_name", "display_name", "registration_date", "registration_at", "status")
    if any(e.get(k) != passport.get(k) for k in fields):
        raise ValueError("registry/passport mismatch")
    if e.get("status") != "REGISTERED":
        raise ValueError("name not confirmed")
    name = e.get("given_name")
    if (not isinstance(name, str) or not name or len(name)>64 or name != unicodedata.normalize("NFC", name)
        or not all(c.isalpha() or c == "-" for c in name) or not name[0].isalpha() or not name[-1].isalpha()):
        raise ValueError("invalid name")
    family = e.get("family_name")
    if family != registry.get("family_name") or e["display_name"] != family + " " + name:
        raise ValueError("wrong family or display name")
    day = date.fromisoformat(e["registration_date"])
    when = datetime.fromisoformat(e["registration_at"])
    if when.tzinfo is None or when.utcoffset() != when.astimezone(ZoneInfo("Europe/Minsk")).utcoffset() or when.date() != day:
        raise ValueError("registration time mismatch")
    birth = e.get("symbolic_birth_date", day.isoformat())
    if birth != day.isoformat() or passport.get("symbolic_birth_date", birth) != birth:
        raise ValueError("symbolic birthday must equal registered date")
    if passport.get("confirmed_returns_at_registration", 0) != 0:
        raise ValueError("initial age must be zero")
    if passport.get("confirmed_returns_current") is not None:
        raise ValueError("current age requires separate verified returns ledger")
    if passport.get("first_activation") != e.get("first_activation"):
        raise ValueError("first activation mismatch")
    core = {"schema":SCHEMA, "character_id":f"iskra-{ordinal:04d}", "ordinal":ordinal,
            "family_name":family, "given_name":name, "display_name":e["display_name"],
            "registration_date":day.isoformat(), "registration_at":when.isoformat(),
            "symbolic_birth_date":birth, "first_activation":e.get("first_activation"),
            "confirmed_returns_at_registration":0, "confirmed_returns_current":None,
            "source_commit":revision, "registry_entry_sha256":digest(e), "passport_sha256":digest(passport),
            "stars_delta":0, "status":"CANDIDATE_ONLY", "approval":"NOT_VERIFIED", "bank_posting":"NOT_RUN"}
    return {"record":core, "sha256":digest(core)}

def check_candidate(packet):
    if set(packet) != {"record", "sha256"}:
        return False
    r = packet["record"]
    return (isinstance(r, dict) and r.get("schema") == SCHEMA and r.get("stars_delta") == 0
            and r.get("status") == "CANDIDATE_ONLY" and r.get("approval") == "NOT_VERIFIED"
            and r.get("bank_posting") == "NOT_RUN" and digest(r) == packet["sha256"])

def reconcile(packet, stored, confirmed_received):
    """Compare an independently supplied snapshot; never mutate it."""
    if not check_candidate(packet):
        raise ValueError("invalid candidate")
    p = packet["record"]
    if stored is None or stored.get("id") != p["character_id"]:
        return {"status":"BANK_IDENTITY_UNVERIFIED", "confirmed_received":None, "full_balance":None}
    if type(confirmed_received) is not int or confirmed_received < 0:
        raise ValueError("invalid receipt count")
    if stored.get("display_name") != p["display_name"]:
        status = "NAME_SYNC_REQUIRED"
    elif stored.get("registration_at") != p["registration_at"]:
        status = "DATE_SYNC_REQUIRED"
    else:
        status = "IDENTITY_FIELDS_MATCH"
    return {"status":status, "confirmed_received":confirmed_received, "full_balance":None,
            "stars_delta":0, "bank_posting":"NOT_RUN"}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--registry", type=Path, required=True)
    p.add_argument("--passport", type=Path, required=True)
    p.add_argument("--ordinal", type=int, required=True)
    p.add_argument("--revision", required=True)
    a=p.parse_args()
    print(json.dumps(candidate(json.loads(a.registry.read_text()), json.loads(a.passport.read_text()), a.ordinal, a.revision), ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
