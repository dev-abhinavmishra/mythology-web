# the myth web — gods, heroes and myths, linked

An offline study set built from every PDF in this Mythology folder. Round 5 rebuilds it around the
myths. The home page is a **library of 176 myth retellings in 15 cycles**. Each myth opens as a
numbered story with a cast, key places, key terms, sources with chapters and pages, and variants.
Every figure has a page. The constellation map is kept as the **cast web**, a support view entered
from a myth or a figure. The full web has two views, **By type** (six labelled zones) and **Story
order** (one station per myth, in library order). The **Timeline** button opens seven more views
in the same page: Axis, List, Phases, Genealogy, Groups, Types and Connections. The site is one
page.

## What is in this folder

| File | What it is |
| --- | --- |
| `index.html` | the myth web (home page). **Home = the myth library**: 176 myths in 15 cycles as cards, with search by Greek or Roman name and filters by cycle, figure, place and source. **Myth reader** (`#m=<key>`): title with Roman form, hook, numbered story sections with linked names, cast with roles, key places, key terms, sources with chapters and pages, variants and notes, and what to open next. **Figure page** (`#f=<key>`): Greek and Roman names, study note, family, the myths the figure appears in with roles. **Cast web** (`#web`, `#cast=<myth>`, `#around=<figure>`): the old constellation map as a support view, 2D/3D, pin trail, focused on a myth's cast or a figure and one click to widen. The full web has two layouts: **By type** (default: six labelled zones, one per type) and **Story order** (entries in the order they first appear across the myths, one station per myth in library order, then a band for entries not in any myth). **Study notes** show or hide the notes. **Timeline** (`#timeline`, `#timeline=<tab>`): seven views in the same page: Axis (default), List, Phases, Genealogy, Groups, Types, Connections. Reachable from the top bar, from every cast-web entry panel ("Timeline & list →") and from the footer. In the Timeline view, the **Study notes** button shows or hides the notes under each list card and in entry panels, and "Print this view" prints a readable list of the entries in that view. |
| `mythology-web.html` | Small redirect page (Round 9): sends old links to `index.html`, keeping the address part after `#` (for example `mythology-web.html#web` goes to `index.html#web`). It holds no data. |
| `mythology-timeline.html` | Small redirect page (Round 8, moved in Round 9): sends old links to the Timeline view in `index.html#timeline` (old tab hashes such as `#list` map to `#timeline=list`). It holds no data. |
| `screenshots/` | Screenshots at 1440 and 390 wide for the library, myth reader, figure page, focused cast web, cast web 2D and 3D, and the timeline views. See the list at the end of this file. These stay on this computer; the GitHub repo does not hold them. |
| `final.json` | All entries with type, phase, mythic order, description, short tagline, source pages, relation fields, `romanName` where a Roman name exists, importance (`imp`, `rank`, `mentions`), and Round 10 `bd`: short passages from Morford & Lenardon, Classical Mythology (7th ed.), each with chapter and PDF pages (`src.book` lists the same pages). |
| `myths.json` | The 176 myth retellings (Round 5, extended in Round 6). For each myth: cycle, hook, lead figures, numbered sections (with `[[entry key]]` links inline), cast with roles, key places, key terms, sourced variants, a depth note when the sources are thin, and the citations (source, pages, CSK chapter). Built by `build_myths.py` from `.freebuff/extract/myths/*.py`; `build_book_notes.py` adds the Round 10 `bd` passages from the textbook and the book citation to every myth. |
| `links.json` | The link graph: typed links, relation labels and link statistics. |
| `README.md` | This file: what was built, the extraction report, importance, performance numbers, and how to rebuild. |
| `TIMELINE.md` | How the mythic order works and what each of the seven views of the Timeline view (`#timeline`) shows. |
| `morford_coverage.md` | Round 6 chapter check against the Morford & Lenardon textbook (7th ed.): all 28 chapters, what is covered, what was added, restored or corrected from each chapter, and what was left out. The earlier CSK outline check (18 topical chapters) is kept as an appendix. |
| `.freebuff/extract/` | The pipeline: data modules, builders, and checks. Roman History is not touched. |

## What the GitHub repo holds

The repo holds only the project: `index.html` (the built page), the two small redirect pages
`mythology-web.html` and `mythology-timeline.html`, `final.json`, `links.json`, `myths.json`,
`README.md`, `TIMELINE.md`, `morford_coverage.md`, and `.freebuff/extract/` (data modules, builders,
checks, page assets, the small data files the build reads, and `text/`). The build reads `text/`
for citations and importance scores, so it stays in the repo. The study folders, `screenshots/`,
`text_extra/`, the NJCL results text files, and the scan dumps (`book_candidates.json`,
`outline_candidates.json`) stay on this computer only and are listed in `.gitignore`.

The site is one self-contained HTML page, `index.html`. It holds the data, styles, and
scripts inside the file. It makes no network requests and needs no server. Open it by
double-clicking. `mythology-web.html` and `mythology-timeline.html` are small redirect pages for
old links. A web host therefore shows the full site at the root address: the live copy at
`https://mythology-web.vercel.app/` loads `index.html` directly.

**Round 6** found the Morford & Lenardon textbook in the folder (`Classical Mythology – Morford and
Lenardon 7th Ed.pdf`, 832 pages, text layer present) and used it as source `book`. `final.json` now
has **1,374 entries** (1,221 + 128 new + 25 restored) and `links.json` **5,452 links**; `myths.json`
has **176 myths** (4 new retellings: Pyramus and Thisbe, Baucis and Philemon, Hero and Leander, and
in Roman legend The Rape of Lucretia). See the Round 6 section below and `morford_coverage.md`.

Round 5 adds `myths.json` (see below) and the three views built from it.

## Round 10 — book detail and book citations from Morford and Lenardon

The page now shows what the textbook says, with the book named at the point of use.

- **`build_book_notes.py`** (new build step) reads the extracted text of *Classical Mythology*, 7th ed.
  (832 PDF pages, 28 chapters) and gives every entry and every myth 1–3 short passages from the book.
  For each passage it stores the chapter, the PDF page range and the text. Entries get them in
  `final.json` as `bd` (list of `[chapter, first_page, last_page, text]`); myths get the same
  `bd` in `myths.json`, and the book pages go into the myth's `citations` list as
  `{"key": "book"}`. The same pages are added to the entry's `src.book`.
- **Where it shows.** The cast-web and timeline entry panels, the figure pages and the myth reader
  all show a **From Morford and Lenardon, Classical Mythology, 7th ed.** section with one short
  paragraph per passage, and under each paragraph its citation
  ("Morford and Lenardon, Classical Mythology, 7th ed., ch. 8, p. 176"). The Sources list and the
  source chip on every page now name the book with its pages. The footer reads "Built from
  Morford and Lenardon, Classical Mythology (7th ed.) and the Mythology study notes: …".
- **Coverage after the build:** 1,064 of 1,374 entries have book detail (1,886 passages, 257 kB of
  text, 616 book pages cited) and 176 of 176 myths have it (348 passages, 56 kB of text). The other
  310 entries do not appear in the book text (they come from the study outlines only), so they keep
  their notes detail and notes sources. The passages are quoted from the book as printed, chosen by
  name, chapter and how much the page talks about the name; they are not rewritten. The page file is
  now 1,958 KB (2,004,754 B), up from 1,576 KB in Round 9.

