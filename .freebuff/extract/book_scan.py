"""Scan the Morford & Lenardon textbook (7th ed.) chapter by chapter and compare it with final.json.

Book = "Classical Mythology – Morford and Lenardon 7th Ed.pdf" (832 PDF pages, text layer present).
Chapter boundaries come from the PDF bookmarks (PDF page numbers). Book page = PDF page - 23.

Output: book_candidates.json
  chapters: list of {n, title, part, a, b} (PDF page range)
  per chapter: entries found (keys), unmatched name-like tokens with counts and first context
Prints a per-chapter summary and the top unmatched names.
"""
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
M = HERE.parents[1]
sys.path.insert(0, str(HERE))
from outline_missing import STOP, asc, norm, vkey, lev  # noqa: E402

TEXT = HERE / "text" / "classical_mythology_morford_and_lenardon_7th_ed.txt"
OFFSET = 23  # book page = PDF page - 23

# chapter start PDF pages from the PDF bookmarks; chapter n ends before chapter n+1
STARTS = [
    (1, "Interpretation and Definition of Classical Mythology", "Part One: The Myths of Creation: The Gods", 22),
    (2, "Historical Background of Greek Mythology", "Part One: The Myths of Creation: The Gods", 58),
    (3, "Myths of Creation", "Part One: The Myths of Creation: The Gods", 70),
    (4, "Zeus' Rise to Power: The Creation of Mortals", "Part One: The Myths of Creation: The Gods", 95),
    (5, "The Twelve Olympians: Zeus, Hera, and Their Children", "Part One: The Myths of Creation: The Gods", 127),
    (6, "The Nature of the Gods", "Part One: The Myths of Creation: The Gods", 147),
    (7, "Poseidon, Sea Deities, Group Divinities, and Monsters", "Part One: The Myths of Creation: The Gods", 166),
    (8, "Athena", "Part One: The Myths of Creation: The Gods", 176),
    (9, "Aphrodite and Eros", "Part One: The Myths of Creation: The Gods", 190),
    (10, "Artemis", "Part One: The Myths of Creation: The Gods", 219),
    (11, "Apollo", "Part One: The Myths of Creation: The Gods", 245),
    (12, "Hermes", "Part One: The Myths of Creation: The Gods", 276),
    (13, "Dionysus, Pan, Echo, and Narcissus", "Part One: The Myths of Creation: The Gods", 293),
    (14, "Demeter and the Eleusinian Mysteries", "Part One: The Myths of Creation: The Gods", 328),
    (15, "Views of the Afterlife: The Realm of Hades", "Part One: The Myths of Creation: The Gods", 349),
    (16, "Orpheus and Orphism: Mystery Religions in Roman Times", "Part One: The Myths of Creation: The Gods", 375),
    (17, "The Theban Saga", "Part Two: The Greek Sagas: Greek Local Legends", 398),
    (18, "The Mycenaean Saga", "Part Two: The Greek Sagas: Greek Local Legends", 427),
    (19, "The Trojan Saga and the Iliad", "Part Two: The Greek Sagas: Greek Local Legends", 459),
    (20, "The Returns and the Odyssey", "Part Two: The Greek Sagas: Greek Local Legends", 505),
    (21, "Perseus and the Legends of Argos", "Part Two: The Greek Sagas: Greek Local Legends", 528),
    (22, "Heracles", "Part Two: The Greek Sagas: Greek Local Legends", 542),
    (23, "Theseus and the Legends of Attica", "Part Two: The Greek Sagas: Greek Local Legends", 571),
    (24, "Jason, Medea, and the Argonauts", "Part Two: The Greek Sagas: Greek Local Legends", 596),
    (25, "Myths of Local Heroes and Heroines", "Part Two: The Greek Sagas: Greek Local Legends", 625),
    (26, "Roman Mythology and Saga", "Part Three: The Nature of Roman Mythology", 646),
    (27, "Classical Mythology in Literature and Art", "Part Four: The Survival of Classical Mythology", 690),
    (28, "Classical Mythology in Music, Dance, and Film", "Part Four: The Survival of Classical Mythology", 728),
]
END = 785  # chapter 28 ends before the bibliography (PDF 786)

