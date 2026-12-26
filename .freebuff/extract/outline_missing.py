"""Scan the CSK Morford outline page by page and list named items not yet in final.json.

Outputs a JSON candidate file (outline_candidates.json) and prints the unmatched names for review.
"""
import json
import re
import unicodedata
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
M = HERE.parents[1]
TEXT = HERE / "text" / "copy_of_csk_morford_mythology_outline.txt"

STOP = set("""
the a an and or but if of to in on at by for from with without into onto over under about against between
as is are was were be been being has have had do does did not no nor so than then that this these those
there here when where while who whom whose which what why how all any both each few more most other some
such only own same too very can will just should now he she it they we you i his her its their our your my
me him us them one two three four five six seven eight nine ten first second third fourth fifth sixth
chapter chapters page pages see also cf eg ie etc note notes section part book books line lines
greek greeks roman romans latin english athenian athenians argive argives trojan trojans spartan spartans
god gods goddess goddesses hero heroes king queen prince princess son daughter father mother wife husband
brother sister child children man men woman women mortal mortals people city island mountain mount river
sea war myth myths story stories tale tales name names called call said says tells tell told according
because after before during until since though although however therefore thus hence yet still even
classical mythology morford lenardon outline hesiod homer ovid virgil vergil aeschylus sophocles euripides
pindar apollodorus hyginus pausanias aristophanes plato homeric hymn hymns iliad odyssey aeneid theogony
works days metamorphoses bibliotheca perseus tufts university press oxford cambridge yale
north south east west central upper lower great greater lesser little old new ancient modern early late
january february march april may june july august september october november december
once another again finally next later nature return helped grief mark through among arrival
sanctuary age deities titan gorgon earth ocean palladium attic ocean it
""".split())

PREFIX = ("fig", "illustration", "p", "pp", "no", "b", "c", "ad", "bc", "m/l", "l")


def asc(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


def norm(s):
    return re.sub(r"[^a-z ]+", " ", asc(s)).strip()


def vkey(s):
    s = norm(s).replace(" ", "")
    for a, b in (("ae", "e"), ("ai", "e"), ("oe", "e"), ("ei", "i"), ("ou", "u"), ("ph", "f"), ("th", "t"),
                 ("kh", "k"), ("ch", "k"), ("c", "k"), ("q", "k"), ("y", "i"), ("os", "us"), ("on", "um")):
        s = s.replace(a, b)
    return s


def lev(a, b):
    if abs(len(a) - len(b)) > 2:
        return 9
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]


def main():
    data = json.loads((M / "final.json").read_text(encoding="utf-8"))
    entries = data["entries"]
    index = []  # (vkey, key, title)
    for e in entries:
        names = [e["title"], e["key"].replace("-", " ")] + e.get("aka", [])
        if e.get("romanName"):
            names.append(e["romanName"])
        for n in names:
            v = vkey(n)
            if v:
                index.append((v, e["key"], e["title"]))
    raw = TEXT.read_text(encoding="utf-8", errors="ignore")
    chunks = re.split(r"===== PAGE (\d+) =====", raw)
    pages = {int(chunks[i]): chunks[i + 1] for i in range(1, len(chunks), 2)}
    seen = defaultdict(lambda: {"pages": [], "ctx": ""})
    for p in sorted(pages):
        body = pages[p]
        words = re.findall(r"[A-Z][A-Za-z\u00cb\u00eb\u0130\u00ef]+", body)
        for w in words:
            nw = norm(w)
            if len(nw) < 3 or nw in STOP or nw in PREFIX:
                continue
            rec = seen[nw]
            if p not in rec["pages"]:
                rec["pages"].append(p)
                if not rec["ctx"]:
                    i = body.find(w)
                    rec["ctx"] = re.sub(r"\s+", " ", body[max(0, i - 70):i + 100])
    out = {}
    for nw, rec in seen.items():
        v = vkey(nw)
        match = None
        for iv, key, title in index:
            if v == iv:
                match = (key, title)
                break
        if not match and len(v) >= 6:
            best = None
            for iv, key, title in index:
                if len(iv) < 5:
                    continue
                d = lev(v, iv)
                if d <= 1 or (d == 2 and len(v) >= 8):
                    if best is None or d < best[0]:
                        best = (d, key, title)
            if best:
                match = (best[1], best[2])
        out[nw] = {"pages": rec["pages"], "ctx": rec["ctx"], "match": match[0] if match else None,
                   "matchTitle": match[1] if match else None}
    (HERE / "outline_candidates.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    missing = {k: v for k, v in out.items() if not v["match"]}
    print("tokens:", len(out), "| matched:", len(out) - len(missing), "| unmatched:", len(missing))
    for k in sorted(missing, key=lambda k: (-len(missing[k]["pages"]), k)):
        rec = missing[k]
        print("%-20s p%-14s %s" % (k, ",".join(map(str, rec["pages"][:8])), rec["ctx"][:150]))


if __name__ == "__main__":
    main()
