# the myth web — Timeline and Genealogy: how mythic order works

**Round 9: `index.html`.** The built page is now `index.html`, so a web host shows it at the root
address. `mythology-web.html` is a small redirect page to `index.html` that keeps the part after
`#`. On the cast web the dot size now shows importance more clearly (radius 1.5 to 14.0 units,
about 9 times from the smallest entry to Zeus, in 2D and 3D), and labels keep clear of dots.

**Round 8: one page.** The timeline page is merged into `index.html` as the **Timeline**
view (the Timeline button in the top bar; addresses `#timeline` and `#timeline=<tab>`). The old
file `mythology-timeline.html` is now a small redirect page that sends old links to the new view.
Round 5 made the home page the myth library in `index.html` (176 retellings in 15 cycles
after Round 6, a myth reader, figure pages and the cast web). **Round 6** found the Morford &
Lenardon textbook in the folder and used it as source `book`: 128 new entries, 25 restored
entries, 7 corrections and 4 new myths, with the chapter check in `morford_coverage.md`.
**Round 7** gave the site its own name, **the myth web** (line: gods, heroes and myths, linked).
The old name "Mythology in Mythic Time" and the word "atlas" are gone from the page title, header
and copy. No feature is removed; the order and views below are unchanged.
The reading experience does not depend on the timeline view. It is kept because its seven views
still help, and it is reachable from the top bar (Timeline button), from every cast-web entry
panel ("Timeline & list →") and from the footer. The cast web is a support view: it opens focused
on a myth's cast or on one figure, not as the front door. The Timeline view is only drawn when you
open it, so it adds no work to the start of the cast web.

The notes are study outlines. They do not give dates. So the myth web does not put years on the gods
and heroes. It orders every entry by **mythic time**: the place of the story in the story of the
gods and heroes, from the first powers to Rome.

Two parts of the page use this same order:

- The **Timeline** view of `index.html` (`#timeline`) shows it as the Axis view, the List
  view, and the phase cards.
- The cast web in `index.html` (route `#web`) has two layouts, both in 2D and 3D. **By type** (the default) groups entries into six labelled zones, and inside each zone entries follow
  the same mythic order. **Story order** lays entries out by first appearance across the myths in
  library order (cycle order, then myth order), one station per myth, with a final band for entries
  that no myth mentions. In 3D, By type is six terraced blocks (the back row set back and raised),
  and Story order is eight rows of station blocks that step back and rise in depth. While an entry
  is selected, only its own name and the names of its direct connections show. The myth library
  itself is grouped by cycle, not by this axis.

## The six phases

| # | Phase | Start | End |
| --- | --- | --- | --- |
| 1 | Creation & the Titans | Chaos, Earth, Sky | The fall of the Titans |
| 2 | The Olympians | The gods take Olympus | The age just before the heroes |
| 3 | The Age of Heroes | Perseus, Heracles, Theseus, Jason, Thebes, Crete | The heroes before Troy |
| 4 | The Trojan War | The judgement of Paris | The sack of Troy |
| 5 | The Returns | The Greek fleets sail for home | Odysseus reaches Ithaca and Aeneas reaches Italy |
| 6 | Rome & After | Aeneas in Latium, the kings and the early Republic | Later Roman legend and the fame of the heroes |

Why this phase order:

1. **The gods come before mortals.** Creation and the Titanomachy set up the world. The Olympians
   then rule it.
2. **Heroes are children of gods and mortals.** Their age follows the Olympians.
3. **Troy is one chain of cause and effect.** The judgement of Paris, the abduction of Helen, the
   Iliad, and the sack belong together. They are one phase, not spread over many.
4. **The returns come after the war.** The *Odyssey*, the Nostoi, and the *Aeneid* only happen
   because Troy fell.
5. **Rome comes last.** Roman legend ties itself to Troy through Aeneas. It is the end of the
   chain, so it is its own phase.

## Order inside a phase

Entries carry an `order` number. Inside a phase the sort is: `order`, then title. The order field
follows these rules:

1. **Older generations first.** Primordials, then Titans, then Gods, then mortals.
2. **Birth before deeds.** A hero's birth and family come before the quest, the fight, the death.
3. **A deed stays with the doer.** The labors of Heracles sit in the sequence of Heracles. The
   voyage of the Argonauts sits with Jason and its crew.
4. **Myths and places sit beside the age they belong to.** A myth entry is placed in the phase
   where its story happens. A place is placed in the phase where it enters the story.
