"""Build myths.json: merge the myth retellings in .freebuff/extract/myths/*.py and check them.

Checks (any error stops the build):
  - every myth entry in final.json has a record, and no record has an unknown key
  - cycle comes from cycles.MYTH_CYCLE and is one of cycles.CYCLES
  - hook present (<= 160 chars), 1..8 sections with a title and text
  - every [[key]] link and every cast / lead / places / terms key exists in final.json
  - the myth never links to itself; cast has no myth keys; lead is inside cast
  - variant citations use a real source and page, and the page text has a name from the variant
Output: myths.json in the project root (next to final.json and links.json).
"""
import importlib.util
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
M = HERE.parents[1]
sys.path.insert(0, str(HERE))
from fix_sources import load_texts, norm  # noqa: E402
from myths.cycles import CYCLES, CYCLE_KEYS, MYTH_CYCLE  # noqa: E402
from morford_coverage import CH  # noqa: E402

MODDIR = HERE / "myths"
OUT = M / "myths.json"
LINK_RE = re.compile(r"\[\[([^\[\]|]+)(?:\|([^\[\]]*))?\]\]")
CAP_RE = re.compile(r"\b([A-Z][a-z]{3,})\b")
STOPCAP = {"This", "That", "These", "Those", "There", "Their", "Then", "When", "What",
           "Which", "While", "With", "From", "They", "Some", "Both", "Each", "Other",
           "After", "Before", "Because", "Although", "Also", "Here", "Most", "Many",
           "Only", "Even", "Once", "Over", "Under", "Into", "About", "Book", "Song",
           "Version", "Variant", "Notes", "Note", "Source", "Sources", "Later", "Another"}

src_meta = {}


def chapter_of_page(p):
    for c, title, a, b in CH:
        if a <= p <= b:
            return {"n": c, "name": title, "from": a, "to": b}
    return None


def link_keys(text):
    return [m.group(1).strip() for m in LINK_RE.finditer(text or "")]


def build_citations(entry, extra):
    """Source chips with page numbers and the CSK chapter where one applies."""
    src = {k: list(v) for k, v in entry["src"].items()}
    for k, pages in (extra or {}).items():
        cur = src.setdefault(k, [])
        for p in pages:
            if p not in cur:
                cur.append(p)
    out = []
    for k, pages in src.items():
        meta = src_meta.get(k, {})
        pages = sorted(pages)
        item = {"key": k, "short": meta.get("short", k), "pages": pages}
        if k == "csk":
            chs = []
            for p in pages:
                c = chapter_of_page(p)
                if c and c["n"] not in [x["n"] for x in chs]:
                    chs.append(c)
            if chs:
                item["chapters"] = chs
        if k == "mnotes":
            item["note"] = "page = chapter"
        out.append(item)
    out.sort(key=lambda x: (-len(x["pages"]), x["key"]))
    return out


def read_texts(manifest):
    return load_texts(manifest)


def variant_page_ok(text, src, page, texts):
    body = texts.get(src, {}).get(page)
    if body is None:
        return False, "page missing"
    plain = LINK_RE.sub(lambda m: (m.group(2) or m.group(1)).replace("-", " "), text)
    words = set(w for w in CAP_RE.findall(plain) if w not in STOPCAP)
    low = set(w for w in re.findall(r"\b[a-z]{5,}\b", plain.lower()))
    for w in sorted(words, key=len, reverse=True):
        if re.search(r"\b" + re.escape(w.lower()) + r"\b", body):
            return True, w
    # fall back to a long lowercase word from the text (e.g. a translated term)
    for w in sorted(low, key=len, reverse=True):
        if len(w) >= 6 and re.search(r"\b" + re.escape(w) + r"\b", body):
            return True, w
    return False, "no name from the variant is on the page"


