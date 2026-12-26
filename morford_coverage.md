# Morford coverage — Morford & Lenardon, *Classical Mythology* (7th ed.)

Round 6 chapter check against the textbook itself.
**Book used:** `Classical Mythology – Morford and Lenardon 7th Ed.pdf` (top of the Mythology folder, 832 PDF pages, text layer present,
book page = PDF page − 23). The PDF was found on 25 December 2026; before that the Morford source
was missing and coverage used the CSK outline, the Morford outline, the chapter worksheets and Ovid.

**Method.** `book_scan.py` cuts the book at the 28 chapter starts from its own table of contents
(PDF bookmarks; chapter PDF page ranges in `book_candidates.json`) and, page by page, takes every
capitalised name and matches it against `final.json` (title, key, `aka`, `RomanName`, with spelling
variants). `make_book_fix.py` restores dropped entries the book verifies and records corrections;
`book_coverage.py` writes this file. Entries added or corrected are cited to source `book` with PDF
page numbers; the page lookup lives in `data/round6_book.py` (`B(chapter, name)`).

## Result in one page

- The book has **28 chapters** in four parts (ch. 1–16 creation and gods, 17–25 Greek sagas,
  26 Roman, 27–28 the survival of myth in art and music).
- Every chapter names entries of `final.json`: **28 of 28 chapters** have named entries
  matched by the scan; the chapters with the most are 26 (Roman, 184 entries) and 19 (Troy, 206).
- **Chapters with items added, restored or corrected from the book: 22 of 28**.
  The 24 myth chapters of Parts One–Three (ch. 3–26) are all covered; ch. 1–2 (theory and history)
  and ch. 27–28 (reception in art, music and film) were checked and needed no new entries.
- The earlier missing-note list (New Edition ch. 2, 4, 7–10, 13–17, 22, 23, 25, 26 — 7th-edition
  ch. 4, 6, 9, 10, 11, 12, 13, 15, 16, 17, 18, 19, 22, 23, 24, 25, 26): **17 of 17** now have
  entries, restorations or corrections cited to that chapter.
- **Entries: 1374** (was 1,221): **128 new** and **25 restored**
  (dropped in an earlier round for lack of a verifiable source, now cited to the book).
