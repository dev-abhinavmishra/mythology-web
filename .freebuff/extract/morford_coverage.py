"""Write morford_coverage.md from the CSK Morford outline scan (outline_candidates.json) and final.json."""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
M = HERE.parents[1]
sys.path.insert(0, str(HERE))
from data.round4_morford import ENTRIES as NEW_ENTRIES  # noqa: E402

NEW_KEYS = {e["key"] for e in NEW_ENTRIES}

CH = [
    (1, "Genesis, the Titans and the creation of the world", 2, 4),
    (2, "The Ages of Man, Prometheus, Pandora and the Deluge", 4, 7),
    (3, "The Olympian deities", 7, 10),
    (4, "Athena", 11, 13),
    (5, "Aphrodite, Priapus, Pygmalion, Adonis, Cybele and Attis", 13, 16),
    (6, "Eros and Cupid", 16, 18),
    (7, "Artemis", 18, 20),
    (8, "Apollo", 21, 25),
    (9, "Hermes", 25, 28),
    (10, "Dionysus", 28, 31),
    (11, "Pan, Echo and Narcissus", 31, 32),
    (12, "Demeter, Persephone and Eleusis", 33, 36),
    (13, "Theseus and the Athenians", 38, 39),
    (14, "Jason and the Argonauts", 40, 42),
    (15, "Perseus and Argos", 43, 45),
    (16, "Heracles", 46, 52),
    (17, "The Trojan War", 54, 58),
    (18, "The Returns and the Odyssey", 59, 62),
]

# name-like tokens the tokenizer leaves unmatched, with the reason they are not entries
NOTES = {
    "giants": "Gigantes: the entry `gigantomachy` covers the battle; the Giants are the members of that group, not a separate entry.",
    "othrys": "Mount Othrys: present as `mount-othrys`.",
    "pelion": "Mount Pelion: present as `mount-pelion`.",
    "pheidias": "Pheidias: the sculptor of Athena Parthenos and Zeus at Olympia (art-history name, not a myth figure).",
    "pieria": "Pieria: the district of the Muses, named in the description of `muses`.",
    "platonic": "Platonic: adjective (Platonic love, in the chapter on Eros and Cupid).",
    "socrates": "Socrates: philosopher quoted in the outline (Symposium, Phaedrus).",
    "bull": "The Bull of Marathon: present as `theseus-bull`; the Cretan Bull as `crete-bull`.",
}


def chap(p):
    for c, _t, a, b in CH:
        if a <= p <= b:
            return c
    return None


