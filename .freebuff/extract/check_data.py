"""Quick data sanity check: imports all data modules, reports duplicates and unknown link targets."""
import importlib, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

MODULES = sorted(q.stem for q in (ROOT / "data").glob("*.py") if q.stem not in ("__init__", "sources"))


REF_FIELDS = ["parents", "spouse", "siblings", "consorts", "kills", "fights", "helps", "tricks",
              "counterpart", "setting", "at", "features", "children", "members", "killed_by",
              "blinds", "foster_parents"]


def load():
    entries, errors = [], []
    for m in MODULES:
        try:
            mod = importlib.import_module("data." + m)
        except ModuleNotFoundError as ex:
            if ex.name == "data." + m:
                continue
            errors.append((m, type(ex).__name__ + ": " + str(ex)))
            continue
        except Exception as ex:  # noqa: BLE001
            errors.append((m, type(ex).__name__ + ": " + str(ex)))
            continue
        entries += [(m, e) for e in mod.ENTRIES if isinstance(e, dict)]
    return entries, errors


def main():
    entries, errors = load()
    for m, e in errors:
        print("IMPORT ERROR", m, e)
    keys = {}
    dups = []
    for m, e in entries:
        k = e["key"]
        if k in keys:
            dups.append(k + " (" + keys[k] + " / " + m + ")")
        keys[k] = m
    missing = {}
    for m, e in entries:
        for f in REF_FIELDS:
            v = e.get(f)
            vals = [v] if isinstance(v, str) else (v if isinstance(v, list) else [])
            for x in vals:
                if isinstance(x, str) and x not in keys and x not in ("god", "hero", "monster", "place", "myth", "group"):
                    missing.setdefault(x, []).append(e["key"] + "." + f)
    print("modules ok:", len({m for m, _ in entries}), "entries:", len(entries))
    print("duplicate keys:", len(dups))
    for d in dups:
        print("  DUP", d)
    print("missing targets:", len(missing))
    for k in sorted(missing):
        print("  MISSING", k, "<-", ", ".join(missing[k][:4]))
    if "--json" in sys.argv:
        print(json.dumps({"entries": len(entries)}))


if __name__ == "__main__":
    main()
