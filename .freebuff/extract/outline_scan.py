"""Scan the CSK Morford outline page by page and list named items that are not in final.json."""
import json
import re
import unicodedata
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
M = HERE.parents[1]


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z ]+", " ", s).strip()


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
""".split())

PREFIX = ("fig", "illustration", "p", "pp", "no", "b", "c", "ad", "bc", "m/l")


def main():
    data = json.loads((M / "final.json").read_text(encoding="utf-8"))
    known = set()
    for e in data["entries"]:
        for s in [e["title"], e["key"].replace("-", " ")] + e.get("aka", []) + ([e["romanName"]] if e.get("romanName") else []):
            known.add(norm(s))
            for w in norm(s).split():
                known.add(w)
    raw = (HERE / "text" / "copy_of_csk_morford_mythology_outline.txt").read_text(encoding="utf-8", errors="ignore")
    chunks = re.split(r"===== PAGE (\d+) =====", raw)
    pages = {int(chunks[i]): chunks[i + 1] for i in range(1, len(chunks), 2)}
    missing = defaultdict(lambda: {"pages": [], "ctx": ""})
    for p in sorted(pages):
        body = pages[p]
        words = re.findall(r"[A-Z][A-Za-z\u00cb\u00eb\u0130\u00ef]+", body)
        for w in words:
            nw = norm(w)
            if len(nw) < 3 or nw in known or nw in STOP or nw in PREFIX:
                continue
            rec = missing[nw]
            if p not in rec["pages"]:
                rec["pages"].append(p)
                if not rec["ctx"]:
                    i = body.find(w)
                    rec["ctx"] = re.sub(r"\s+", " ", body[max(0, i - 60):i + 90])
    # merge spelling variants by first 4 letters only for display
    items = sorted(missing.items(), key=lambda kv: (-len(kv[1]["pages"]), kv[0]))
    print("unknown capitalized tokens:", len(items))
    for w, rec in items:
        print("%-22s p%s | %s" % (w, ",".join(map(str, rec["pages"][:10])), rec["ctx"][:140]))


if __name__ == "__main__":
    main()