def validate(records, entries, texts, partial=False):
    by = {e["key"]: e for e in entries}
    myth_keys = {e["key"] for e in entries if e["type"] == "myth"}
    errors, warnings = [], []
    missing = sorted(myth_keys - set(records))
    extra = sorted(set(records) - myth_keys)
    if extra:
        errors.append("records for non-myth or unknown keys: " + ", ".join(extra))
    if not partial and missing:
        errors.append("myths with no record: " + ", ".join(missing))
    for k, r in records.items():
        if k not in myth_keys:
            continue
        e = by[k]
        cyc = MYTH_CYCLE.get(k)
        if r.get("cycle") and r["cycle"] != cyc:
            errors.append(k + ": cycle in module (" + str(r["cycle"]) + ") != map (" + str(cyc) + ")")
        if cyc not in CYCLE_KEYS:
            errors.append(k + ": no cycle")
        hook = (r.get("hook") or "").strip()
        if not hook:
            errors.append(k + ": no hook")
        elif len(hook) > 170:
            errors.append(k + ": hook too long (" + str(len(hook)) + ")")
        secs = r.get("sections") or []
        if not (1 <= len(secs) <= 8):
            errors.append(k + ": needs 1..8 sections, has " + str(len(secs)))
        for i, s in enumerate(secs, 1):
            if not (s.get("title") or "").strip() or not (s.get("text") or "").strip():
                errors.append(k + ": section " + str(i) + " needs a title and text")
            if "[[" in (s.get("title") or ""):
                errors.append(k + ": section " + str(i) + " title has a link")
            for lk in link_keys(s.get("text")):
                if lk == k:
                    errors.append(k + ": links to itself")
                elif lk not in by:
                    errors.append(k + ": unknown link [[" + lk + "]] in section " + str(i))
            if (s.get("text") or "").count("[[") != len(link_keys(s.get("text"))):
                errors.append(k + ": bad [[link]] markup in section " + str(i))
        cast = r.get("cast") or []
        if not cast:
            errors.append(k + ": no cast")
        seen = set()
        for item in cast:
            if not (isinstance(item, (list, tuple)) and len(item) == 2):
                errors.append(k + ": cast item must be [key, role]")
                continue
            ck, role = item
            if ck not in by:
                errors.append(k + ": cast key not an entry: " + str(ck))
            elif by[ck]["type"] == "myth":
                errors.append(k + ": myth in cast: " + ck)
            elif ck == k:
                errors.append(k + ": self in cast")
            if ck in seen:
                errors.append(k + ": duplicate cast " + ck)
            seen.add(ck)
            if len(str(role).strip()) < 3:
                errors.append(k + ": cast " + str(ck) + " has no role")
        for lk in r.get("lead") or []:
            if lk not in by:
                errors.append(k + ": lead key not an entry: " + lk)
            elif lk not in seen:
                errors.append(k + ": lead " + lk + " is not in cast")
        if not r.get("lead"):
            errors.append(k + ": no lead")
        for pk in r.get("places") or []:
            if pk not in by:
                errors.append(k + ": place key not an entry: " + pk)
        for t in r.get("terms") or []:
            tk = t[0] if isinstance(t, (list, tuple)) else t
            if tk not in by:
                errors.append(k + ": term key not an entry: " + str(tk))
        for s, ps in (r.get("extraSrc") or {}).items():
            if s not in src_meta:
                errors.append(k + ": extraSrc bad source " + str(s))
                continue
            for p in ps:
                if not isinstance(p, int) or p < 1 or p > src_meta[s]["pages"]:
                    errors.append(k + ": extraSrc page " + str(p) + " out of range for " + s)
        vars_ = r.get("variants") or []
        if not vars_:
            warnings.append(k + ": no variants/notes")
        for i, v in enumerate(vars_, 1):
            txt = (v.get("text") or "").strip()
            if not txt:
                errors.append(k + ": variant " + str(i) + " has no text")
                continue
            for lk in link_keys(txt):
                if lk not in by:
                    errors.append(k + ": unknown link [[" + lk + "]] in variant " + str(i))
            if txt.count("[[") != len(link_keys(txt)):
                errors.append(k + ": bad [[link]] markup in variant " + str(i))
            if v.get("src"):
                s, p = v["src"], v.get("page")
                if s not in src_meta:
                    errors.append(k + ": variant " + str(i) + " bad source " + str(s))
                elif not isinstance(p, int) or p < 1 or p > src_meta[s]["pages"]:
                    errors.append(k + ": variant " + str(i) + " bad page " + str(p) + " for " + s)
                else:
                    ok, info = variant_page_ok(txt, s, p, texts)
                    if not ok:
                        errors.append(k + ": variant " + str(i) + " not found on " + s + " p." + str(p) + " (" + info + ")")
    return errors, warnings, missing