## Round 9 — the page is `index.html`, and dot size shows importance clearly

- **Built page renamed to `index.html`.** The web host serves `index.html` at the root address, so
  `https://mythology-web.vercel.app/` now opens the site. `build_web_page.py` writes `index.html`;
  `mythology-web.html` is now a small redirect page to `index.html` that keeps the part after `#`.
  `mythology-timeline.html` points to `index.html#timeline`. The check scripts open `index.html`.
- **Dot size.** `nodeRadius` in `web.js` now uses a steeper curve, `1.5 + 12.5 * imp^1.3`
  (importance 0..1): the smallest dot is 1.5 and Zeus is 14.0 in map units, about 9 times as large
  in radius. On screen at full zoom out the dot radius runs from about 1.2 px to about 12 px
  (2D) and 1.4 px to about 13–16 px (3D); zoomed in, the biggest dot reaches about 30 px. The
  same sizes are used in By type and Story order, 2D and 3D. The look and palette are the same.
- **Labels avoid dots.** Label placement now tries 14 places around its node (both sides, above,
  below, and a wider ring). It uses the first place that touches no other label and no dot, keeps
  a named dot clear in every case, and hides a minor name if no clear place near its dot exists.
  `check_webviews.py` checks at fit and at 12 zoom steps (4 in, 8 out) for both views, both modes
  and both widths that labels never overlap each other, never cover a named dot, and stay visible
  when zoomed out.

## Round 8 — one page: the timeline views move into the myth web

Round 8 merges the old timeline page into the web page. The site is now a single page,
`index.html`.

- **Where it went.** The seven timeline views are one more view of `index.html`, opened by
the new **Timeline** button in the top bar. Addresses: `#timeline` (last tab used, Axis at first)
and `#timeline=<tab>` for `axis`, `list`, `phases`, `genealogy`, `groups`, `types`, `connections`.
The view switch stays as it was: **Myths** (library), **Cast web** and **Timeline**. Inside the
cast web, **By type | Story order** and **2D | 3D** are unchanged.
- **What came over:** the axis with its six era (phase) bands and phase rail, type filters, zoom
slider and labels; the List view with its search, phase and type filters and sort; the Phases
cards; the Genealogy trees; the Groups cards and tags; the Types cards; the Connections list with
its relation picker and name filter; "Print this view"; and the entry panel (drawer) with its
links to the story or figure page and the cast web. By type and Story order were not duplicated.
- **What was retired:** `build_timeline_page.py` and its step in `build_all.py`, and the old
timeline page. `mythology-timeline.html` is now a 1 KB redirect page to `index.html#timeline`
for old links and bookmarks; it holds no data.
- **How it fits without slowing the page.** The Timeline view is only drawn when you first open
it. At page load only its addresses and small helpers are set up. Its elements got new ids where
they would have clashed with the cast web (`#tlDrawer`, `#tlBackdrop`, `#tlTip`); the two panels
share one print block and one Study notes button, and the cast-web detail hook and the timeline
drawer hook now sit in a small list in `common.js` (`MYTH.detailHooks`, `MYTH.closeHooks`).
- **Checks and docs.** `check_timeline2.py`, `check_round2b.py`, `check_roman.py`, `check_library.py`,
`smoke.py` and `smoke_extra.py` now open the timeline views on `index.html#timeline` and
use the new ids; `check_library.py` checks the Timeline button and the footer link.

## Round 7 — the myth web

