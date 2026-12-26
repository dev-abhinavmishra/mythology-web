"""Merge the data modules into final.json (phases, types, sources, entries with citations)."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from check_data import load  # noqa: E402
from data import PHASES, TYPES, REL_LABEL, REL_FAMILY  # noqa: E402
from data.sources import SOURCES, RESULTS_PDFS  # noqa: E402

OUT = ROOT.parents[1] / "final.json"
FIX = ROOT / "src_fix.json"
DROP = ROOT / "drop.json"
ROMAN = json.loads((ROOT / "roman_names.json").read_text(encoding="utf-8"))

ALIASES = {
    "heracles": "herakles", "hercules": "herakles", "allecto": "alecto", "hippomenes": "melanion",
    "peisistratus": "pisistratus", "mount-olympus": "olympus", "mount-caucasus": "caucasus",
    "lake-stymphalus": "stymphalus", "river-anauros": "anaurus", "river-pactolus": "pactolus",
}
PHASE_RANK = {p[0]: i for i, p in enumerate(PHASES)}
REL_FIELDS = ["parents", "children", "foster_parents", "spouse", "siblings", "consorts", "kills", "fights",
              "helps", "tricks", "counterpart", "members", "features", "setting", "at", "blinds"]


def as_list(v):
    if v is None:
        return []
    if isinstance(v, str):
        return [v] if v else []
    if isinstance(v, list):
        return [x for x in v if isinstance(x, str) and x]
    return []


def build():
    loaded, errors = load()
    for m, e in errors:
        print("IMPORT ERROR:", m, e)
    raw = {}
    for m, e in loaded:
        raw[e["key"]] = e
    fix = json.loads(FIX.read_text(encoding="utf-8")) if FIX.exists() else {}
    drop = set(json.loads(DROP.read_text(encoding="utf-8")).get("keys", [])) if DROP.exists() else set()
    # Round 6: book_fix.json restores dropped entries the Morford textbook verifies,
    # adds `book` pages to their citations, and records corrections with the chapter.
    bfix_path = ROOT / "book_fix.json"
    bfix = json.loads(bfix_path.read_text(encoding="utf-8")) if bfix_path.exists() else {}
    drop -= set(bfix.get("restore", []))
    src_add = bfix.get("src_add", {})
    corr_all = bfix.get("corrections", {})
    keys = {k for k in raw if k not in drop}
    extra = json.loads((ROOT / "extra_links.json").read_text(encoding="utf-8")) if (ROOT / "extra_links.json").exists() else {}
    entries = []
    for k in keys:
        e = raw[k]
        if e.get("phase") not in PHASE_RANK or e.get("type") not in dict(TYPES):
            print("SKIP bad type/phase:", k, e.get("type"), e.get("phase"))
            continue
        src = fix.get(k, {}).get("src", e.get("src", {}))
        src = {s: sorted(set(p for p in pages if isinstance(p, int))) for s, pages in src.items() if pages}
        for s, pages in src_add.get(k, {}).items():
            src[s] = sorted(set(src.get(s, []) + [p for p in pages if isinstance(p, int)]))
        # keep only pages that exist in the source's page range
        ranges = {s["key"]: s["pages"] for s in SOURCES}
        src = {s: [p for p in pages if 1 <= p <= ranges.get(s, 0)] for s, pages in src.items()}
        src = {s: pages for s, pages in src.items() if pages}
        if not src:
            continue
        out = {"key": k, "title": e.get("title") or k, "type": e["type"], "phase": e["phase"],
               "order": e.get("order", 500), "tag": e.get("tag", ""), "desc": e.get("desc", ""),
               "src": src}
        if e.get("aka"):
            out["aka"] = as_list(e["aka"])
        roman = e.get("roman") or ROMAN.get(k)
        if roman:
            out["romanName"] = roman
        if e.get("domain"):
            out["domain"] = e["domain"]
        if e.get("group"):
            out["group"] = e["group"]
        if e.get("also"):
            out["also"] = [list(x) for x in e["also"] if isinstance(x, (list, tuple)) and len(x) == 3]
        for f in REL_FIELDS:
            vals = []
            for x in as_list(e.get(f)):
                x = ALIASES.get(x, x)
                if x != k and x in keys and x not in vals:
                    vals.append(x)
            if vals:
                out[f] = vals
        ex = extra.get(k, {})
        for f, vals in ex.items():
            cur = out.get(f, [])
            for v in vals:
                v = ALIASES.get(v, v)
                if v != k and v in keys and v not in cur:
                    cur.append(v)
            out[f] = cur
        kb = e.get("killed_by")
        kb = ALIASES.get(kb, kb) if isinstance(kb, str) else None
        if kb and kb in keys and kb != k:
            out["killed_by"] = kb
        cf = corr_all.get(k)
        if cf:
            for a in cf.get("aka_add", []):
                if a not in out.setdefault("aka", []):
                    out["aka"].append(a)
            for x in cf.get("also_add", []):
                out.setdefault("also", []).append(list(x))
            for f, vals in cf.get("add", {}).items():
                cur = out.get(f, [])
                for v in vals:
                    v = ALIASES.get(v, v)
                    if v != k and v in keys and v not in cur:
                        cur.append(v)
                out[f] = cur
        entries.append(out)
    entries.sort(key=lambda x: (PHASE_RANK[x["phase"]], x["order"], x["title"].lower()))
    for i, e in enumerate(entries, 1):
        e["id"] = i
    return entries


def main():
    entries = build()
    ids = {e["key"]: e["id"] for e in entries}
    data = {
        "meta": {
            "title": "the myth web",
            "subtitle": "gods, heroes and myths, linked",
            "entryCount": len(entries),
            "phases": [{"key": p[0], "name": p[1], "blurb": p[2], "era": p[3]} for p in PHASES],
            "types": [{"key": t[0], "name": t[1]} for t in TYPES],
            "sources": [{"key": s["key"], "short": s["short"], "file": s["file"], "folder": s["folder"], "pages": s["pages"]} for s in SOURCES],
            "notSources": [{"file": r[0], "pages": r[1], "note": r[2]} for r in RESULTS_PDFS],
        },
        "entries": entries,
    }
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    from collections import Counter
    print("final.json:", len(entries), "entries")
    print("by type:", dict(Counter(e["type"] for e in entries)))
    print("by phase:", dict(Counter(e["phase"] for e in entries)))
    src_count = Counter(s for e in entries for s in e["src"])
    print("by source:", dict(src_count))
    print("entries with romanName:", sum(1 for e in entries if e.get("romanName")))


if __name__ == "__main__":
    main()
