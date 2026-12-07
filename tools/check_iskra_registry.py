"""Validate the Spark registry and calculate the next ordinal without writing."""
import argparse
import datetime
import json
import pathlib
import re

root = pathlib.Path(__file__).resolve().parents[1] / "c_Искра" / "instances"
registry = json.loads((root / "registry.json").read_text(encoding="utf-8"))
def validate():
    assert registry["language_order"] == ["ru", "zh-CN", "en"]
    assert registry["first_ordinal"] == 1
    entries = registry["entries"]
    numbers = [e["ordinal"] for e in entries]
    assert all(type(n) is int and n >= 1 for n in numbers)
    assert numbers == list(range(1, len(numbers) + 1)), "Non-sequential or duplicate registry numbers"
    for e in entries:
        date = datetime.date.fromisoformat(e["registration_date"])
        assert e["family_name"] == registry["family_name"]
        pending = e.get("status") == "REGISTERED_NAME_PENDING"
        if pending:
            assert e["given_name"] is None and e["display_name"] == e["family_name"]
            suffix = registry["pending_name_folder_suffix"]
            assert suffix == "БезИмени"
        else:
            assert e["status"] == "REGISTERED"
            assert isinstance(e["given_name"], str) and re.fullmatch(r"[\w-]+", e["given_name"]) and "_" not in e["given_name"]
            assert e["given_name"] != registry.get("pending_name_folder_suffix")
            suffix = e["given_name"]
        name = f'{e["ordinal"]:04d}_{date:%Y_%m_%d}_{e["family_name"]}_{suffix}'
        assert name == e["folder"], "Folder pattern mismatch"
        directory = root / name
        assert directory.is_dir()
        for f in ("README.md", "variables.json", "JOURNAL.md"):
            assert (directory / f).is_file(), f"Missing {name}/{f}"
        v = json.loads((directory / "variables.json").read_text(encoding="utf-8"))
        assert v["registry_ordinal"] == e["ordinal"]
        for k in ("registration_date", "family_name", "given_name", "display_name"):
            assert v[k] == e[k], f"{name}: {k} mismatch"
        assert v["language_order"] == registry["language_order"]
        if pending:
            assert v.get("status") == "REGISTERED_NAME_PENDING"
            assert v["display_name"] == v["family_name"]
        else:
            assert v["display_name"] == f'{v["family_name"]} {v["given_name"]}'
    assert set(p.name for p in root.iterdir() if p.is_dir() and re.match(r"^\d+_", p.name)) == {e["folder"] for e in entries}
    last = max(numbers, default=0)
    assert registry["last_ordinal"] == last
    assert registry["next_ordinal"] == last + 1
    return last + 1

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--next", action="store_true")
    args = parser.parse_args()
    next_ordinal = validate()
    print(f"{next_ordinal:04d}" if args.next else f"PASS: registry valid; next={next_ordinal:04d}")