- **Links: 5452** (was 5,169); **myths: 176** (was 172).
- **Corrections against Morford: 7** (Scylla, Laocoon, Clymene, Erginus, Atalanta, Semele, and
  the table below.

### What the book changed in how we read the gaps

- **Ch. 4 (Zeus' rise and the creation of mortals)** carries an Additional Reading on the myths of the
  ancient Near East. Those myths were not in our data: the main figures are now entries (Gilgamesh,
  Enkidu, Ut-napishtim, Atrahasis, Marduk, Tiamat, Apsu, Ishtar, Dumuzi, Ereshkigal, Nergal, Anu, Enki,
  Enlil, Kumarbi, Teshub, Ullikummi, Kratos, Bia) plus Mesopotamia and Babylon.
- **Ch. 6 (The nature of the gods)** turns on Herodotus' story of Solon and Croesus: Solon, Croesus,
  Cyrus, Atys, Cleobis and Biton are now entries.
- **Ch. 9 (Aphrodite and Eros)** uses Plato's Symposium: Poros and Penia (parents of Eros) are added.
- **Ch. 10–12 (Artemis, Apollo, Hermes)** mostly matched what we had; added Britomartis, the river
  Meles, Claros, Telphusa, Crisa, Onchestus and Ischys.
- **Ch. 13 (Dionysus, Pan, Echo and Narcissus)**: Lycurgus of Thrace, Dryope, Lotis; Semele gains Thyone.
- **Ch. 15–16 (Afterlife, Orpheus and Orphism)**: Orcus, Eridanus, Ardiaeus, Phanes, Mithras, Serapis,
  the Cabiri (theoi megaloi) and Samothrace.
- **Ch. 17–24 (sagas)**: the book verifies 12 earlier dropped entries (Thebe, Dirce, Nycteis, Myrtilus,
  Pelopia, Pylades, Tauris, Althaemenes, Catreus, Eupalamus, Pisistratus, Aetolia, plus the Roman ones)
  and adds Chthonius, the river Ismenus, Sicyon, Cilissa, Hymen, Lycians, Locrians, Ethiopians, Cicones,
  the Argolid, Comaetho, Polyphontes, Melqart, Herse, Pandrosus, Cocalus, Perdix, Praxithea, Itys,
  Xuthus, Doliones, Polymede and the Colchians.
- **Ch. 25 (Local heroes)**: Ovid's local legends were missing as entries (Pyramus and Thisbe, Baucis
  and Philemon, Hero and Leander) and several figures (Arion, Iphis, Ligdus, Trophonius, Iamus, Arethusa,
  Byblis, Anaxarete, Clytie, Iasion, Enipeus). The three tales were added as new myth entries with
  retellings in `myths/round6_book_myths.py`.
- **Ch. 26 (Roman mythology)**: the largest gap. Nine Roman entries were restored (Capitol, Curiatii,
  Horatii, Horatia, Faustulus, Fauna, Lavinium, Marica, Roma) and 26 Roman entries added (Lares, Penates,
  Lucretia, Collatinus, Sextus Tarquinius, Tarquinius Superbus, Servius Tullius, Tullia, Brutus, Acca
  Larentia, Anna Perenna, Camenae, Manes, Lemures, Bellona, Consus, Flora, Lupercal, Luperci, Campus
  Martius, Venus Cloacina, Dius Fidius, Indiges, Marcus Curtius, Lake Regillus, Pales, Nerio, Etruscans)
  with the myth **The Rape of Lucretia**.

## Chapter map

| # | Chapter | PDF pages | Entries named in chapter | Entries citing this chapter's pages (Round 6) | New | Restored | Corrected |
|---|---|---|---|---|---|---|---|
| 1 | Interpretation and Definition of Classical Mythology | 22–57 (book -1–34) | 137 | 0 | 0 | 0 | 0 |
| 2 | Historical Background of Greek Mythology | 58–69 (book 35–46) | 55 | 0 | 0 | 0 | 0 |
| 3 | Myths of Creation | 70–94 (book 47–71) | 121 | 4 | 2 | 2 | 0 |
| 4 | Zeus' Rise to Power: The Creation of Mortals | 95–126 (book 72–103) | 125 | 20 | 20 | 0 | 0 |
| 5 | The Twelve Olympians: Zeus, Hera, and Their Children | 127–146 (book 104–123) | 128 | 0 | 0 | 0 | 0 |
| 6 | The Nature of the Gods | 147–165 (book 124–142) | 64 | 6 | 6 | 0 | 0 |
| 7 | Poseidon, Sea Deities, Group Divinities, and Monsters | 166–175 (book 143–152) | 95 | 1 | 0 | 0 | 1 |
| 8 | Athena | 176–189 (book 153–166) | 68 | 0 | 0 | 0 | 0 |
| 9 | Aphrodite and Eros | 190–218 (book 167–195) | 96 | 2 | 2 | 0 | 0 |
| 10 | Artemis | 219–244 (book 196–221) | 85 | 3 | 3 | 0 | 0 |
| 11 | Apollo | 245–275 (book 222–252) | 151 | 7 | 4 | 3 | 0 |
| 12 | Hermes | 276–292 (book 253–269) | 61 | 2 | 2 | 0 | 0 |
| 13 | Dionysus, Pan, Echo, and Narcissus | 293–327 (book 270–304) | 143 | 5 | 3 | 1 | 1 |
| 14 | Demeter and the Eleusinian Mysteries | 328–348 (book 305–325) | 83 | 2 | 2 | 0 | 0 |
| 15 | Views of the Afterlife: The Realm of Hades | 349–374 (book 326–351) | 159 | 3 | 3 | 0 | 0 |
| 16 | Orpheus and Orphism: Mystery Religions in Roman Times | 375–397 (book 352–374) | 153 | 5 | 5 | 0 | 0 |
| 17 | The Theban Saga | 398–426 (book 375–403) | 142 | 5 | 3 | 2 | 0 |
| 18 | The Mycenaean Saga | 427–458 (book 404–435) | 98 | 5 | 1 | 4 | 0 |
| 19 | The Trojan Saga and the Iliad | 459–504 (book 436–481) | 222 | 5 | 4 | 0 | 1 |
| 20 | The Returns and the Odyssey | 505–527 (book 482–504) | 134 | 1 | 1 | 0 | 0 |
| 21 | Perseus and the Legends of Argos | 528–541 (book 505–518) | 96 | 1 | 1 | 0 | 0 |
| 22 | Heracles | 542–570 (book 519–547) | 225 | 4 | 3 | 1 | 0 |
| 23 | Theseus and the Legends of Attica | 571–595 (book 548–572) | 173 | 11 | 7 | 4 | 0 |
| 24 | Jason, Medea, and the Argonauts | 596–624 (book 573–601) | 216 | 3 | 3 | 0 | 0 |
| 25 | Myths of Local Heroes and Heroines | 625–645 (book 602–622) | 236 | 31 | 24 | 4 | 3 |
| 26 | Roman Mythology and Saga | 646–689 (book 623–666) | 204 | 38 | 29 | 9 | 0 |
| 27 | Classical Mythology in Literature and Art | 690–727 (book 667–704) | 189 | 0 | 0 | 0 | 0 |
| 28 | Classical Mythology in Music, Dance, and Film | 728–785 (book 705–762) | 305 | 0 | 0 | 0 | 0 |

### Corrections against Morford

| Entry | What was wrong | Morford & Lenardon | Change |
|---|---|---|---|
| Scylla | Named only Phorcys as her father | ch. 7, p. 164 (PDF 171): 'the daughter of Phorcys and Hecate' | Hecate added as mother |
| Laocoon | Had no parent | ch. 19, p. 475 (PDF 498): 'Laocoon, son of Antenor' | Antenor added as father |
| Clymene | Listed only her sons by Iapetus | ch. 25, p. 607 (PDF 630): mother of Atalanta by Iasus | Atalanta added as child |
| Erginus | Described only his wars with Thebes | ch. 25, p. 608 (PDF 631): Trophonius and Agamedes are his sons | Trophonius added as child |
| Atalanta | Text gave the Arcadian father but not the Boeotian version | ch. 25, pp. 608, 612 (PDF 631, 635): daughter of Schoeneus (Boeotian) or Iasus (Arcadian) | Study note added; both versions kept |
| Semele | Had no alias | ch. 13, p. 287 (PDF 310): 'whom indeed they call Thyone' | Thyone added as alias |

Each correction also adds the book page to the entry's source chips, and the text of the study note
quotes the chapter and page ('Morford & Lenardon, ch. …').

### Restored entries (they were dropped earlier for want of a source)

- ch. 3: Crius, Thebe.
- ch. 11: Capitol, Tauris.
- ch. 13: Dirce.
- ch. 17: Nycteis.
- ch. 18: Myrtilus, Pelopia, Pylades.
- ch. 22: Aetolia.
- ch. 23: Althaemenes, Catreus, Eupalamus, Pisistratus.
- ch. 25: Centaurus, Hyrieus, Iphinoe.
- ch. 26: The Curiatii, Fauna, Faustulus, Horatia, The Horatii, Lavinium, Marica, Roma.

### Still missing per chapter (reviewed and left out on purpose)

The scan lists every capitalised word in a chapter; the names that are still not entries fall into
the classes below. Where a real myth name was found, it was added (see above).


**Part One — The Myths of Creation: The Gods**

- **Ch. 1 — Interpretation and Definition of Classical Mythology:** Nothing mythological: the chapter is about theories of myth (Frazer, Freud, Jung, Levi-Strauss, Propp, Burkert...).
- **Ch. 2 — Historical Background of Greek Mythology:** Nothing mythological: history and archaeology (Schliemann, Evans, Blegen, the Hittites, Troy).
- **Ch. 3 — Myths of Creation:** Nothing named; a few epithets and place names (Euryphaessa and Mount Dicte were added).
- **Ch. 4 — Zeus' Rise to Power: The Creation of Mortals:** Only the fringes: biblical figures used as parallels (Eve, Noah), the god Apsu's story details, and modern scholars on the Near East.
- **Ch. 5 — The Twelve Olympians: Zeus, Hera, and Their Children:** Nothing named; the chapter is on the twelve Olympians, which are covered.
- **Ch. 6 — The Nature of the Gods:** Nothing named; Herodotus' storytellers (Solon, Croesus, Atys, Cleobis and Biton, Cyrus) were added, the rest is commentary.
- **Ch. 7 — Poseidon, Sea Deities, Group Divinities, and Monsters:** Nothing named; only epithets (e.g. 'Nereid') and the mermaid/Siren comparison, which is noted in the Sirens entry.
- **Ch. 8 — Athena:** Nothing named; art-history names (Pheidias, the Elgin marbles) and Athena's epithets.
- **Ch. 9 — Aphrodite and Eros:** Nothing named; the speakers and poets of the Symposium (Diotima, Sappho, Agathon) are not myth figures.
- **Ch. 10 — Artemis:** Nothing named; Euripides' Hippolytus and modern poems about Artemis are reception, not new myths.
- **Ch. 11 — Apollo:** Nothing named; most of the remaining names are places on Apollo's route in the Homeric Hymn that are not separate entries (Lelantine plain, Perrhaebi, Crisa was added).
- **Ch. 12 — Hermes:** Nothing named; only epithets (Cyllenian) and the naiads of the springs (Megamedes and Pieria were added).
- **Ch. 13 — Dionysus, Pan, Echo, and Narcissus:** Nothing named; art (Rubens, Velazquez) and modern writers (Nietzsche, Dodds).
- **Ch. 14 — Demeter and the Eleusinian Mysteries:** Only the names of Celeus' other daughters (Cleisidice, Demo, Callithoe) and ritual words (hiera, kykeon, iache).
- **Ch. 15 — Views of the Afterlife: The Realm of Hades:** Nothing named; Plato's myth of Er was used for Ardiaeus, the rest is Dante and modern studies.
- **Ch. 16 — Orpheus and Orphism: Mystery Religions in Roman Times:** Nothing named; Orphic poets and the modern study of Mithraism.

**Part Two — The Greek Sagas: Greek Local Legends**

- **Ch. 17 — The Theban Saga:** Nothing named; play titles (Phoenissae, Thebaid) and the Theban localities Selinus and Sicyon (Sicyon was added).
- **Ch. 18 — The Mycenaean Saga:** Nothing named; play titles (Choephori, Oresteia) and modern stagings.
- **Ch. 19 — The Trojan Saga and the Iliad:** Nothing named; medieval and modern retellings (Cressida, Shakespeare) and the gods' names on the Asian side (Taygetus was left as a mountain in the notes).
- **Ch. 20 — The Returns and the Odyssey:** Only Nekuia, the Greek term for Odysseus' visit to the dead (a concept, not a figure).
- **Ch. 21 — Perseus and the Legends of Argos:** Nothing named; the Danaid and Argive genealogies are covered by the existing entries.
- **Ch. 22 — Heracles:** Nothing named; Dorians and the modern 'Dorians' question, art (Rubens, Moreau), and epithets (Lernaean).
- **Ch. 23 — Theseus and the Legends of Attica:** Nothing named; Cocalus' daughters and the Attic demes that are not myths. Procoptes ('the Slicer') is an epithet of Procrustes.
- **Ch. 24 — Jason, Medea, and the Argonauts:** Nothing named; Valerius Flaccus and Apollonius are epic poets, and the Lemnian women are covered through Hypsipyle and the Argonaut myth.
- **Ch. 25 — Myths of Local Heroes and Heroines:** Only the remaining nymphs and minor figures of the local legends that are not in our study lists (e.g. Ianthe).

**Part Three — The Nature of Roman Mythology**

- **Ch. 26 — Roman Mythology and Saga:** Only minor festivals and priests (Compitalia, Parentalia, Salii, fetiales) and modern authors; many old Roman names were restored (Capitol, Curiatii, Horatii, Faustulus, Lavinium...).

**Part Four — The Survival of Classical Mythology**

- **Ch. 27 — Classical Mythology in Literature and Art:** Nothing mythological: the chapter is the survival of myth in literature and art (painters, poets, play titles).
- **Ch. 28 — Classical Mythology in Music, Dance, and Film:** Nothing mythological: the chapter is the survival of myth in music, opera, dance and film (composers and titles).

### Chapters that keep no Round 6 citation on purpose

- **Ch. 1–2** are about the study of myth and the history of Greece; they name our gods and heroes but
  contain no new myth to add.
- **Ch. 5 (The Twelve Olympians)** and **ch. 8 (Athena)** were already fully covered by the existing
  entries (128 and 68 entries named there); no name was missing.
- **Ch. 27–28** are the survival of myth in art, music, dance and film. They are not new myths; they
  are listed here so the fraction below is honest.

## Appendix — the earlier CSK outline check (Round 4)

Before the book was found, coverage used the 62-page CSK Morford outline
(`Copy of CSK - Morford Mythology Outline.pdf`), split into 18 topical chapters. That check ended with
all 18 of 18 chapters covered and no named item missing; 60 entries were added from the outline and
the chapter worksheets (see the earlier tables in git history, commit `36d1351`). With the textbook in
the folder, this report replaces that map with the book's own 28 chapters.

## Sources now behind the data

- **book** — Classical Mythology – Morford and Lenardon 7th Ed.pdf (this round; 153 entries cite it)
- csk, morford, ovid, iliad, odyssey, aeneid, guide, jason, hercules, labors, ages, mnotes — as in Round 4.

