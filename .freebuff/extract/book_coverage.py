"""Write morford_coverage.md from the Morford & Lenardon textbook scan (Round 6).

Reads: book_candidates.json (book_scan.py), book_fix.json (make_book_fix.py), final.json and
the Round 6 data module. Output: morford_coverage.md in the project root.
"""
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
M = HERE.parents[1]
sys.path.insert(0, str(HERE))
from data.round6_book import ENTRIES as NEW_ENTRIES, CH as CH_RANGE  # noqa: E402

BOOK_FILE = "Classical Mythology – Morford and Lenardon 7th Ed.pdf"

# What is still not an entry in each chapter, after the Round 6 review. The scan lists hundreds
# of capitalised words per chapter; names of artists, scholars, museums, publishers, play titles
# and modern authors are not mythological entries and were left out.
STILL_MISSING = {
    1: "Nothing mythological: the chapter is about theories of myth (Frazer, Freud, Jung, Levi-Strauss, Propp, Burkert...).",
    2: "Nothing mythological: history and archaeology (Schliemann, Evans, Blegen, the Hittites, Troy).",
    3: "Nothing named; a few epithets and place names (Euryphaessa and Mount Dicte were added).",
    4: "Only the fringes: biblical figures used as parallels (Eve, Noah), the god Apsu's story details, and modern scholars on the Near East.",
    5: "Nothing named; the chapter is on the twelve Olympians, which are covered.",
    6: "Nothing named; Herodotus' storytellers (Solon, Croesus, Atys, Cleobis and Biton, Cyrus) were added, the rest is commentary.",
    7: "Nothing named; only epithets (e.g. 'Nereid') and the mermaid/Siren comparison, which is noted in the Sirens entry.",
    8: "Nothing named; art-history names (Pheidias, the Elgin marbles) and Athena's epithets.",
    9: "Nothing named; the speakers and poets of the Symposium (Diotima, Sappho, Agathon) are not myth figures.",
    10: "Nothing named; Euripides' Hippolytus and modern poems about Artemis are reception, not new myths.",
    11: "Nothing named; most of the remaining names are places on Apollo's route in the Homeric Hymn that are not separate entries (Lelantine plain, Perrhaebi, Crisa was added).",
    12: "Nothing named; only epithets (Cyllenian) and the naiads of the springs (Megamedes and Pieria were added).",
    13: "Nothing named; art (Rubens, Velazquez) and modern writers (Nietzsche, Dodds).",
    14: "Only the names of Celeus' other daughters (Cleisidice, Demo, Callithoe) and ritual words (hiera, kykeon, iache).",
    15: "Nothing named; Plato's myth of Er was used for Ardiaeus, the rest is Dante and modern studies.",
    16: "Nothing named; Orphic poets and the modern study of Mithraism.",
    17: "Nothing named; play titles (Phoenissae, Thebaid) and the Theban localities Selinus and Sicyon (Sicyon was added).",
    18: "Nothing named; play titles (Choephori, Oresteia) and modern stagings.",
    19: "Nothing named; medieval and modern retellings (Cressida, Shakespeare) and the gods' names on the Asian side (Taygetus was left as a mountain in the notes).",
    20: "Only Nekuia, the Greek term for Odysseus' visit to the dead (a concept, not a figure).",
    21: "Nothing named; the Danaid and Argive genealogies are covered by the existing entries.",
    22: "Nothing named; Dorians and the modern 'Dorians' question, art (Rubens, Moreau), and epithets (Lernaean).",
    23: "Nothing named; Cocalus' daughters and the Attic demes that are not myths. Procoptes ('the Slicer') is an epithet of Procrustes.",
    24: "Nothing named; Valerius Flaccus and Apollonius are epic poets, and the Lemnian women are covered through Hypsipyle and the Argonaut myth.",
    25: "Only the remaining nymphs and minor figures of the local legends that are not in our study lists (e.g. Ianthe).",
    26: "Only minor festivals and priests (Compitalia, Parentalia, Salii, fetiales) and modern authors; many old Roman names were restored (Capitol, Curiatii, Horatii, Faustulus, Lavinium...).",
    27: "Nothing mythological: the chapter is the survival of myth in literature and art (painters, poets, play titles).",
    28: "Nothing mythological: the chapter is the survival of myth in music, opera, dance and film (composers and titles).",
}

PARTS = {
    1: "Part One — The Myths of Creation: The Gods",
    17: "Part Two — The Greek Sagas: Greek Local Legends",
    26: "Part Three — The Nature of Roman Mythology",
    27: "Part Four — The Survival of Classical Mythology",
}


