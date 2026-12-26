"""Check every citation against the extracted PDF text; fix or flag entries whose keyword is missing."""
import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
M = ROOT.parents[1]
TEXT = ROOT / "text"
FIX = ROOT / "src_fix.json"
DROP = ROOT / "drop.json"
STOP = {"the", "of", "and", "son", "daughter", "wife", "mother", "father", "king", "queen", "sons", "daughters", "wife)", "elder", "greater", "lesser", "of)", "the)", "(son", "(daughter", "(wife", "(mother", "(father"}


def norm(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9 ]+", " ", s)


def load_texts(manifest):
    by_name = {p["name"]: p["slug"] for p in manifest["pdfs"]}
    from data.sources import SOURCES
    texts = {}
    for s in SOURCES:
        slug = by_name[s["file"]]
        raw = (TEXT / (slug + ".txt")).read_text(encoding="utf-8", errors="ignore")
        pages = {}
        for part in re.split(r"===== PAGE (\d+) =====", raw)[1:]:
            pass
        chunks = re.split(r"===== PAGE (\d+) =====", raw)
        it = iter(chunks[1:])
        for num, body in zip(it, it):
            pages[int(num)] = norm(body)
        texts[s["key"]] = pages
    return texts


def keywords(e):
    title = re.sub(r"\([^)]*\)", " ", e["title"])
    kws = []
    full = norm(title).strip()
    if len(full) >= 4:
        kws.append(full)
    for w in full.split():
        if len(w) >= 4 and w not in STOP and w not in kws:
            kws.append(w)
    for a in e.get("aka", []):
        a = norm(a).strip()
        if len(a) >= 4 and a not in kws:
            kws.append(a)
    key = norm(e["key"].replace("-", " ")).strip()
    if key and key not in kws:
        kws.append(key)
    return kws


def page_has(text, kws, words_only=()):
    for kw in kws:
        if " " in kw:
            if kw in text:
                return kw
        else:
            if re.search(r"\b" + re.escape(kw) + r"\b", text):
                return kw
    return None


def main():
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    texts = load_texts(manifest)
    data = json.loads((M / "final.json").read_text(encoding="utf-8"))
    old_fix = json.loads(FIX.read_text(encoding="utf-8")) if FIX.exists() else {}
    old_drop = set(json.loads(DROP.read_text(encoding="utf-8")).get("keys", [])) if DROP.exists() else set()
    fix = dict(old_fix)
    changed, unfound, ok = 0, [], 0
    for e in data["entries"]:
        kws = keywords(e)
        clean = {s: [p for p in ps if s in texts and p in texts[s]] for s, ps in e["src"].items()}
        if clean != e["src"]:
            fix[e["key"]] = {"src": {s: ps for s, ps in clean.items() if ps}}
        src = {s: ps for s, ps in clean.items() if ps}
        hit = None
        for s, pages in src.items():
            for p in pages:
                if s in texts and p in texts[s] and page_has(texts[s][p], kws):
                    hit = True
                    break
            if hit:
                break
        if hit:
            ok += 1
            continue
        # search all texts for the best keyword
        found = {}
        for kw in kws:
            for s, pages in texts.items():
                for p, txt in pages.items():
                    if page_has(txt, [kw]):
                        found.setdefault(s, []).append(p)
            if found:
                break
        if found:
            fix[e["key"]] = {"src": {s: sorted(ps)[:2] for s, ps in found.items()}}
            changed += 1
        else:
            unfound.append(e["key"])
    FIX.write_text(json.dumps(fix, ensure_ascii=False, indent=1), encoding="utf-8")
    DROP.write_text(json.dumps({"keys": sorted(old_drop | set(unfound))}, indent=1), encoding="utf-8")
    print("citations ok:", ok, "fixed:", changed, "not found:", len(unfound))
    from collections import Counter as C
    print("not found by module key prefix:", C(k.split("-")[0] for k in unfound).most_common(12))
    print("sample unfound:", unfound[:40])


if __name__ == "__main__":
    main()