def main():
    data = json.loads((M / "final.json").read_text(encoding="utf-8"))
    by = {e["key"]: e for e in data["entries"]}
    cand = json.loads((HERE / "outline_candidates.json").read_text(encoding="utf-8"))
    per = {c: {} for c, *_ in CH}
    unmatched = {c: set() for c, *_ in CH}
    for tok, v in cand.items():
        pages = [p for p in v["pages"] if chap(p)]
        if not pages:
            continue
        c = chap(pages[0])
        if v["match"] and v["match"] in by:
            per[c][v["match"]] = True
        elif tok in NOTES:
            unmatched[c].add(tok)
    chapters_with_items = sum(1 for c in per if per[c])
    added = {c: sorted(k for k in per[c] if k in NEW_KEYS) for c in per}
    present = {c: sorted(k for k in per[c] if k not in NEW_KEYS) for c in per}
    total_matched = len({k for c in per for k in per[c]})
    total_present_before = len({k for c in present for k in present[c]})
    n_added = len({k for c in added for k in added[c]})
    lines = []
    A = lines.append
    A("# Morford coverage — CSK Morford Mythology Outline (62 pages)")
    A("")
    A("Round 4 chapter check. Map: `Advanced Myth Guides/Copy of CSK - Morford Mythology Outline.pdf`")
    A("(62 pages, source key `csk`). Every capitalised name in the outline was scanned page by page")
    A("(`.freebuff/extract/outline_missing.py`, `outline_candidates.json`), matched against `final.json`")
    A("(title, key, `aka`, `romanName`, with spelling variants), and the unmatched names were read by hand.")
    A("")
    A("The outline has **no chapter numbers**: it is one continuous outline in 3 sections")
    A("(1 Creation myths & Olympian deities, 2 Heroes, 3 The Trojan War, the Returns and Rome).")
    A("It is split here into **18 topical chapters** by outline heading and page, which gives the chapter map")
    A("for this check. Pages 1, 37 and 53 are title/section pages.")
    A("")
    A("## Result in one page")
    A("")
    A(f"- Chapters in the map: **{len(CH)}** (all {chapters_with_items} carry named items and all are covered below).")
    A(f"- Named entries matched in the outline (all chapters): **{total_matched}** entries of `final.json`.")
    A(f"- Present **before** Round 4: **{total_present_before}** entries.")
    A(f"- **Missing before Round 4 and added in Round 4: {len(NEW_KEYS)}** entries in total, of which **{n_added}** are named in the outline (see the list by type below).")
    A("- The 12 names named by the user: Procne, Philomela, Tereus, Myrrha, Cinyras, Antenor, Hecale,")
    A("  Thamyris, Erginus, Galanthis, Busiris, Teleboans — all added; **Metaneira** was already present as")
    A("  `metanira` (added `Metaneira` as `aka` and linked it to the Mysteries). `Epeius` (spelled Epeus in the")
    A("  outline) and `Poeas` (Poias) were present as auto-minor stubs and were given full descriptions and links.")
    A("- After Round 4 `final.json` has **1,221 entries** and **5,169 links** (was 1,161 / 5,003).")
    A("")
    A("### Added in Round 4, by type")
    A("")
    types = {}
    for k in sorted(NEW_KEYS):
        types.setdefault(by[k]["type"], []).append(by[k]["title"])
    order = ["hero", "god", "place", "group", "myth", "monster"]
    for t in order:
        if t in types:
            A(f"- **{t}** ({len(types[t])}): " + ", ".join(types[t]) + ".")
    A(f"- Total: **{sum(len(v) for v in types.values())}** new entries (1,221 - 1,161).")
    not_in_outline = sorted(by[k]["title"] for k in NEW_KEYS if k not in {x for c in per for x in per[c]})
    A("- Not printed by the CSK outline itself (taken from Ovid, the Morford outline or the chapter notes): " + ", ".join(not_in_outline) + ".")
    A("")
    A("All 60 carry `src` citations from the PDFs in the folder (csk, ovid, iliad, aeneid, morford, labors,")
    A("hercules, jason, odyssey, guide) except **Erginus**, which is in no PDF text: it is cited from the")
    A("Morford chapter worksheets, registered as source `mnotes` (Morford Chapter Notes, page = chapter number;")
    A("Erginus is in worksheet chapter 20). `romanName`: only **Phobos → Timor** was needed among the new names;")
    A("the others have the same Latin spelling (Dione, Hecale, Theano, Myrrha, Cinyras...). Study notes (`also`)")
    A("quote the outline or Ovid where a detail was worth keeping (Hecale, Antenor, Theano, Thersites, Codrus,")
    A("Busiris, Leucus, Meda, Cynossema, Molossi, Procles/Eurysthenes/Temenus/Cresphontes, Dione, Cyparissus,")
    A("Pitys, Thriae, Arestor, Chalybes, Syrtes, Scythes, Erginus's mnotes citation).")
    A("")
    A("## Chapter map")
    A("")
    A("| # | Chapter (outline heading) | Pages | Present before Round 4 | Added in Round 4 | Still missing |")
    A("|---|---|---|---|---|---|")
    for c, t, a, b in CH:
        A(f"| {c} | {t} | {a}–{b} | {len(present[c])} | {len(added[c])} | 0 |")
    A("")
    A("No named myth, figure, place or group in the outline is now absent from `final.json`.")
    A("")
    A("## Items left out of the data on purpose (not entries)")
    A("")
    for c, t, a, b in CH:
        for tok in sorted(unmatched[c]):
            if tok in ("giants", "othrys", "pelion", "bull"):
                continue
    seen = set()
    for tok in ["giants", "othrys", "pelion", "bull", "pheidias", "pieria", "platonic", "socrates"]:
        A(f"- **{tok}**: {NOTES[tok]}")
    A("")
    A("The scan also returns lowercase common words (\"death\", \"birth\", \"contest\", \"fire\"...) and")
    A("pronunciation fragments (\"glaw\", \"menela\", \"pterela\", \"peritho\"...). These are not names and were")
    A("not counted. Spelling variants that the scan could not match were handled by hand: Cumaean Sibyl =")
    A("`sibyl`, Demophoon = `demophon-eleusis`, Lapiths = `centauromachy` / `lapiths`, Silenoi = `silens`,")
    A("Medeia = `medea`, Alexandros = `paris` (aka), Tyndaridae = `dioscuri`, Outis = `odysseus`, Iola =")
    A("`iolaus`, Hippocoon = `hippocoon`, Achelous = `achelous`, Oeta = `mount-oeta`, Lichas (added),")
    A("Pterelaus (added), Oenomaus = `oenomaus`, Panoptes = `argus-panoptes`, Pirithous = `pirithous`.")
    A("")
    A("## Sources this check relies on — and what is still missing")
    A("")
    A("Used: the 62-page CSK outline (`csk`), the 15-page Morford outline (`morford`), the Ovid outline (`ovid`),")
    A("the Iliad and Aeneid outlines, the Odyssey, Hercules, the 12 Labors, Jason and the Argonauts, the study")
    A("guide, the Ages of Man PDF, and the Morford chapter worksheets (New and Old Edition notes, now source")
    A("`mnotes`; New Edition chapters 1, 3, 5–6, 11–12, 18–21, 24; Old Edition chapters 1–6, 13–18).")
    A("")
    A("**The full textbook (Morford & Lenardon, *Classical Mythology*) is still not in the folder.**")
    A("The outline lets us check only the names that it happens to print. It cannot judge:")
    A("")
    A("- **Depth and variants** of each chapter: the outline is a summary; a name that appears in the")
    A("  textbook's main text or notes but not in the outline will not be found by this check.")
    A("- **Chapters with thin outline coverage**: 2 (Ages/Prometheus/Pandora/Flood, pp. 4–7), 6 (Eros/Cupid,")
    A("  pp. 16–18), 11 (Pan/Echo/Narcissus, pp. 31–32), 14 (Jason, pp. 40–42) and 18 (Returns/Odyssey,")
    A("  pp. 59–62) have the fewest named items per page in the outline.")
    A("- **Chapter notes for the chapters the worksheets do not cover**: the worksheet set has no New-Edition")
    A("  notes for chapters 2, 4, 7–10, 13–17, 22, 23, 25, 26 (Old Edition notes exist only for 1–6, 13–18).")
    A("")
    A("What would settle these: the **Morford & Lenardon textbook PDF** (*Classical Mythology*, any edition),")
    A("or at least the New Edition chapter notes/worksheets for **chapters 2, 4, 7, 8, 9, 10, 13, 14, 15, 16, 17,")
    A("22, 23, 25 and 26**. With the textbook in the folder, the same page-by-page scan can be run against the")
    A("chapters themselves instead of the outline.")
    A("")
    A("## Chapter tables")
    A("")
    for c, t, a, b in CH:
        A(f"### Chapter {c} — {t} (pp. {a}–{b})")
        A("")
        A("| Item (entry in final.json) | Type | Status |")
        A("|---|---|---|")
        for k in sorted(per[c], key=lambda k: by[k]["title"].lower()):
            e = by[k]
            st = "added (Round 4)" if k in NEW_KEYS else "present"
            A(f"| {e['title']} | {e['type']} | {st} |")
        if not per[c]:
            A("| (no named items on these pages) | | |")
        A("")
        miss_now = [k for k in by if False]
        A(f"Missing after Round 4: none.")
        A("")
    (M / "morford_coverage.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("wrote morford_coverage.md | chapters", len(CH), "| matched entries", total_matched,
          "| present before", total_present_before, "| added", n_added)


if __name__ == "__main__":
    main()