5. **Groups sit with their age.** The Titans are in Creation, the Olympians in phase 2, the
   Argonauts with Jason, the Greek army at Troy in phase 4.
6. **Ties are broken by title.** The sort is stable and repeated builds give the same order.

The same rule set is written in plain words in the axis view header.

## What is not on the axis: genealogy

Family lines do not fit on one line of time. A father can outlive his son's whole story, and a
group of brothers can be born years apart. So family trees get their own view.

How the Genealogy view builds a house:

- It uses only links of relation `parent` (one link per parent and child).
- A **house** starts at a figure who has children in the notes and no recorded parent. Groups
  are not people, so group entries are left out of trees. They stay in links and in entry panels.
- The view lists the 30 largest houses by number of descendants. The largest is Gaia (Ge), with
  416 names in her tree; then Pandora (78), Enarete (75), Oenomaus (29), Agenor Thestius (27),
  Cassiopeia (24), Saturn (24), Oebalus (23), and others.
- Each name is drawn once in a tree, under the first parent reached. If a figure has two parents
  in the notes, both parents appear in that figure's own entry panel and both still count as
  descendants of their own parents.
- A tree opens level by level. A name with a small triangle opens to show its children.
  A very large tree stops at 700 names; the note under the tree says so. The largest tree (Gaia)
  has 416 names, so it shows every branch.
- Spouses, consorts, and other children of a parent are not always on the same branch. Open any
  name to see all of its links: spouse, consort, siblings, children, and the rest.
- If the notes do not name a parent, no line is drawn. The myth web does not add parents from
  outside the notes.

## The seven views of the Timeline view (`#timeline`)

The seven tabs sit under the Timeline button. Each tab has its own address: `#timeline=axis`,
`#timeline=list`, `#timeline=phases`, `#timeline=genealogy`, `#timeline=groups`, `#timeline=types`
and `#timeline=connections`. `#timeline` alone opens the last tab you used (Axis at first).

| # | View | What it shows |
| --- | --- | --- |
| 1 | **Axis** (default) | The full map: x = mythic order, six rows for the six types. Node size shows importance. Labels follow importance and zoom. Drag to pan, wheel or slider to zoom, arrow keys and `[` `]` on the keyboard. Six buttons jump to the phases. Toggle types on and off. Select a node to light its links. |
| 2 | **List** | Every entry as cards, in mythic order or in importance order. Filter by any word, by phase, or by type. Loads 60 cards at a time. Each card shows the importance rank and its study note (the Study notes button shows or hides the notes). |
| 3 | **Phases** | Six cards, one per phase, with the era, the story of the phase, counts by type, the major names by importance, and a button to open the phase on the axis. |
| 4 | **Genealogy** | Houses and descendants as trees built from parent links. Search the house list and click names to open them. |
| 5 | **Groups** | Two parts: the 52 named group entries with their members in importance order, and the 37 group tags (such as "Trojans" or "Argonauts") with three or more members. Cards with many members have a button to show all of them. |
| 6 | **Types** | One card per type: count, a short note, a bar chart across the six phases, and the key names by importance. |
| 7 | **Connections** | Every link sorted by relation. Pick a relation on the left (Parent of, Spouse of, Killed, Helped, Features, and so on), filter by name, load more rows. Select a name and the rows narrow to that name's links. |

Every entry panel has **Read the story** (for a myth) or **Open figure page** (for any other
entry), which goes to the library views `#m=<key>` and `#f=<key>`, and **Open in the cast web**,
which goes to `#e=<key>`. All of these are views of the same page.

## Reading the Axis view

- **Top strip**: the phase bands, with the phase name and era.
- **Left rail**: the six type rows: Gods, Heroes, Monsters, Places, Myths, Groups.
- **Dots and shapes**: each entry sits at its mythic order inside its phase and in its type row.
  Node radius grows with importance: Zeus, Heracles, Odysseus, Athena, and Achilles stand out.
  Zoom in and the dots take the shape of their type: diamond for a god, circle for a hero,
  triangle for a monster, square for a place, hexagon for a myth, ring for a group.
- **Greek and Roman names**: labels use the same name as the panels, for example
  "Zeus (Jupiter)", "Athena (Minerva)", and "Heracles (Hercules)". The label box measures the full
  name, so the no-overlap rule still holds. A Roman-only name such as Faunus stays plain.