The site has its own name and voice. It is **the myth web**, with the line **gods, heroes and
myths, linked**. The old working names ("Myths of Greece and Rome — Study Library", "Mythology in
Mythic Time", "Mythology study library") and the word "atlas" are gone.

Audit result: the app code (`web.js`, `timeline.js`, `library.js`, `common.js`, `style.css`,
`library.css`) and the builders contained **no** "Certamen" wording, no certamen levels, rounds,
toss-up or bonus terms, no buzz or buzzer wording, and no "study for certamen" copy. Those words
were already absent, so nothing of that kind had to be removed from the UI. The only such
leftovers were in data and docs: the notes on the four results PDFs ("Contest results booklet …
NJCL Convention" in `data/sources.py`, `final.json` and README) and a line in `morford_coverage.md`.

What changed:

| Where | Before | Now |
| --- | --- | --- |
| `<title>` of both pages | Myths of Greece and Rome — Study Library / Mythology in Mythic Time — Timeline, Genealogy & Connections | the myth web — gods, heroes and myths, linked / the myth web — timeline, genealogy and connections |
| Header line (eyebrow) | Mythology study library · Myth retellings, casts and sources / Mythology study library · Timeline and genealogy (optional extra) | gods, heroes and myths, linked / gods, heroes and myths, linked · Timeline and genealogy (optional extra) |
| Header name (`<h1>`) | Myths of Greece and Rome / Mythology in Mythic Time | the myth web (both pages) |
| Meta description | none | added to both pages |
| Browser tab for the library view (`library.js`) | Myths of Greece and Rome — Study Library | the myth web — gods, heroes and myths, linked |
| Print heading (`web.js`) | Mythology of Greece and Rome — entries in view | the myth web — entries in view |
| Data title and subtitle (`final.json` `meta`) | Mythology of Greece and Rome / A study atlas built from the Mythology notes | the myth web / gods, heroes and myths, linked |
| Timeline page copy | "the atlas orders stories…", "Six types make up the atlas…", "All links in the atlas…" | "the myth web …" |
| Footer of the timeline page | — | opens with the line "the myth web — gods, heroes and myths, linked" |
| Results PDF notes (`sources.py`, `final.json`, README) | Contest results booklet (all subjects), 2022 NJCL Convention | Not a study source: past results booklet, 2022 |
| `morford_coverage.md` (ch. 25 note) | not in NJCL lists | not in our study lists |
| README and TIMELINE.md | old names, "atlas" | the myth web, the new name |

Nothing was removed from the features: the myth library and reader, figure pages, both cast-web
views (By type | Story order), the 2D/3D switch, the pin trail, study notes, entries, and the
timeline page with its seven views all stay. The palette and design are unchanged. File paths in
the folder (for example `Advanced Myth Guides/`, `Past Tests and Results/2022 NJCL Results.pdf`) are
never renamed; they are the real names of Abhinav's files. "Round N" in this README is the build
history of the site, not a quiz round.

## Round 6 — the Morford textbook

- **Found:** `Classical Mythology – Morford and Lenardon 7th Ed.pdf` at the top of the Mythology folder
  (832 PDF pages, 84 MB, text layer present; 15 pages are blank or plates). No OCR was needed.
  The file was left where it was; it is not committed (84 MB, and it is Abhinav's file).
- **Read:** `extract_sources.py` extracted the text to `.freebuff/extract/text/` and the new source `book`
  was added to `sources.py`. `book_scan.py` cut the book at the 28 chapter starts of its own table of
  contents and matched every name in each chapter against `final.json`; the result is in
  `book_candidates.json`. Page numbers in citations are PDF pages; book page = PDF page − 23.
- **Report:** `morford_coverage.md` now follows the book's 28 chapters: per chapter, the entries the
  book names, the entries added, restored or corrected from that chapter, and what was left out on
  purpose. 28 of 28 chapters name entries of ours; 22 of 28 have items added, restored or corrected
  from the book's pages (ch. 1–2 theory and history and ch. 27–28 art, music and film needed none;
  ch. 5 and ch. 8 were already complete).
- **Added:** `.freebuff/extract/data/round6_book.py` holds **128 new entries** (Near Eastern myth in
  ch. 4, the Herodotus story of ch. 6, Poros and Penia, Artemis/Apollo/Hermes places and figures,
  Dionysus, Orpheus and the mystery cults, the saga figures, Ovid's local legends of ch. 25 and the
  Roman gods, figures and places of ch. 26) and **four new myth entries** with retellings in
  `.freebuff/extract/myths/round6_book_myths.py`: Pyramus and Thisbe, Baucis and Philemon, Hero and
  Leander, and The Rape of Lucretia. Every one is cited to its `book` page.
- **Restored:** `book_fix.json` (written by `make_book_fix.py`) brings back **25 entries** that an
  earlier round had dropped for lack of a verifiable source (Thebe, Dirce, Nycteis, Myrtilus, Pelopia,
  Pylades, Tauris, Althaemenes, Catreus, Eupalamus, Pisistratus, Aetolia, Capitol, Curiatii, Horatii,
  Horatia, Faustulus, Fauna, Lavinium, Marica, Roma, ...). 69 entries remain dropped.
- **Corrected against Morford (7):** Scylla (mother Hecate, ch. 7), Laocoon (father Antenor, ch. 19),
  Clymene (Atalanta as her child, ch. 25), Erginus (Trophonius as his son, ch. 25), Atalanta's two
  versions noted (Schoeneus, ch. 25), Semele gains the alias Thyone (ch. 13), and Crius gains his
  parents Uranus and Gaia (ch. 3). Each adds the book page and a study note naming the chapter.
- **Totals after Round 6:** 1,374 entries, 5,452 links, 176 myths (was 1,221 / 5,169 / 172).
  The browser checks that used to hard-code 1,221 / 172 / 173 stations now read the counts from
  `final.json` and `myths.json`.

## Extraction report

### PDFs found

The folder holds 16 PDFs (12 study PDFs, including the Morford & Lenardon textbook found in Round 6, and 4 results booklets) and the Morford chapter worksheets (19 .docx files) that are now source `mnotes`.

Study sources (used for citations):

| Key | PDF | Folder | Pages | Entries citing it |
| --- | --- | --- | --- | --- |
| `csk` | Copy of CSK - Morford Mythology Outline.pdf | Advanced Myth Guides | 62 | 816 |
| `morford` | Morford Outline.pdf | Advanced Myth Guides | 15 | 616 |
| `aeneid` | Aeneid with Nikhil Ranjan.pdf | Advanced Myth Guides | 33 | 265 |
| `guide` | myth_study_guide.pdf | Beginner Study Guides | 9 | 218 |
| `ovid` | Dante_s Ovid Outline.pdf | Advanced Myth Guides | 32 | 239 |
| `iliad` | Iliad with Nikhil.pdf | Advanced Myth Guides | 31 | 172 |
| `odyssey` | Odyssey with Nikhil Ranjan.pdf | Advanced Myth Guides | 26 | 155 |
| `book` | Classical Mythology – Morford and Lenardon 7th Ed.pdf | Mythology (top folder) | 832 | 153 |
| `labors` | Copy of The 12 Labors of Hercules.pdf | Heroes | 20 | 72 |
| `jason` | Copy of Copy of Jason and the Argonauts.pdf | Heroes | 13 | 60 |
| `hercules` | Copy of Hercules.pdf | Heroes | 17 | 45 |
| `ages` | Copy of Ages of Man.pdf | The Beginning and Other Deities | 5 | 14 |
| `mnotes` | Morford Worksheets (Old and New Edition Notes) | Morford Worksheets | 24 | 1 |

One entry can cite more than one source, so the column adds up to more than the entry count.
All pages of the 12 study PDFs gave text (`manifest.json`); the textbook has a text layer (15 pages are
blank or plates), so no OCR was needed. The `mnotes` source is the 19 Morford
chapter worksheets (New and Old Edition) merged into one text with 24 pages: **for `mnotes` the page
number is the chapter number** of the worksheet (New and Old Edition chapters with the same number are
merged on one page). Only Erginus cites it; the other new entries cite the PDFs.

Not used as sources (no mythology study text):

| PDF | Pages | Why it is left out |
| --- | --- | --- |
| Past Tests and Results/2022 NJCL Results.pdf | 182 | Not a study source: past results booklet, 2022 |
| Past Tests and Results/2023 NJCL Results.pdf | 380 | Not a study source: past results booklet, 2023 |
| Past Tests and Results/2024 NJCL Results.pdf | 201 | Not a study source: past results booklet, 2024 |
| Past Tests and Results/2025 NJCL Results.pdf | 164 | Not a study source: past results booklet, 2025 |

The four booklets list scores and awards. They have no gods, heroes, myths, or places to cite.
The file names are kept as they are in the folder.

### Entries per type

| Type | Entries |
| --- | ---: |
| God / goddess | 200 |
| Hero / mortal | 658 |
| Monster / creature | 67 |
| Place | 198 |
| Myth / event | 176 |
| Group | 75 |
| **Total** | **1,374** |

### Entries per phase

| Phase | Entries |
| --- | ---: |
| 1. Creation & the Titans | 126 |
| 2. The Olympians | 269 |
| 3. The Age of Heroes | 571 |
| 4. The Trojan War | 152 |
| 5. The Returns | 138 |
| 6. Rome & After | 118 |
| **Total** | **1,374** |

### Link graph coverage

| Measure | Value |
| --- | ---: |
| Total links | 5,452 |
| Entries with at least one link | 1,374 of 1,374 (100%) |
| Entries with no links | 0 |
| Average links per entry (degree) | 7.94 |
| Average distinct neighbours per entry | 7.33 |
| Highest degree | 167 (Zeus) |
| Bad links (unknown key, self-link) | 0 |

Links by relation:

| Relation | Links | Family |
| --- | ---: | --- |
| parent | 947 | family |
| spouse | 106 | family |
| sibling | 303 | family |
| consort | 160 | family |
| counterpart (Greek ↔ Roman) | 22 | family |
| kills | 148 | conflict |
| fights | 89 | conflict |
| helps | 465 | aid |
| tricks | 115 | aid |
| features (myth → character or place in it) | 1,769 | myth |
| setting (myth → place where it happens) | 363 | myth |
| at (figure → place linked to it) | 625 | myth |
| member (group → member) | 340 | groups |
| founded | 0 | myth |

Link direction follows the relation label: "Zeus → Parent of → Ares" and "Ares → Child of → Zeus"
are one link. Family links also run downward and upward from the same data.

Most connected entries: Zeus (167), Heracles (127), Odysseus (94), Thebes (79),
The Argonauts (78), The Trojan War (78), Athena (77), Apollo (77), The Greek Army at Troy (71),
Aeneas (71), Poseidon (68), Rome (64).

### Three entries linked this round

In round 1 three entries had no links. Each is now linked where the notes support it:

- **Eosphorus** (god, Creation): father of Ceyx (Ovid p. 23).
- **Clymene (mother of Phaethon)** (hero, Creation): consort of Helios and mother of Phaethon
  (Ovid pp. 3–4).
- **Alcathous** (hero, Trojan War): killed by Idomeneus (Iliad p. 18).

A wrong-title duplicate stub, `clymene-catreus`, was removed. The generator was re-run, so the
final build has no entry without a link.

### How the data was checked

- Every entry has at least one source and page. `verify.py` checks each cited page for the entry
  title or a listed alias. Result: 0 citation warnings, 0 bad links, 0 errors.
- 10 alias names used in links (`heracles`, `hercules`, `allecto`, `hippomenes`, `peisistratus`,
  `mount-olympus`, `mount-caucasus`, `lake-stymphalus`, `river-anauros`, `river-pactolus`) are
  mapped to their entry keys by the builder.
- 94 candidate entries were removed because their cited pages could not be found to support them
  (list in `.freebuff/extract/drop.json`). Round 6 restored 25 of them: the textbook prints their
  names in its chapters, so they now carry `book` page citations (list in `.freebuff/extract/book_fix.json`).
- 19 places and rivers that had no links were connected to related myths and figures; most of
  these links are in `extra_links.json`.
- Some keys were renamed to separate entries with the same name, for example `nisus-trojan`,
  `megara-city`, `paphos-hero`, `cyrene-city`, and myth keys such as `oedipus-myth`, `niobe-myth`.
- Duplicate links (the same two entries with the same relation in both directions) are merged.
- The link builder gives every link one direction that fits its label: `features` runs myth →
  character or place, and `member` runs group → member.

### How entries were written

- 1,187 entries come from the hand-written data modules. Their descriptions and taglines are
  written from the text of the study notes. Round 4 adds `.freebuff/extract/data/round4_morford.py`
  (60 entries from the Morford outline chapter check). Round 6 adds `.freebuff/extract/data/round6_book.py`
  (128 entries from the Morford & Lenardon textbook, each cited to its PDF pages by `B(chapter, name)`).
- 175 entries come from `.freebuff/extract/data/auto_minor.py`. The generator makes 229 short
  stubs for minor figures named only in passing; the rest are replaced by fuller hand entries or
  dropped. Round 4 replaced two stubs (`epeius`, `poeas`) with full hand entries. Their descriptions are short lines built from the link that mentioned them, such as
  "Named in the notes. Child of Minos." Each one carries the source page checked by `verify.py`.

### Study notes

Each entry carries a study note in `final.json` (`desc`). The note comes from the study notes for that entry.

| Measure | Value |
| --- | ---: |
| Entries with a study note | 1,374 of 1,374 |
| Full notes written from the sources | 1,187 |
| Short notes for minor figures and places ("Named in the notes." and "A place named in the notes") | 187 |
| Entries with extra quoted lines from the notes (`also`) | 124 entries, 127 quote lines |

A **Study notes** button in the top bar shows or hides the notes. The note text sits in entry panels
and in the list cards of the filtered list (web page) and the List view (timeline). The hint "Study
notes are hidden" shows in entry panels when notes are off. The choice is saved in the browser
(`localStorage`, key `myth-notes-v1`). Printing is not affected: the printed list shows the short
tagline, not the note text.

### Greek and Roman names

- **70 entries carry a `romanName` field** in `final.json` (round 3 had 68; Round 4 adds Phobos -> Timor).
  The list is in `.freebuff/extract/roman_names.json`; `build_entries.py` adds it on every build.
  - 41 Greek entries with a Roman name: Zeus -> Jupiter, Hera -> Juno, Poseidon -> Neptune,
    Hades -> Pluto, Demeter -> Ceres, Hestia -> Vesta, Ares -> Mars, Hephaestus -> Vulcan,
    Athena -> Minerva, Artemis -> Diana, Aphrodite -> Venus, Hermes -> Mercury,
    Dionysus -> Bacchus, Persephone -> Proserpina, Hebe -> Juventas, Eileithyia -> Lucina,
    Eros -> Cupid, Pan -> Faunus, Cronus -> Saturn, Rhea -> Ops, Gaia -> Tellus, Uranus -> Caelus,
    Nyx -> Nox, Eos -> Aurora, Helius -> Sol, Selene -> Luna, Leto -> Latona, Thanatos -> Mors,
    Hypnos -> Somnus, Asclepius -> Aesculapius, Eosphorus -> Lucifer, Melicertes -> Portunus,
    the Fates -> Parcae, the Furies -> Furiae, the Graces -> Gratiae, the Muses -> Musae,
    the Dioscuri -> Gemini, Heracles -> Hercules, Odysseus -> Ulysses, Polydeuces -> Pollux,
    Troy -> Ilium, and (Round 4) Phobos -> Timor.
  - 28 Roman-only gods (for example Faunus, Jupiter, Saturn, Janus) have `romanName` set to their
    own name. They show as the plain name, with no brackets.
- **How a name shows.** A shared helper (`MYTH.dispName`) writes the Greek name first and the
  Roman name beside it: "Zeus (Jupiter)", "Athena (Minerva)", "Heracles (Hercules)",
  "Aphrodite (Venus)", "Odysseus (Ulysses)", "The Fates (Moirae) (Parcae)". If the title already
  holds the Roman name (Troy (Ilium)), it is not repeated.
- **Where it shows.** Map labels on the web page (2D and 3D), timeline Axis labels, the entry
  panel heading, list cards on both pages, the trail list, search results, tooltips, genealogy
  names, group and connection rows, printed lists, and the browser tab title while an entry is
  open. The map label boxes measure the full name, so the no-overlap rule still holds.
- **Search by either name.** The web search box and the timeline List and Connections search find
  an entry by Greek name, Roman name (`name`, `aka`, `romanName`), or key. "hercules" finds
  Heracles (Hercules); "minerva" finds both Minerva and Athena (Minerva). The "Also called" line
  in a panel leaves out the Roman name, because the heading already shows it.
- `counterpart` links still join the 18 Greek gods to 18 Roman gods. Other gods have no
  counterpart link. `domain` is a text field shown in each god's panel. It is not a link or a
  filter.

## Importance ranking

Every entry gets an importance score from 0 to 100, a rank (1 = most important), and a count of
how often the notes mention it. The score is built by `.freebuff/extract/build_importance.py` and
stored on each entry in `final.json` (`imp`, `rank`, `mentions`); the breakdown is in
`.freebuff/extract/importance.json`.

The score has three parts:

1. **Links (45%).** Degree (how many entries link to it) and PageRank over the link graph.
2. **Mentions in the notes (30%).** How often the name appears in the 12 study texts (the Round 6
textbook is now counted too), with a
   small share for how many different sources name it.
3. **Phase role (25%).** A hand-set anchor list for the leads of each phase (Zeus, Heracles,
   Odysseus, and so on), or the entry's degree percentile inside its own phase. The build stops
   with an error if an anchor key is not an entry in `final.json`.

Top of the list (after Round 6): Zeus 100, Heracles 98.5, Odysseus 85.3, Apollo 79.6, Athena 78.5,
Aeneas 75.6, Poseidon 72.5, Theseus 69.9, Hera 68.6, Rome 67.8, Achilles 66.5, The Argonauts 65.9.
Median score 12.8.

Where importance is used:

- **Node size** on the cast web and the timeline axis: radius grows with importance. On the
  cast web (Round 9) the radius runs from 1.5 units for the smallest entry to 14.0 for Zeus, about
  9 times; at full zoom out on screen that is about 1.2 px to 12 px. Heracles, Odysseus, Athena,
  and Achilles are clearly larger than the crowd, and minor entries are clearly smaller.
- **Labels**: at full zoom out only the top names carry a label. Zoom in and more names appear;
  on the timeline axis, zooming to a phase shows that phase's key names, and zooming further
  shows the most important names inside the view, including minor ones.
- **Lists**: the Timeline List view can sort by importance, and Phase, Group, and Type cards put
  key names in importance order.

## Round 5: the myth library

Round 5 changes the order of the site: myths first, names and maps second.

### What the library contains

| Measure | Value |
| --- | ---: |
| Myths with a retelling | 172 of 172 myth entries |
| Cycles | 15 |
| Numbered story sections | 565 |
| Words in the retellings | 24,663 (average 140 per myth, 3.2 sections) |
| Inline links in the stories, checked by `verify.py` | 1,746 |
| Cast entries with roles | 1,182 (2 to 12 per myth) |
| Myths with a plain depth note (sources thin) | 28 |
| Variants and notes | 352 (338 cited to a source page, 14 plain source notes) |
| Source-page citations on myths | 404 source groups (530 pages) |

The 15 cycles: Beginnings and the First Gods (7), The Rise of Zeus (3), The Olympians (11),
Demeter and Persephone (2), The House of Cadmus and Thebes (7), Heracles (20), Theseus and Athens (7),
Perseus and the Early Heroes (5), Jason and the Argonauts (8), The Houses of Atreus and Pelops (5),
The Trojan War (24), The Returns (27), Aeneas (12), Love and Transformation Tales (29),
Roman Legend (9).

### How a myth is built

- `myths.json` is built by `build_myths.py` from the myth modules in `.freebuff/extract/myths/`
  (the lettered cycle modules plus `round6_book_myths.py` for the four myths added in Round 6).
  Each record has a hook, 1–3 lead figures, 2–6 numbered sections, a cast with roles, key places,
  key terms, 1–3 variants or notes, and an optional depth note. Retellings run from 43 to 322
  words (median 136): 16 are short (under 80 words, where the notes are thin), 29 run 160–200
  words, and 20 run over 200 words (the labors, the Iliad and Odyssey books, the Aeneid books and
  the big Ovid tales).
- Every section and variant is written from the sources already in the folder: the CSK Morford
  outline, the Morford outline, the Morford chapter worksheets (`mnotes`), the Ovid, Iliad,
  Odyssey, Aeneid and Jason outlines, the labors and Hercules notes, the study guide, the Ages
  of Man PDF, and from Round 6 the Morford & Lenardon textbook (`book`). No plot fact is added outside those notes. Where the notes give only a line, the
  entry is short and a **Depth note** says so plainly (24 myths carry one).
- Every name, place and term in a retelling links to its entry (or is in that myth's cast, places
  or terms list). `build_myths.py` and `verify.py` check every `[[key]]` link, cast key, lead,
  place, term and variant citation against `final.json` and the source page text.
- **Sources** in the reader show the source, the page numbers, and for the CSK Morford outline the
  chapter number and title (for `mnotes` the page number is the chapter number).
- **Variants and notes** list how another source tells it differently. Each cited variant was
  checked so that a name from the text appears on the cited source page.
- Leader figures with a Roman name give the myth a Roman title on the card and in the reader
  (for example "The Birth of Athena" / "The Birth of Minerva").

### Views and routes in `index.html`

| Route | View |
| --- | --- |
| `#lib` or no hash | Myth library (home): cards grouped in cycles; search by Greek or Roman name; filters for cycle, figure, place and source |
| `#cycle=<cycle>` | Library with one cycle open |
| `#m=<myth key>` | Myth reader: numbered story, cast, places, terms, sources, variants, what to open next |
| `#f=<entry key>` | Figure page: Greek and Roman names, study note, family, myths with roles (a myth key opens the reader) |
| `#cast=<myth key>` | Cast web focused on that myth's cast, with **Widen to all entries** |
| `#around=<entry key>` | Cast web focused on a figure and its links |
| `#web` | Cast web with all 1,374 entries, in the saved layout: **By type** (default) or **Story order** |
| `#e=<entry key>` | Legacy deep link: cast web with that entry open |
| `#timeline` | Timeline view (Round 8): the last timeline tab used, Axis at first |
| `#timeline=axis`, `=list`, `=phases`, `=genealogy`, `=groups`, `=types`, `=connections` | One of the seven timeline tabs |

The myth reader ends with the **next myth in the cycle**, related myths (same cycle or shared
cast), and every figure in the myth. From the reader you can open **See the cast as a web**;
the web opens focused on that cast and fits the view to it.

### Study notes and names

The **Study notes** button is now in the top bar and works on every view. It hides the entry
study note (`desc` and `also` quotes) on the myth reader, the figure page, the cast web detail
panel and the filtered list. The choice is saved in the browser (`localStorage`, key
`myth-notes-v1`) and is on by default. Greek and Roman names show everywhere through the same
`MYTH.dispName` helper: library cards, reader title and lead figures, cast, inline links, figure
pages, the cast web and the timeline.

## Web page features (`index.html`)

These are the features of the **cast web**, the support view. It is entered from a myth
("See the cast as a web") or from a figure page, focused on that cast, and **Widen to all entries**
shows everything. The library is home.

- **Two views of the full web.** A **By type | Story order** switch sits in the web bar, and the
  choice is saved in the browser (`myth-web-arrange-v1`).
  - **By type** (the default for `#web`): the six types (God / Goddess, Hero / Mortal,
    Monster / Creature, Place, Myth / Event, Group) each get a tinted, labelled zone or floor panel
    (3 columns × 2 rows of 1,400 × 1,080 world units). Inside a zone, entries sit in mythic order
    with importance sizing and small jitter. Zone names and counts are drawn on the frame.
  - **Story order**: entries are laid out in the order they first appear in the myths, mixing all
    types. The sequence is the library order: the 15 cycles in order, then each cycle's myths in
    order. A myth's "first seen" entries come from the inline `[[key]]` links in its sections in
    reading order, then any of its cast, lead, places and terms not yet mentioned, so 689 entries
    fall into 172 stations of 22 per row. Each station is a tinted band with its number (and name
    and number when zoomed in). The 671 entries that no myth mentions sit in a gold dashed band
    labelled **NOT IN ANY MYTH** at the end; they are not placed into a station.
  - The focused cast web (`#cast=`, `#around=`) keeps the phase-lane arrangement it always had; the
    switch is hidden while focused and returns when you widen. The same layouts work in 2D and 3D.
    In 3D the nodes spread over x, y and z, and the zones and stations are real box volumes:
    - **By type, 3D:** six terraced blocks. The back row (gods, heroes, monsters) is set back
      (z about −500) and raised 230 units; the front row (places, myths, groups) sits lower and
      nearer (z about +500). Each block has a top and side faces. Inside a block, nodes spread
      over its width, its depth (880 units) and a height band 26–146 units above the top face.
    - **Story order, 3D:** the 172 station blocks form eight terraces. Each row steps back 330
      units in depth and rises 75 units, so the story runs from the near, low front row to the
      far, high back rows. Nodes spread over each block's depth and height. The **NOT IN ANY
      MYTH** band is a wider raised block (base height 600) behind the last row.
    The 3D camera fits each layout's own depth and height, and orbits around its centre. The 2D
    layouts are unchanged.
- **Labels with a selection.** While an entry is selected, only that entry and its direct
  connections show names. Every other label is hidden, in 2D and 3D, in both full-web views and in
  the focused cast web. Connections show in importance order, placed so they never overlap; up to
  90 names can show at once. Hover labels and pinned labels stay hidden too unless they are direct
  connections. When the selection is cleared, labels return to the normal importance rule.
- **2D / 3D switch.** One button pair changes the view. Filters, selection, zoom, and pins stay.
  The focused cast web keeps mythic time on one axis and puts each type in its own lane; the full
  web uses the By type or Story order layout. In 3D the lanes, terraced blocks and stations have
  real depth and height, so you can orbit and tilt them. The 2D view uses one canvas; the 3D view
  uses WebGL point sprites (one shape per type) and lines, plus a thin 2D canvas on top for
  labels, pins, and the trail. If WebGL is not available, the page stays in 2D.
- **3D controls.** Drag to pan, Shift+drag or right-drag to orbit, wheel or pinch to zoom. Toolbar
  buttons also orbit, tilt, and reset the view. Click a node to open its detail panel; search and
  all filters work in 3D.
- **Pin trail.** Open an entry and choose **Pin to trail** (or press `P`). Pins get numbered gold
  markers. Pinned entries that share a link get a thick gold line; a dashed terracotta line
  follows pin order. The trail tray lists the pins in order, shows the relation between each
  step, and lets you reorder, unpin, name, and clear the trail. Pins are saved in the browser
  (`localStorage`), stay marked when filters hide them, and survive a switch between 2D and 3D.
- **Study notes.** The **Study notes** button shows or hides the notes from the sources. Open an
  entry, or open **Read the filtered entries as a list**, to read them. When notes are on, each
  filtered entry shows as a card with its note; when notes are off, the cards keep the name and
  tagline and the panel shows a short hint. The setting is remembered in the browser.
- **Print.** **Print list** prints a readable numbered list of the entries in the current view,
  with type, phase, tagline, and sources. It never prints the canvas. The list follows active
  filters.
- **Keyboard.** Tab to the map; arrows pan; `+` and `-` zoom; `0` or `R` fits; Enter opens the
  entry nearest the centre; `P` pins the selected entry; Esc closes details; `[` and `]` orbit
  in 3D. Links like `index.html#e=herakles` open an entry directly.
- **Performance work.** Typed arrays hold the layout, screen positions, and projections. Edges
  are drawn in one path per link family, and off-screen edges and nodes are skipped. Node shapes
  and labels use a level of detail that depends on zoom. The 3D buffers are built once per filter
  change, not per frame. `window.__mythPerf` exposes start-up time and draw time for benchmarks.

## Design

- Dark Aegean night-sea palette: deep navy ground, warm ivory text, gold and terracotta accents,
  sea-blue and sea-green highlights.
- Display headings use a Baskerville-family serif with italic gold emphasis.
  Body text uses Candara.
- A Greek key (meander) band is drawn in CSS from an inline SVG data URI. It needs no network.
- Each entry type has its own shape and colour: god = gold diamond, hero = terracotta circle,
  monster = rose triangle, place = blue square, myth = sea-green hexagon, group = silver-blue ring.
- The detail panel is docked on wide screens and becomes a bottom sheet on phones.
- On phones, buttons, chips, tabs, list rows, rail buttons, trail buttons, and tree names are at
  least 44 px tall (checked in a 390 px wide browser). Focus outlines are visible. The pages
  respect `prefers-reduced-motion`.
- No external URLs: `check_pages.py` fails if any `http://` or `https://` text appears.

## Performance numbers

Measured with `.freebuff/extract/bench.py` in headless Chrome (channel `chrome`, 1440 × 900
viewport) on the same machine, 1,161 entries and 5,003 links. The "before" file is the round 1
web page (776.9 KB). The "after" columns were measured on the round 2b build: 899.6 KB, with
all inline scripts in ES5. Round 3 adds the Roman names and is 902.1 KB; it was not re-benchmarked,
because the change only makes some label strings longer. Each run zooms in and out for 150
frames; the 3D run also orbits for 120 frames.

| Measure | Before (round 1, 2D only) | After, 2D | After, 3D |
| --- | --- | --- | --- |
| File size | 776.9 KB | 899.6 KB (round 2b) | 899.6 KB (round 2b) |
| Start-up, wall time to first ready frame | 0.91–1.12 s | 0.95 s | 0.97 s |
| In-page start-up (`__mythPerf.initMs`) | not measured | 0.59 s | 0.55 s |
| Zoom frames: average | 21.0–22.2 ms | 16.9 ms | 16.7 ms |
| Zoom frames: median | 18.1–18.6 ms | 16.7 ms | 16.7 ms |
| Zoom frames: 95th percentile | 41.9–42.9 ms | 21.7 ms | 17.2 ms |
| Zoom frames: worst | 53.1–60.9 ms | 34.9 ms | 22.6 ms |
| Zoom frames over 25 ms (of 150) | 23–30 | 3 | 0 |
| 3D orbit + wheel frames: average / p95 / worst | — | — | 16.6 / 17.4 / 30.8 ms (1 of 120 over 25 ms) |
| JS heap after the run | 5.2–6.1 MB | 5.7 MB | 7.4 MB |

Round 4 adds the 60 Morford entries and is 943 KB (web, 965,398 B) and 927 KB (timeline, 949,275 B);
Round 5 adds `myths.json` (398 KB of raw data, 173 KB in the page after the scripts grow); the web
page is now 1,403 KB (1,436,672 B) and the timeline page 927 KB. Neither was re-benchmarked with
`bench.py`, because the added data only makes the embedded JSON larger.

Measured for the two full-web views in headless Chrome (1440 × 900 and 390 × 844, `check_webviews.py`,
1,221 entries, 5,169 links): building the By type layout takes about 6–7 ms and the Story order
layout about 4 ms on a warm load (`__mythPerf.layoutMs`; the first cold load is about 20 ms).
The first 2D draw at fit takes 41 ms on desktop and 31 ms on the phone; later 2D draws take about
10–13 ms, and 3D draws (with the terraced blocks) take about 13 ms on desktop and 12.5–13 ms on
the phone. Applying a view switch and refitting takes about 0.5 ms before the next frame
(`__mythPerf.arrangeMs`). In-page start-up is about 400 ms warm. Both views draw the full 1,221
nodes and 5,169 links. By type uses a 4,200 × 2,160 2D world; its 3D volume is 1,920 deep and
400 high. Story order uses a 7,040 × 3,310 2D world; its 3D volume is 3,150 deep and 760 high.

Start-up time is about the same as in round 2 (0.95–0.97 s; the ES5 output adds 26 KB of script).
Frame time is steady: 2D zoom frames rarely pass 25 ms, and 3D holds 60 fps. The 2D frame cap is
the browser's 16.6 ms animation frame. In the 3D screenshot run, the last frame took 18.2 ms.

Round 6 raises the pages to 1,528 KB (web, 1,527,742 B) and 1,032 KB (timeline, 1,032,721 B).
One fresh run in headless Chrome after Round 6 (1,374 entries, 5,452 links, 1440 × 900) gave:
By type layout 11.3 ms, Story order layout 5.4 ms, in-page start-up 0.51 s, last 2D draw 40 ms on
desktop and 21 ms on the phone (start-up 0.36 s), and 3D draws of 13–14 ms. `bench.py` was not
re-run.

Round 8 merges the timeline views into the same page: the page is 1,574 KB (1,611,846 B)
and `mythology-timeline.html` is a 1.1 KB redirect. Frame time of the cast web did not change in a
before/after run at 1440 × 900 and 390 × 844 (headless Chrome, 1,374 entries, 5,452 links):

| Measure | Round 7 | Round 8 |
| --- | --- | --- |
| In-page start-up, desktop / phone | 0.66 s / 0.46 s | 0.76 s / 0.47 s |
| By type layout, desktop / phone | 6.2 / 9.1 ms | 12.9 / 8.2 ms |
| Story order layout, desktop / phone | 5.1 / 5.3 ms | 15.4 / 5.3 ms |
| 3D draw (By type), desktop / phone | 17.4 / 21.9 ms | 16.4 / 22.4 ms |
| 3D draw (Story order), desktop / phone | 16.5 / 14.2 ms | 14.7 / 13.9 ms |
| Story order 2D draw, desktop / phone | 8.1 / 7.2 ms | 8.1 / 5.6 ms |

Layout numbers vary by a few ms from run to run. The Timeline view is only drawn when you open it:
the first open (the full axis) took 42 ms on desktop and 49 ms on the phone. `bench.py` was not
re-run.

Round 9 renames the page to `index.html` (1,576 KB, 1,614,034 B) and changes dot sizes and label
placement on the cast web. In the Round 9 check run the 3D draw time stayed in the same range as
Round 8: 17.0 ms (By type) and 16.9 ms (Story order) on desktop, 14.7 ms and 12.8 ms on the phone;
the last 2D draw was 47.1 ms on desktop (first draw after a view switch) and 33.1 ms on the phone.
`bench.py` was not re-run.

## How to rebuild

Run from this folder (Git Bash, Python 3.13, Node 20 for the syntax checks):

```bash
python .freebuff/extract/build_all.py
```

`build_all.py` runs:

1. `build_entries.py` — merges `.freebuff/extract/data/*.py`, applies aliases, `drop.json` and
   `extra_links.json`, writes `final.json`.
2. `build_links.py` — derives links and inverse labels, writes `links.json`.
3. `build_importance.py` — scores every entry for importance and rank; adds `imp`, `rank`,
   `mentions` to `final.json`; writes `.freebuff/extract/importance.json`.
4. `build_myths.py` — merges `.freebuff/extract/myths/*.py`, checks every link, key and citation,
   writes `myths.json`.
5. `build_book_notes.py` — Round 10: reads the extracted Morford & Lenardon textbook text and adds
   `bd` (short book passages with chapter and PDF pages) to entries in `final.json` and to myths in
   `myths.json`; adds the cited pages to `src.book` and to the myth citations.
6. `build_web_page.py` — writes `index.html` (library, reader, figure pages, cast web, and
   the timeline views; Round 8).
7. `check_pages.py` — checks JS syntax with Node, parses every inline script (the web page, all
   seven scripts, and the redirect page) as strict ES5 with acorn (`ecmaVersion: 5`), and checks
   for external URLs. This is the ES5 check. `tools/es5check.js` runs acorn (MIT, vendored at
   `tools/acorn.js`).
8. `verify.py` — checks sources, pages, keywords, and links.

`mythology-timeline.html` is a static redirect page (Round 8); no build step writes it.

The JS files in `.freebuff/extract/assets/` (`common.js`, `web.js`, `timeline.js`) are kept in ES5
syntax: `var`, `function`, no template literals. They were produced from the ES6 authoring copies
with Babel (`@babel/preset-env`, target IE 11) once; the build inserts them as they are, so no
transpiler is needed to rebuild. ES5 is a syntax limit only: the pages still use `Map`, `Set`,
`Object.fromEntries` and `String.normalize`, so they need a modern browser.

If you edit a data module in `.freebuff/extract/data/`, run these first:

```bash
python .freebuff/extract/gen_minor.py      # regenerates auto_minor.py from missing link targets
python .freebuff/extract/build_entries.py
python .freebuff/extract/fix_sources.py    # moves or drops citations that do not match their page
python .freebuff/extract/build_all.py
```

Do not clear `.freebuff/extract/drop.json`: `fix_sources.py` adds to it and keeps the old keys.

Browser checks (need a local Chrome and the `playwright` package; screenshots go to the system
temp folder, not the project):

- `check_library.py` — Round 5: library, filters, search by Roman name, myth reader, figure page,
  cast web 2D and 3D focused and widened, study notes toggle and saved choice, pin trail, legacy
  `#e=` link, Timeline button and footer link, text-overlap, clipped-text and console-error checks,
  at 1440 and 390; saves 14 screenshots in `screenshots/`.
- `check_webviews.py` — the two cast-web views at 1440 and 390, in 2D and 3D: By type is the
  default for `#web`, six zones cover every type, no zone or station overlaps another on screen,
  labels at fit show major names only with no overlap and stay inside the map; Story order
  stations match the first-appearance order computed from the library data for all 689 entries,
  the 671 entries not in any myth fill the last labelled band, and station bands mix types; with
  a node selected, only the selected node and its direct connections show labels, with no overlap,
  and clearing the selection restores the importance labels; the pin trail survives every view and
  mode switch; the view choice and pins survive a reload; the focused web hides the switch and
  widening restores the chosen view; prints performance numbers; saves 18 screenshots
  (`web-type-*`, `web-story-*`, including the `-sel-` selection shots).
- `smoke.py` and `smoke_extra.py` — the page on desktop and phone (`#web`, and `#timeline` for the
  timeline views): search, filters, tabs, genealogy, connections, drawer, tap target sizes,
  console errors.
- `check_web2.py` — cast web on desktop 1440 and phone 390, 2D and 3D (`#web`): state kept across the
  switch, 3D click/search/filters, importance sizing, labels at full zoom out (minor hidden),
  pin trail across filters, mode switch, reload, reorder and clear, print list, deep link.
  In 3D, when two node centres nearly coincide (within 1.5 px), the tap picks the larger node
  (then the one nearer the camera), so a minor node cannot block a major one (Round 4).
- `check_timeline2.py` — the Timeline view (`index.html#timeline`) on desktop 1440 and
  phone 390: opens inside the page, all seven tabs, axis labels by importance at zoom levels,
  drawer links to the story or figure page and the cast web, print output for each tab.
- `check_roman.py` — Greek and Roman names: display helper, search by Roman name on the cast web
  and the Timeline list, panel heading, browser title, list cards, timeline labels with no overlap
  at 1440 and 390; saves the four `roman-*.png` screenshots.
- `check_round2b.py` — cast web 2D/3D at 1440 and 390 (`#web`), all seven timeline tabs at 1440
  and 390 (`#timeline`; the timeline views have no 3D mode); axis label budget and the no-overlap
  rule; pin one entry then reload; study notes show/hide (and the saved choice); search that finds
  and flies to an entry; saves the 18 screenshots in `screenshots/`.
- `bench.py <file> [label] [--3d]` — start-up, frame time, and heap numbers.

## Known limits and next round

- `founded` links: the data has no entries that use that relation yet (0 links).
- `romanName` covers 68 entries (40 Greek-to-Roman pairs and 28 Roman-only gods) from standard
  Greek and Roman usage and the notes. More minor figures may have a Roman form not listed yet.
- The Morford and Lenardon textbook file is not in the study materials; only the outline,
  class outline, and chapter worksheets are. Round 4 did the chapter check against the 62-page CSK
  outline and added 60 entries (see `morford_coverage.md`); the check against the textbook chapters
  themselves is still open.
- Start-up time is dominated by parsing the embedded data (about 0.5–0.7 s in the test browser).
- All links, counts, orders, and importance scores are generated from the notes. If a source
  page does not state a fact, the myth web does not add it.
- Not built, by design: quizzes, a paths finder, and print sheets per phase. The site is one
  page (`index.html`); `mythology-timeline.html` is only a redirect for old links.
- The 2D/3D switch and the By type / Story order switch are on the cast web only. The Timeline
  view (`#timeline`) and its seven tabs are 2D, and the timeline does not use the two cast-web
  layouts.
- Selection labels are capped at 90 names. A selected entry with many links (Zeus has 155 direct
  connections) shows only the connections that fit without overlap: 66–67 on a 1440-wide map and
  20–23 on a 390-wide phone at fit.
- **Round 5 depth limits.** The 172 retellings come from the study outlines and worksheets, not
  from the Morford textbook. Where the notes give only a line, the entry is short and says so in
  a **Depth note** (28 myths, mostly the shortest ones). A few names in the stories have no entry
  in `final.json`; they are reworded around or left in plain text outside the linked names.
- The ES5 check covers syntax. Runtime needs a modern browser (`Map`, `Set`, `Object.fromEntries`,
  `String.normalize`).

### Morford textbook search

Round 3 looked for the Morford and Lenardon *Classical Mythology* textbook in the Mythology
folder, its parent folders, and the Documents tree. **The textbook file is not in the study
materials.** What exists instead:

| File | What it is | Pages / files | Status |
| --- | --- | --- | --- |
| Advanced Myth Guides/Morford Outline.pdf | Outline of the textbook (source `morford`) | 15 pages | Already a source; 585 entries cite it |
| Advanced Myth Guides/Copy of CSK - Morford Mythology Outline.pdf | Class notes based on the textbook (source `csk`) | 62 pages | Already a source; 753 entries cite it |
| Morford Worksheets/New Edition Notes | Chapter worksheets: chapters 1, 3, 5-6, 11-12, 18, 19, 20, 21, 24 | 9 .docx files | Source `mnotes` (page = chapter); 1 entry cites it |
| Morford Worksheets/Old Edition Notes | Chapter worksheets: chapters 1, 2, 3, 4, 5-6, 13-14, 15, 16, 17, 18 | 10 .docx files | Source `mnotes` (page = chapter); 1 entry cites it |

**Round 4 (done).** The chapter check was made against the 62-page CSK Morford outline: 18 topical
chapters (the outline has no chapter numbers), 558 matched entries, 506 present before Round 4, and
**60 new entries** were added (28 hero, 13 place, 10 group, 7 god, 2 myth) together with `mnotes`
as a source for Erginus. The full table (chapter, item, present/added) and the remaining gaps are in
`morford_coverage.md`. Regenerate it with `python .freebuff/extract/outline_missing.py` then
`python .freebuff/extract/morford_coverage.py`. After Round 4, 940 of 1,221 entries cite `csk`
or `morford` (805 + 604, some both).

**Still missing: the Morford and Lenardon textbook PDF.** The outline can only show the names it
prints, so the chapters cannot be checked for depth, variants, or names that only the textbook's
main text or notes give. The chapter notes are also incomplete: New Edition notes are missing for
chapters 2, 4, 7-10, 13-17, 22, 23, 25, 26 (Old Edition notes exist only for 1-6 and 13-18). The
textbook (any edition), or at least those chapter notes, would settle those chapters.

## Screenshots

Round 5 screenshots, made by `check_library.py`:

| View | 1440 wide | 390 wide (phone) |
| --- | --- | --- |
| Myth library (home) | `library-1440.png` | `library-390.png` |
| Myth reader | `myth-reader-1440.png` | `myth-reader-390.png` |
| Figure page | `figure-1440.png` | `figure-390.png` |
| Cast web focused on a myth's cast | `cast-web-1440.png` | `cast-web-390.png` |
| Cast web 3D, all entries | `cast-web-3d-1440.png` | `cast-web-3d-390.png` |

Cast web, the two full-web views in 2D and 3D, made by `check_webviews.py`:

| View | 1440 wide | 390 wide (phone) |
| --- | --- | --- |
| By type, 2D | `web-type-2d-1440.png` | `web-type-2d-390.png` |
| By type, 3D | `web-type-3d-1440.png` | `web-type-3d-390.png` |
| Story order, 2D | `web-story-2d-1440.png` | `web-story-2d-390.png` |
| Story order, 3D | `web-story-3d-1440.png` | `web-story-3d-390.png` |
| Story order, 2D zoomed in (station names) | `web-story-2d-zoom-1440.png` | `web-story-2d-zoom-390.png` |
| By type, 2D, Zeus selected (only his labels) | `web-type-2d-sel-1440.png` | `web-type-2d-sel-390.png` |
| By type, 3D, Zeus selected | `web-type-3d-sel-1440.png` | `web-type-3d-sel-390.png` |
| Story order, 2D, Zeus selected | `web-story-2d-sel-1440.png` | `web-story-2d-sel-390.png` |
| Story order, 3D, Zeus selected | `web-story-3d-sel-1440.png` | `web-story-3d-sel-390.png` |

One viewport screenshot per view of the cast web and timeline, made by `check_round2b.py`:

| View | 1440 wide | 390 wide (phone) |
| --- | --- | --- |
| Cast web, 2D Flat | `web-2d-1440.png` | `web-2d-390.png` |
| Cast web, 3D Lanes | `web-3d-1440.png` | `web-3d-390.png` |
| Timeline: Axis | `timeline-axis-1440.png` | `timeline-axis-390.png` |
| Timeline: List | `timeline-list-1440.png` | `timeline-list-390.png` |
| Timeline: Phases | `timeline-phases-1440.png` | `timeline-phases-390.png` |
| Timeline: Genealogy | `timeline-genealogy-1440.png` | `timeline-genealogy-390.png` |
| Timeline: Groups | `timeline-groups-1440.png` | `timeline-groups-390.png` |
| Timeline: Types | `timeline-types-1440.png` | `timeline-types-390.png` |
| Timeline: Connections | `timeline-connections-1440.png` | `timeline-connections-390.png` |

Round 3 adds four screenshots from `check_roman.py` to check that Greek and Roman names show and
never overlap: `roman-web-1440.png`, `roman-web-390.png`, `roman-timeline-1440.png`, and
`roman-timeline-390.png`. All files are in `screenshots/`. Round 4 regenerates all 22 screenshots
from the 1,221-entry build; the no-overlap checks in `check_round2b.py` and `check_roman.py` pass.
Round 5 adds the 12 library screenshots above, taken after the full rebuild of 1,221 entries and
172 myths; `check_library.py` also checks for clipped text and console errors on every view.
