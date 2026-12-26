"""Check one myth module before the full build.

Usage: python .freebuff/extract/myths/check_module.py .freebuff/extract/myths/<file>.py
Prints the same errors and warnings as build_myths.py for the myths in that module.
"""
import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXTRACT = HERE.parent
ROOT = EXTRACT.parents[1]
sys.path.insert(0, str(EXTRACT))
sys.path.insert(0, str(EXTRACT / "myths"))
import build_myths as B  # noqa: E402
from data.sources import SOURCES  # noqa: E402


def main():
    if len(sys.argv) < 2:
        print("usage: check_module.py <module.py> [more.py]")
        return 2
    manifest = json.loads((EXTRACT / "manifest.json").read_text(encoding="utf-8"))
    final = json.loads((ROOT / "final.json").read_text(encoding="utf-8"))
    B.src_meta.update({s["key"]: s for s in SOURCES})
    texts = B.read_texts(manifest)
    recs = {}
    for path in sys.argv[1:]:
        f = Path(path)
        if not f.is_absolute():
            f = (ROOT / path) if (ROOT / path).exists() else (Path.cwd() / path)
        spec = importlib.util.spec_from_file_location("chk_" + f.stem, f)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        recs.update(getattr(mod, "MYTHS", {}))
    errors, warnings, missing = B.validate(recs, final["entries"], texts, partial=True)
    print("records:", len(recs), "| errors:", len(errors), "| warnings:", len(warnings))
    for x in warnings[:20]:
        print("  WARN", x)
    for x in errors[:80]:
        print("  ERROR", x)
    words = sum(sum(len(s.get("text", "").split()) for s in r.get("sections", [])) for r in recs.values())
    print("sections:", sum(len(r.get("sections", [])) for r in recs.values()), "| words:", words)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