# words that are capitalised in the book but are not mythological names
EXTRA_STOP = set("""
zeus's hera's apollo's athena's hermes' dionysus' poseidon's aphrodite's artemis' demeter's
chapter chapters figure figures plate plates map maps page pages see cf ibid idem
ad bc bce ce am pm no nos vol vols ed eds trans translator introduction preface appendix
part one two three four five six seven eight nine ten eleven twelve thirteen fourteen
fifteen sixteen seventeen eighteen nineteen twenty thirty forty fifty hundred thousand
homer hesiod ovid virgil vergil pindar aeschylus sophocles euripides aristophanes plato
apollodorus hyginus pausanias plutarch herodotus thucydides diodorus strabo xenophon
aristotle cicero livy tacitus virgil's ovid's homer's hesiod's pindar's
iliad odyssey aeneid theogony metamorphoses bibliotheca argonautica
greek greeks roman romans latin english athens athenian athenians sparta spartan spartans
troy trojan trojans argos argive argives thebes theban thebans crete cretan cretans
mycenae mycenaean mycenaeans corinth corinthian corinthians delphi delphic olympia olympic
olympians olympian gods goddess goddesses god heroes hero heroines mortal mortals
king queen prince princess lord lady sir saint father mother son daughter brother sister
wife husband child children man men woman women people city state island mountain mount
river sea war battle myth myths story stories tale tales name names
january february march april may june july august september october november december
monday tuesday wednesday thursday friday saturday sunday
north south east west central upper lower great greater lesser little old new ancient
modern early late first second third fourth fifth sixth seventh eighth ninth tenth last next
finally later once another again also however therefore thus hence yet still even though
although because after before during until since when where while which what whose who whom
this that these those there their they them then than with from into upon about against
between among through over under above below within without across toward towards
but and or nor for so not no yes all any both each few more most other some such only own
same too very can could will would shall should may might must do does did done have has had
was were been being are is am be it its he she him her his we us our you your i my me
one two three four five six seven eight nine ten
a b c d e f g h i j k l m n o p q r s t u v w x y z
""".split())

CAP_RE = re.compile(r"\b([A-Z][a-zA-Z\u00c0-\u017f']{2,})")


def build_index(entries):
    idx = []
    for e in entries:
        names = [e["title"], e["key"].replace("-", " ")] + e.get("aka", [])
        if e.get("romanName"):
            names.append(e["romanName"])
        for n in names:
            n = re.sub(r"\([^)]*\)", " ", n)
            for part in [n] + n.split("/"):
                part = part.strip()
                if not part:
                    continue
                v = vkey(part).replace(" ", "")
                if len(v) >= 3:
                    idx.append((v, e["key"]))
    return idx


