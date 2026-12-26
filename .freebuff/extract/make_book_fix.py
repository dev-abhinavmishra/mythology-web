"""Write book_fix.json: restore dropped entries the textbook verifies, and round-6 corrections.

Restored keys (from drop.json) get `book` page citations from the chapters where the book prints
the name. Corrections record where our text disagreed with Morford & Lenardon, with the chapter
and page in a study note (`also`), plus the new source page.
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
M = HERE.parents[1]
sys.path.insert(0, str(HERE))
from check_data import load  # noqa: E402
from fix_sources import keywords, page_has, norm  # noqa: E402

RAW = (HERE / "text" / "classical_mythology_morford_and_lenardon_7th_ed.txt").read_text(encoding="utf-8", errors="ignore")
CHUNKS = re.split(r"===== PAGE (\d+) =====", RAW)
PAGES = {int(CHUNKS[i]): norm(CHUNKS[i + 1]) for i in range(1, len(CHUNKS), 2)}
# chapters 3-26 are the myth chapters (PDF pages 70-689)
CH_RANGES = {
    3: (70, 94), 4: (95, 126), 5: (127, 146), 6: (147, 165), 7: (166, 175), 8: (176, 189),
    9: (190, 218), 10: (219, 244), 11: (245, 275), 12: (276, 292), 13: (293, 327), 14: (328, 348),
    15: (349, 374), 16: (375, 397), 17: (398, 426), 18: (427, 458), 19: (459, 504), 20: (505, 527),
    21: (528, 541), 22: (542, 570), 23: (571, 595), 24: (596, 624), 25: (625, 645), 26: (646, 689),
}

# dropped entries whose name is printed in the textbook myth chapters
RESTORE = [
    "aetolia", "altaemenes", "capitol", "catreus", "centaurus", "crius", "curiatii", "dirce",
    "eupalamus", "fauna", "faustulus", "horatia", "horatii", "hyrieus", "iphinoe", "lavinium",
    "marica", "myrtilus", "nycteis", "pelopia", "pisistratus", "pylades", "roma", "tauris",
    "thebe",
]

# corrections: entry key -> changes. Relations are lists of entry keys added to the field.
CORRECTIONS = {
    "scylla": {
        "add": {"parents": ["hecate"]},
        "also_add": [["book", 171, "Morford & Lenardon, ch. 7 (Poseidon, Sea Deities), p. 164: Scylla is 'the daughter of Phorcys and Hecate'; the entry named only Phorcys, so Hecate is added as her mother."]],
    },
    "laocoon": {
        "add": {"parents": ["antenor"]},
        "also_add": [["book", 498, "Morford & Lenardon, ch. 19 (The Trojan Saga), p. 475: 'Laocoon, son of Antenor and priest of Apollo' hurled his spear at the Wooden Horse. The entry had no parent; Antenor is added as his father."]],
    },
    "clymene": {
        "add": {"children": ["atalanta"]},
        "also_add": [["book", 630, "Morford & Lenardon, ch. 25 (Local Heroes), p. 607: the mother of Atalanta 'by Iasus'. The entry listed only her sons by Iapetus, so Atalanta is added as her child."]],
    },
    "erginus": {
        "add": {"children": ["trophonius"]},
        "also_add": [["book", 631, "Morford & Lenardon, ch. 25 (Local Heroes), p. 608: Trophonius and his brother Agamedes were 'sons of Erginus of Orchomenus'. The entry described only his wars with Thebes; Trophonius is added as his child."]],
    },
    "atalanta": {
        "add": {},
        "also_add": [["book", 631, "Morford & Lenardon, ch. 25 (Local Heroes), pp. 608, 612: the Boeotian version makes Atalanta the daughter of King Schoeneus, and the Arcadian version the daughter of Iasus (by Clymene). The entry keeps Iasus as father and now notes both."]],
    },
    "crius": {
        "add": {"parents": ["uranus", "gaia"]},
    },
    "semele": {
        "add": {},
        "aka_add": ["Thyone"],
        "also_add": [["book", 310, "Morford & Lenardon, ch. 13 (Dionysus), p. 287: Semele is 'whom indeed they call Thyone' after Dionysus brought her from the dead; the name is added as an alias (see also p. 290)."]],
    },
}


def main():
    loaded, errs = load()
    raw = {e["key"]: e for _m, e in loaded}
    drop = json.loads((HERE / "drop.json").read_text(encoding="utf-8"))["keys"]
    src_add, missing = {}, []
    for k in RESTORE:
        if k not in drop:
            print("not dropped:", k)
            continue
        e = raw[k]
        kws = keywords(e)
        pages = [p for p, t in PAGES.items() if 70 <= p <= 689 and page_has(t, kws)]
        if not pages:
            missing.append(k)
            continue
        src_add[k] = {"book": pages[:2]}
    print("restored:", len(src_add), "no page:", missing)
    for k, v in sorted(src_add.items()):
        print("  %-12s %s" % (k, v))
    out = {"restore": sorted(src_add), "src_add": src_add, "corrections": CORRECTIONS}
    (HERE / "book_fix.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("wrote book_fix.json")


if __name__ == "__main__":
    main()