- **Labels by importance**: at the whole-axis view ("Fit all six phases") only the top names
  carry a label: the top 12 overall plus the leading entry of each type (a major myth, the top
  place, the top monster). A minor name never shows at whole-axis zoom. At one-phase zoom the
  key names of that phase also appear (its top 9 by importance inside the phase) together with
  the top 12 entries in view. Zoom in further and the label budget grows with the zoom level:
  the phase-local share and the number of top entries in view both rise, so minor names appear
  as you go deeper (for example, ranks past 100 show at about 3× phase zoom).
- **No overlaps**: each label tries 12 places around its node (right, left, above, below, and
  four further spots) and is kept only if its box stays clear of the top strip, the left rail,
  and every label already placed. The selected entry, hovered entry, and its neighbours choose
  first; if a name still cannot fit it is left off. The selected entry gets a wider ring search,
  which still never overlaps another label. "Fit all six phases" fits the six phases to the
  right of the lane rail, so phase 1 is not hidden under it.
- **Lane labels**: on small screens and at whole-axis zoom the six lane rows are short, so the
  left rail switches to compact rows (a small dot and the lane name on one line).
- **Coloured lines**: they appear when you open an entry, linking it to its neighbours.
  Gold = family and counterpart, rose = conflict, sea-green = help and trickery,
  blue = myths and places, silver = groups.
- **Legend and rail**: the six phase buttons under the map jump the view to each phase.
  "Fit current phase" resets the zoom. "Fit all six phases" shows the whole span at once.
- **Keyboard**: Tab to the map. Arrow keys pan, `+` and `-` zoom, `[` and `]` change phase,
  and Enter opens the entry nearest the centre of the view.

## Study notes on the timeline

The **Study notes** button in the top bar (one button for the whole page) shows or hides the study
notes. Notes sit in two places in the Timeline view:

- Under each card in the List view: the note from `final.json` (`desc`).
- In every entry panel (drawer): the note and, for 96 entries, the extra quoted lines from the
  notes under "More detail from the notes".

When notes are hidden, cards keep their name and short tagline, and entry panels show the hint
"Study notes are hidden". The choice is saved in the browser (`localStorage`, key `myth-notes-v1`).

## Printing the timeline

**Print this view** (top right, beside the tabs) prepares a readable list of the entries in the
current view and opens the print dialog. The page never prints the canvas.

| View | What prints |
| --- | --- |
| Axis | All entries shown, in mythic order, with a note of any hidden types. |
| List | The filtered list in the chosen sort order, with importance rank. |
| Phases | All entries grouped under the six phase headings, in mythic order. |
| Genealogy | An indented outline of the house on screen, parent to child. |
| Groups | Every named group and group tag with its members. |
| Types | One summary per type with its key names and phase counts. |
| Connections | Every link of the chosen relation and filter. |

Each printed entry shows the title, type, phase, tagline, and source pages. Both print buttons
write into the same print block, so a page print (Ctrl+P) prints the list for the view that is
open. The cast web has its own **Print list** button that prints the filtered entries in mythic
order.

## Importance on the page

`final.json` stores `imp` (0–100), `rank` (1 = most important), and `mentions` for every entry.
`.freebuff/extract/build_importance.py` builds the score from links (45%), mentions in the notes
(30%), and phase role (25%). See `README.md` for the full method.

Top names: Zeus, Heracles, Odysseus, Apollo, Athena, Aeneas, Poseidon, Theseus, Hera, Rome,
Achilles, The Argonauts. Median score 12.8.

- On the timeline Axis, node radius and labels follow this score.
- On the cast web, node radius (2D and 3D) and labels follow this score too. At full zoom out a
  minor figure's label is hidden; zoom in and it appears. Since Round 9 the radius runs from 1.5
  units (smallest entry) to 14.0 (Zeus), about 9 times. Labels try a clear place around their dot
  and never cover a named dot.
- List, Phase, Group, and Type cards on the timeline use the same order for their key names.

## Same data, one page

`index.html` holds everything: the myth library (home), the myth reader, the figure pages,
the cast web (the constellation map with a detail panel, a 2D/3D switch, the By type / Story order
switch for the full web, a pin trail, study notes and a print list) and the Timeline view with its
seven tabs. It embeds `final.json`, `links.json` and the Round 5 `myths.json`; the Story order
layout is built from `myths.json`. All seven timeline views are 2D; the 3D switch is in the cast
web only. The page works offline and the views stay in step through `build_all.py`.
`mythology-timeline.html` is only a small redirect page for old links; it holds no data and no
scripts other than the redirect.

See `README.md` for the myth library, the extraction report, counts, performance numbers, and
rebuild commands.
