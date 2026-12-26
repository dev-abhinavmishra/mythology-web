"""Myth retellings for the library.

Every myth entry in final.json (type "myth", 172 of them) has one record in a module
under this folder. Each module defines MYTHS = { "myth-key": {...}, ... }.

Record fields (all entry keys must exist in final.json; no invented plot facts):

  hook      str             One line for the card and the reader (<= 140 chars).
  lead      [key]           Main figures of the story (1 to 3). The card shows their
                            Greek and Roman names.
  sections  [{"title": str, "text": str}]
                            The retelling in 2 to 6 numbered parts, written from the
                            study notes. Each part has 1 to 4 short paragraphs (a
                            text with "\\n\\n" between paragraphs is fine).
  cast      [[key, role]]   Who appears, and their role in THIS myth (5 to 20 words).
                            Must include every key in `lead`. No myth keys in cast.
  places    [key]           Key places (0 to 5).
  terms     [[key, gloss]]  Key terms: entry keys for ideas, groups, objects or games
                            that matter in this myth (0 to 5), with a short gloss.
  variants  [{"text": str, "src": key, "page": int} | {"text": str}]
                            1 to 3 notes on how other sources tell it or what the
                            notes leave open. Give src/page when it comes from a
                            source (the checker verifies the page has a name from the
                            text). Use a plain {"text": ...} note only for a comment
                            about the sources themselves.
  note      str (optional)  A plain sentence when the sources are thin.

Inline links in section and variant text: [[key]] or [[key|shown text]].
Every name, place and term in a retelling must link to its entry or be one of the
entry keys in cast / places / terms. Do not link the myth to itself.

Do not invent plot details. The sources are:
  csk (CSK Morford Outline), morford (Morford Outline), mnotes (Morford chapter
  worksheets; page = chapter), ovid (Ovid outline), iliad, odyssey, aeneid, guide
  (Mythology Study Guide), jason, hercules, labors, ages.
Texts: .freebuff/extract/text/<slug>.txt with ===== PAGE n ===== markers.
Entries: final.json (key, title, type, phase, romanName, aka, src, desc).
"""