def main():
    data = json.loads((M / "final.json").read_text(encoding="utf-8"))
    entries = data["entries"]
    by = {e["key"]: e for e in entries}
    raw = TEXT.read_text(encoding="utf-8", errors="ignore")
    chunks = re.split(r"===== PAGE (\d+) =====", raw)
    pages = {int(chunks[i]): chunks[i + 1] for i in range(1, len(chunks), 2)}
    chapters = []
    for i, (n, title, part, a) in enumerate(STARTS):
        b = STARTS[i + 1][3] - 1 if i + 1 < len(STARTS) else END
        chapters.append({"n": n, "title": title, "part": part, "a": a, "b": b})
    # token -> set of vkeys of entries (exact first)
    exact = defaultdict(set)
    # lowercase frequency of every word in the whole book: a token whose lowercase form is a
    # common English word (creation, near, hope...) is not treated as a name candidate
    low_words = Counter(re.findall(r"\b[a-z]{3,}\b", raw))
    names = defaultdict(set)  # vkey -> title for display
    word_exact = defaultdict(set)  # a single word of a multi-word entry name (Mount Parnassus -> parnassus)
    for v, k in build_index(entries):
        exact[v].add(k)
        names[v].add(by[k]["title"])
    for e in entries:
        for n in [e["title"], e["key"].replace("-", " ")] + e.get("aka", []) + ([e["romanName"]] if e.get("romanName") else []):
            ws = re.sub(r"\([^)]*\)", " ", n).split()
            if len(ws) >= 2:
                for w in ws:
                    vw = vkey(w).replace(" ", "")
                    if len(vw) >= 4:
                        word_exact[vw].add(e["key"])
    all_vkeys = sorted(exact)
    short_vkeys = [v for v in all_vkeys if 4 <= len(v) <= 12]

    out = {"chapters": chapters, "perChapter": {}}
    for ch in chapters:
        tok_count = Counter()
        tok_pages = defaultdict(list)
        tok_ctx = {}
        for p in sorted(pp for pp in pages if ch["a"] <= pp <= ch["b"]):
            body = pages[p]
            for m in CAP_RE.finditer(body):
                w = m.group(1).strip("'")
                nw = norm(w).replace(" ", "")
                if len(nw) < 3 or nw in STOP or nw in EXTRA_STOP or nw in ("the", "and"):
                    continue
                tok_count[nw] += 1
                if p not in tok_pages[nw]:
                    tok_pages[nw].append(p)
                if nw not in tok_ctx:
                    i = m.start()
                    tok_ctx[nw] = re.sub(r"\s+", " ", body[max(0, i - 80):i + 120]).strip()
        found = defaultdict(lambda: {"n": 0, "pages": set()})
        unmatched = {}
        for nw, cnt in tok_count.items():
            hits = set()
            if nw in exact:
                hits = set(exact[nw])
            elif nw in word_exact:
                hits = set(word_exact[nw])
            else:
                v = vkey(nw).replace(" ", "")
                if v in exact:
                    hits = set(exact[v])
                elif len(v) >= 6:
                    best = []
                    for iv in short_vkeys:
                        if abs(len(iv) - len(v)) > 1:
                            continue
                        d = lev(v, iv)
                        if d <= 1 or (d == 2 and len(v) >= 8):
                            best.append((d, iv))
                    if best:
                        best.sort()
                        hits = set(exact[best[0][1]])
            if hits:
                for k in hits:
                    rec = found[k]
                    rec["n"] += cnt
                    for p in tok_pages[nw]:
                        rec["pages"].add(p)
            else:
                if low_words.get(nw, 0) > max(3, cnt // 2) or low_words.get(nw.lower(), 0) > max(3, cnt // 2):
                    continue  # common English word, not a name
                unmatched[nw] = {"n": cnt, "pages": tok_pages[nw][:12], "ctx": tok_ctx[nw][:220]}
        out["perChapter"][str(ch["n"])] = {
            "entries": {k: {"n": v["n"], "pages": sorted(v["pages"])} for k, v in found.items()},
            "unmatched": dict(sorted(unmatched.items(), key=lambda kv: (-kv[1]["n"], kv[0]))),
        }
    (HERE / "book_candidates.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    # summary
    all_entries = set()
    for ch in chapters:
        pc = out["perChapter"][str(ch["n"])]
        ks = set(pc["entries"])
        all_entries |= ks
        print(f"ch {ch['n']:2d} PDF {ch['a']}-{ch['b']} ({ch['b']-ch['a']+1:2d} pp) {ch['title'][:44]:44s} "
              f"entries {len(ks):4d}  unmatched names {len(pc['unmatched']):4d}")
    print("entries found anywhere in the book:", len(all_entries), "of", len(entries))
    never = sorted(by[k]["title"] for k in by if k not in all_entries)
    print("not found in the book text:", len(never), never[:40])


if __name__ == "__main__":
    main()
