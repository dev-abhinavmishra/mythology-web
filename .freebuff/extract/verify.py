"""Verify final.json, links.json and myths.json: citations, pages, links, coverage.

Prints a report and exits 1 on hard errors (entries without sources, bad links,
myths with broken links or missing keys).
"""
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
M = ROOT.parents[1]
from fix_sources import load_texts, keywords, page_has  # noqa: E402


def check_myths(final, myths, errors):
    by = {e["key"]: e for e in final["entries"]}
    myth_entries = {e["key"] for e in final["entries"] if e["type"] == "myth"}
    recs = myths.get("myths", {})
    cycles = {c["key"]: c for c in myths.get("meta", {}).get("cycles", [])}
    missing = sorted(myth_entries - set(recs))
    extra = sorted(set(recs) - myth_entries)
    if missing:
        errors.append("myths: no retelling for " + ", ".join(missing[:10]))
    if extra:
        errors.append("myths: records for unknown keys " + ", ".join(extra[:10]))
    sections = words = links_checked = 0
    import re
    link_re = re.compile(r"\[\[([^\[\]|]+)(?:\|([^\[\]]*))?\]\]")
    for k, m in recs.items():
        e = by.get(k)
        if not e or e["type"] != "myth":
            continue
        if m.get("cycle") not in cycles:
            errors.append(k + ": bad cycle " + str(m.get("cycle")))
        elif k not in cycles[m["cycle"]]["myths"]:
            errors.append(k + ": not listed in cycle " + m["cycle"])
        if not m.get("hook"):
            errors.append(k + ": no hook")
        if not m.get("sections"):
            errors.append(k + ": no sections")
        cast = {c[0] for c in m.get("cast", [])}
        if not cast:
            errors.append(k + ": no cast")
        for ck in m.get("cast", []):
            if ck[0] not in by:
                errors.append(k + ": cast key not an entry: " + ck[0])
        for lk in m.get("lead", []):
            if lk not in by:
                errors.append(k + ": lead key not an entry: " + lk)
            elif lk not in cast:
                errors.append(k + ": lead " + lk + " not in cast")
        for pk in m.get("places", []):
            if pk not in by:
                errors.append(k + ": place key not an entry: " + pk)
        for t in m.get("terms", []):
            if t[0] not in by:
                errors.append(k + ": term key not an entry: " + t[0])
        texts = [s.get("text", "") for s in m.get("sections", [])] + [v.get("text", "") for v in m.get("variants", [])]
        for tx in texts:
            for mm in link_re.finditer(tx):
                links_checked += 1
                if mm.group(1).strip() not in by:
                    errors.append(k + ": link to unknown key " + mm.group(1).strip())
                if mm.group(1).strip() == k:
                    errors.append(k + ": links to itself")
            if tx.count("[[") != len(link_re.findall(tx)):
                errors.append(k + ": bad [[link]] markup")
        if not m.get("citations"):
            errors.append(k + ": no source citations")
        for c in m.get("citations", []):
            if c["key"] not in [s["key"] for s in final["meta"]["sources"]]:
                errors.append(k + ": unknown source " + c["key"])
            for p in c.get("pages", []):
                if not isinstance(p, int) or p < 1:
                    errors.append(k + ": bad page " + str(p) + " for " + c["key"])
        sections += len(m.get("sections", []))
        words += sum(len(s.get("text", "").split()) for s in m.get("sections", []))
    return {
        "count": len(recs),
        "cycles": len(cycles),
        "sections": sections,
        "words": words,
        "links": links_checked,
    }


def main():
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    texts = load_texts(manifest)
    final = json.loads((M / "final.json").read_text(encoding="utf-8"))
    links = json.loads((M / "links.json").read_text(encoding="utf-8"))
    src_meta = {s["key"]: s for s in final["meta"]["sources"]}
    entries = final["entries"]
    errors, warns = [], []
    n_entry_errors = 0
    for e in entries:
        if not e["src"]:
            errors.append(e["key"] + ": no source")
            continue
        ok_any = False
        for s, pages in e["src"].items():
            if s not in src_meta:
                errors.append(e["key"] + ": bad source " + s)
                continue
            if not pages:
                errors.append(e["key"] + ": empty pages for " + s)
            for p in pages:
                if p < 1 or p > src_meta[s]["pages"]:
                    errors.append(e["key"] + ": page " + str(p) + " out of range for " + s)
                elif s in texts and p in texts[s] and page_has(texts[s][p], keywords(e)):
                    ok_any = True
        if not ok_any:
            warns.append(e["key"] + ": keyword not found on cited pages ")
    keys = {e["key"] for e in entries}
    bad_links = [l for l in links["links"] if l[0] not in keys or l[1] not in keys]
    zero = links["stats"]["zeroLinkEntries"]
    print("entries:", len(entries), "| sources:", len(final["meta"]["sources"]))
    print("by type:", dict(Counter(e["type"] for e in entries)))
    print("by phase:", dict(Counter(e["phase"] for e in entries)))
    print("links:", links["stats"]["totalLinks"], "| entries with links:", links["stats"]["entriesWithLinks"],
          "| without:", links["stats"]["entriesWithoutLinks"], "| avg degree:", links["stats"]["averageDegree"])
    print("bad links:", len(bad_links), "| errors:", len(errors), "| citation warnings:", len(warns))
    myth_path = M / "myths.json"
    if myth_path.exists():
        myths = json.loads(myth_path.read_text(encoding="utf-8"))
        myth_errors = []
        mstats = check_myths(final, myths, myth_errors)
        errors.extend(myth_errors)
        print("myths:", mstats["count"], "| cycles:", mstats["cycles"], "| sections:", mstats["sections"],
              "| words:", mstats["words"], "| inline links checked:", mstats["links"])
        print("myth errors:", len(myth_errors))
    else:
        errors.append("myths.json missing")
    for x in errors[:20]:
        print("  ERROR", x)
    for x in warns[:20]:
        print("  WARN", x)
    print("zero-link entries:", zero[:20])
    return 1 if errors or bad_links else 0


if __name__ == "__main__":
    sys.exit(main())