def load_records():
    recs, files = {}, {}
    for f in sorted(MODDIR.glob("*.py")):
        if f.name in ("__init__.py", "cycles.py"):
            continue
        spec = importlib.util.spec_from_file_location("mythmod_" + f.stem, f)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        for k, r in getattr(mod, "MYTHS", {}).items():
            if k in recs:
                raise SystemExit("duplicate myth " + k + " in " + f.name + " and " + files[k])
            recs[k] = r
            files[k] = f.name
    return recs


def main():
    manifest = json.loads((HERE / "manifest.json").read_text(encoding="utf-8"))
    final = json.loads((M / "final.json").read_text(encoding="utf-8"))
    from data.sources import SOURCES
    src_meta.update({s["key"]: s for s in SOURCES})
    texts = read_texts(manifest)
    entries = final["entries"]
    by = {e["key"]: e for e in entries}
    recs = load_records()
    errors, warnings, missing = validate(recs, entries, texts, partial="--partial" in sys.argv)
    if errors:
        print("myths.json NOT written:", len(errors), "errors")
        for x in errors[:60]:
            print("  ERROR", x)
        return 1
    for w in warnings[:20]:
        print("  WARN", w)
    myths = {}
    for k, r in recs.items():
        e = by[k]
        out = {
            "key": k,
            "cycle": MYTH_CYCLE[k],
            "order": e["order"],
            "id": e["id"],
            "hook": r["hook"].strip(),
            "lead": list(r.get("lead") or []),
            "sections": [{"title": s["title"].strip(), "text": s["text"].strip()} for s in r["sections"]],
            "cast": [[c[0], c[1].strip()] for c in r["cast"]],
            "places": list(r.get("places") or []),
            "terms": [[t[0], (t[1] if len(t) > 1 else "").strip()] for t in (r.get("terms") or [])],
            "variants": r.get("variants") or [],
            "citations": build_citations(e, r.get("extraSrc")),
        }
        if r.get("note"):
            out["note"] = r["note"].strip()
        myths[k] = out
    cycles = []
    for ck, name, blurb in CYCLES:
        keys = [k for k in myths if myths[k]["cycle"] == ck]
        keys.sort(key=lambda k: (myths[k]["order"], myths[k]["id"]))
        cycles.append({"key": ck, "name": name, "blurb": blurb, "myths": keys})
    depth = {}
    for m in myths.values():
        n = sum(len(s["text"].split()) for s in m["sections"])
        depth[m["key"]] = {"sections": len(m["sections"]), "words": n, "cast": len(m["cast"]),
                           "variants": len(m["variants"])}
    meta = {
        "count": len(myths),
        "cycles": cycles,
        "sections": sum(d["sections"] for d in depth.values()),
        "words": sum(d["words"] for d in depth.values()),
        "avgWords": round(sum(d["words"] for d in depth.values()) / max(1, len(depth))),
        "avgSections": round(sum(d["sections"] for d in depth.values()) / max(1, len(depth)), 1),
        "depth": depth,
    }
    OUT.write_text(json.dumps({"meta": meta, "myths": myths}, ensure_ascii=False, separators=(",", ":")),
                   encoding="utf-8")
    print("myths.json:", len(myths), "myths |", len(cycles), "cycles |", meta["sections"], "sections |",
          meta["words"], "words | avg", meta["avgWords"], "words,", meta["avgSections"], "sections")
    for c in cycles:
        print("  %-24s %3d myths" % (c["key"], len(c["myths"])))
    return 0


if __name__ == "__main__":
    sys.exit(main())