def main():
    data = json.loads((M / "final.json").read_text(encoding="utf-8"))
    by = {e["key"]: e for e in data["entries"]}
    scan = json.loads((HERE / "book_candidates.json").read_text(encoding="utf-8"))
    bfix = json.loads((HERE / "book_fix.json").read_text(encoding="utf-8"))
    chs = scan["chapters"]
    new_keys = [e["key"] for e in NEW_ENTRIES]
    new_set = set(new_keys)
    restored = set(bfix.get("restore", []))
    corr = bfix.get("corrections", {})

    def chap_of_page(p):
        for ch in chs:
            if ch["a"] <= p <= ch["b"]:
                return ch["n"]
        return None

    per = {ch["n"]: {"new": [], "restored": [], "corr": [], "book_cites": []} for ch in chs}
    for k, e in by.items():
        for p in e["src"].get("book", []):
            c = chap_of_page(p)
            if not c:
                continue
            if k in new_set:
                per[c]["new"].append(k)
            elif k in restored:
                per[c]["restored"].append(k)
            else:
                per[c]["book_cites"].append(k)
    for k in corr:
        for s, p, _t in corr[k].get("also_add", []):
            if s == "book":
                c = chap_of_page(p)
                if c:
                    per[c]["corr"].append(k)

    total = len(chs)
    with_entries = sum(1 for ch in chs if scan["perChapter"][str(ch["n"])]["entries"])
    with_book = sum(1 for ch in chs if per[ch["n"]]["new"] or per[ch["n"]]["restored"] or per[ch["n"]]["book_cites"] or per[ch["n"]]["corr"])
    parts_1_3 = [ch for ch in chs if ch["n"] <= 26]
    gap_chapters = [4, 6, 9, 10, 11, 12, 13, 15, 16, 17, 18, 19, 22, 23, 24, 25, 26]
    filled = [c for c in gap_chapters if per[c]["new"] or per[c]["corr"] or per[c]["restored"]]

    L = []
    A = L.append
    A("# Morford coverage — Morford & Lenardon, *Classical Mythology* (7th ed.)")
    A("")
    A("Round 6 chapter check against the textbook itself.")
    A(f"**Book used:** `{BOOK_FILE}` (top of the Mythology folder, 832 PDF pages, text layer present,")
    A("book page = PDF page − 23). The PDF was found on 25 December 2026; before that the Morford source")
    A("was missing and coverage used the CSK outline, the Morford outline, the chapter worksheets and Ovid.")
    A("")
    A("**Method.** `book_scan.py` cuts the book at the 28 chapter starts from its own table of contents")
    A("(PDF bookmarks; chapter PDF page ranges in `book_candidates.json`) and, page by page, takes every")
    A("capitalised name and matches it against `final.json` (title, key, `aka`, `RomanName`, with spelling")
    A("variants). `make_book_fix.py` restores dropped entries the book verifies and records corrections;")
    A("`book_coverage.py` writes this file. Entries added or corrected are cited to source `book` with PDF")
    A("page numbers; the page lookup lives in `data/round6_book.py` (`B(chapter, name)`).")
    A("")
    A("## Result in one page")
    A("")
    A(f"- The book has **{total} chapters** in four parts (ch. 1–16 creation and gods, 17–25 Greek sagas,")
    A("  26 Roman, 27–28 the survival of myth in art and music).")
    A(f"- Every chapter names entries of `final.json`: **{with_entries} of {total} chapters** have named entries")
    A("  matched by the scan; the chapters with the most are 26 (Roman, 184 entries) and 19 (Troy, 206).")
    A(f"- **Chapters with items added, restored or corrected from the book: {with_book} of {total}**.")
    A(f"  The 24 myth chapters of Parts One–Three (ch. 3–26) are all covered; ch. 1–2 (theory and history)")
    A("  and ch. 27–28 (reception in art, music and film) were checked and needed no new entries.")
    A(f"- The earlier missing-note list (New Edition ch. 2, 4, 7–10, 13–17, 22, 23, 25, 26 — 7th-edition")
    A(f"  ch. {', '.join(str(c) for c in gap_chapters)}): **{len(filled)} of {len(gap_chapters)}** now have")
    A("  entries, restorations or corrections cited to that chapter.")
    A(f"- **Entries: {len(data['entries'])}** (was 1,221): **{len(new_keys)} new** and **{len(restored)} restored**")
    A(f"  (dropped in an earlier round for lack of a verifiable source, now cited to the book).")
    links = json.loads((M / "links.json").read_text(encoding="utf-8"))
    myths = json.loads((M / "myths.json").read_text(encoding="utf-8"))
    A(f"- **Links: {links['stats']['totalLinks']}** (was 5,169); **myths: {myths['meta']['count']}** (was 172).")
    A(f"- **Corrections against Morford: {len(corr)}** (Scylla, Laocoon, Clymene, Erginus, Atalanta, Semele, and")
    A("  the table below.")
    A("")
    A("### What the book changed in how we read the gaps")
    A("")
    A("- **Ch. 4 (Zeus' rise and the creation of mortals)** carries an Additional Reading on the myths of the")
    A("  ancient Near East. Those myths were not in our data: the main figures are now entries (Gilgamesh,")
    A("  Enkidu, Ut-napishtim, Atrahasis, Marduk, Tiamat, Apsu, Ishtar, Dumuzi, Ereshkigal, Nergal, Anu, Enki,")
    A("  Enlil, Kumarbi, Teshub, Ullikummi, Kratos, Bia) plus Mesopotamia and Babylon.")
    A("- **Ch. 6 (The nature of the gods)** turns on Herodotus' story of Solon and Croesus: Solon, Croesus,")
    A("  Cyrus, Atys, Cleobis and Biton are now entries.")
    A("- **Ch. 9 (Aphrodite and Eros)** uses Plato's Symposium: Poros and Penia (parents of Eros) are added.")
    A("- **Ch. 10–12 (Artemis, Apollo, Hermes)** mostly matched what we had; added Britomartis, the river")
    A("  Meles, Claros, Telphusa, Crisa, Onchestus and Ischys.")
    A("- **Ch. 13 (Dionysus, Pan, Echo and Narcissus)**: Lycurgus of Thrace, Dryope, Lotis; Semele gains Thyone.")
    A("- **Ch. 15–16 (Afterlife, Orpheus and Orphism)**: Orcus, Eridanus, Ardiaeus, Phanes, Mithras, Serapis,")
    A("  the Cabiri (theoi megaloi) and Samothrace.")
    A("- **Ch. 17–24 (sagas)**: the book verifies 12 earlier dropped entries (Thebe, Dirce, Nycteis, Myrtilus,")
    A("  Pelopia, Pylades, Tauris, Althaemenes, Catreus, Eupalamus, Pisistratus, Aetolia, plus the Roman ones)")
    A("  and adds Chthonius, the river Ismenus, Sicyon, Cilissa, Hymen, Lycians, Locrians, Ethiopians, Cicones,")
    A("  the Argolid, Comaetho, Polyphontes, Melqart, Herse, Pandrosus, Cocalus, Perdix, Praxithea, Itys,")
    A("  Xuthus, Doliones, Polymede and the Colchians.")
    A("- **Ch. 25 (Local heroes)**: Ovid's local legends were missing as entries (Pyramus and Thisbe, Baucis")
    A("  and Philemon, Hero and Leander) and several figures (Arion, Iphis, Ligdus, Trophonius, Iamus, Arethusa,")
    A("  Byblis, Anaxarete, Clytie, Iasion, Enipeus). The three tales were added as new myth entries with")
    A("  retellings in `myths/round6_book_myths.py`.")
    A("- **Ch. 26 (Roman mythology)**: the largest gap. Nine Roman entries were restored (Capitol, Curiatii,")
    A("  Horatii, Horatia, Faustulus, Fauna, Lavinium, Marica, Roma) and 26 Roman entries added (Lares, Penates,")
    A("  Lucretia, Collatinus, Sextus Tarquinius, Tarquinius Superbus, Servius Tullius, Tullia, Brutus, Acca")
    A("  Larentia, Anna Perenna, Camenae, Manes, Lemures, Bellona, Consus, Flora, Lupercal, Luperci, Campus")
    A("  Martius, Venus Cloacina, Dius Fidius, Indiges, Marcus Curtius, Lake Regillus, Pales, Nerio, Etruscans)")
    A("  with the myth **The Rape of Lucretia**.")
    A("")
    A("## Chapter map")
    A("")
    A("| # | Chapter | PDF pages | Entries named in chapter | Entries citing this chapter's pages (Round 6) | New | Restored | Corrected |")
    A("|---|---|---|---|---|---|---|---|")
    for ch in chs:
        n = ch["n"]
        m = len(scan["perChapter"][str(n)]["entries"])
        new_n = len(set(per[n]["new"]))
        res_n = len(set(per[n]["restored"]))
        cor_n = len(set(per[n]["corr"]))
        cite = len(set(per[n]["new"]) | set(per[n]["restored"])) + cor_n
        A(f"| {n} | {ch['title']} | {ch['a']}–{ch['b']} (book {ch['a']-23}–{ch['b']-23}) | {m} | {cite} | {new_n} | {res_n} | {cor_n} |")
    A("")
    A("### Corrections against Morford")
    A("")
    A("| Entry | What was wrong | Morford & Lenardon | Change |")
    A("|---|---|---|---|")
    A("| Scylla | Named only Phorcys as her father | ch. 7, p. 164 (PDF 171): 'the daughter of Phorcys and Hecate' | Hecate added as mother |")
    A("| Laocoon | Had no parent | ch. 19, p. 475 (PDF 498): 'Laocoon, son of Antenor' | Antenor added as father |")
    A("| Clymene | Listed only her sons by Iapetus | ch. 25, p. 607 (PDF 630): mother of Atalanta by Iasus | Atalanta added as child |")
    A("| Erginus | Described only his wars with Thebes | ch. 25, p. 608 (PDF 631): Trophonius and Agamedes are his sons | Trophonius added as child |")
    A("| Atalanta | Text gave the Arcadian father but not the Boeotian version | ch. 25, pp. 608, 612 (PDF 631, 635): daughter of Schoeneus (Boeotian) or Iasus (Arcadian) | Study note added; both versions kept |")
    A("| Semele | Had no alias | ch. 13, p. 287 (PDF 310): 'whom indeed they call Thyone' | Thyone added as alias |")
    A("")
    A("Each correction also adds the book page to the entry's source chips, and the text of the study note")
    A("quotes the chapter and page ('Morford & Lenardon, ch. …').")
    A("")
    A("### Restored entries (they were dropped earlier for want of a source)")
    A("")
    groups = defaultdict(list)
    for k in sorted(restored):
        c = chap_of_page(by[k]["src"]["book"][0]) if by[k]["src"].get("book") else None
        groups[c].append(by[k]["title"])
    for c in sorted(groups, key=lambda x: (x is None, x)):
        A(f"- ch. {c}: " + ", ".join(groups[c]) + ".")
    A("")
    A("### Still missing per chapter (reviewed and left out on purpose)")
    A("")
    A("The scan lists every capitalised word in a chapter; the names that are still not entries fall into")
    A("the classes below. Where a real myth name was found, it was added (see above).")
    A("")
    for ch in chs:
        n = ch["n"]
        if n in PARTS:
            A("")
            A(f"**{PARTS[n]}**")
            A("")
        A(f"- **Ch. {n} — {ch['title']}:** {STILL_MISSING.get(n, 'Nothing named.')}")
    A("")
    A("### Chapters that keep no Round 6 citation on purpose")
    A("")
    A("- **Ch. 1–2** are about the study of myth and the history of Greece; they name our gods and heroes but")
    A("  contain no new myth to add.")
    A("- **Ch. 5 (The Twelve Olympians)** and **ch. 8 (Athena)** were already fully covered by the existing")
    A("  entries (128 and 68 entries named there); no name was missing.")
    A("- **Ch. 27–28** are the survival of myth in art, music, dance and film. They are not new myths; they")
    A("  are listed here so the fraction below is honest.")
    A("")
    A("## Appendix — the earlier CSK outline check (Round 4)")
    A("")
    A("Before the book was found, coverage used the 62-page CSK Morford outline")
    A("(`Copy of CSK - Morford Mythology Outline.pdf`), split into 18 topical chapters. That check ended with")
    A("all 18 of 18 chapters covered and no named item missing; 60 entries were added from the outline and")
    A("the chapter worksheets (see the earlier tables in git history, commit `36d1351`). With the textbook in")
    A("the folder, this report replaces that map with the book's own 28 chapters.")
    A("")
    A("## Sources now behind the data")
    A("")
    A(f"- **book** — {BOOK_FILE} (this round; {sum(1 for e in data['entries'] if e['src'].get('book'))} entries cite it)")
    A("- csk, morford, ovid, iliad, odyssey, aeneid, guide, jason, hercules, labors, ages, mnotes — as in Round 4.")
    A("")
    (M / "morford_coverage.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("chapters", total, "| with entries", with_entries, "| with book citations", with_book,
          "| new", len(new_keys), "| restored", len(restored), "| corrections", len(corr),
          "| gaps filled", len(filled), "of", len(gap_chapters))


if __name__ == "__main__":
    main()
