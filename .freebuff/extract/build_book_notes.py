"""Round 10: book detail from Morford & Lenardon, Classical Mythology (7th ed.).

Reads the extracted book text (.freebuff/extract/text/classical_mythology_morford_and_lenardon_7th_ed.txt,
832 PDF pages, chapter ranges in data/round6_book.py) and gives every entry in final.json and every
myth in myths.json short passages from the book, each with its chapter and PDF pages.

Writes back into final.json and myths.json:
  entry: "bd": [[chapter, first_page, last_page, text], ...]   (book detail paragraphs)
         "src": {"book": [pages...]} gains the cited pages
  myth:  "bd": [[chapter, first_page, last_page, text], ...]
         "citations" gains {"key": "book", "short": ..., "pages": [...]}

Run from the Mythology folder: python .freebuff/extract/build_book_notes.py
Options: --sample KEY (print the chosen passages for one entry or myth), --stats (no file writes).
"""
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
M = HERE.parents[1]
sys.path.insert(0, str(HERE))
from data.round6_book import CH  # noqa: E402

FINAL = M / "final.json"
MYTHS = M / "myths.json"
TXT = HERE / "text" / "classical_mythology_morford_and_lenardon_7th_ed.txt"

CHAP_OF = {}
for _ch, (_a, _b) in CH.items():
    for _p in range(_a, _b + 1):
        CHAP_OF[_p] = _ch

CH_TITLE = {
    1: "Interpretation and Definition of Classical Mythology", 2: "Historical Background of Greek Mythology",
    3: "Myths of Creation", 4: "Zeus Rise to Power Creation of Mortals", 5: "The Twelve Olympians Zeus Hera and their Children",
    6: "The Nature of the Gods", 7: "Poseidon Sea Deities Group Divinities and Monsters", 8: "Athena",
    9: "Aphrodite and Eros", 10: "Artemis", 11: "Apollo", 12: "Hermes",
    13: "Dionysus Pan Echo and Narcissus", 14: "Demeter and the Eleusinian Mysteries",
    15: "Views of the Afterlife The Realm of Hades", 16: "Orpheus and Orphism Mystery Religions",
    17: "The Theban Saga", 18: "The Mycenaean Saga", 19: "The Trojan Saga and the Iliad",
    20: "The Returns and the Odyssey", 21: "Perseus and the Legends of Argos", 22: "Heracles",
    23: "Theseus and the Legends of Attica", 24: "Jason Medea and the Argonauts",
    25: "Myths of Local Heroes and Heroines", 26: "Roman Mythology and Saga",
    27: "Classical Mythology in Literature and Art", 28: "Classical Mythology in Music Dance and Film",
}
CAPTION = re.compile(r"\b(?:ca\.|B\.C\.|A\.D\.|black-figure|red-figure|vase|amphora|cup|kylix|krater|frieze|metope|pediment|relief|mosaic|fresco|painting|portrait|sculpture|sculptor|statue|ceiling|palace of|museum|ballet|opera|symphony|film)\b", re.I)
VERSE = re.compile(r"\(\d+\.\s*\d+|\b\d+\.\s*\d+-\d+|\):\s*$")
OCR_JUNK = re.compile(r"\s[P0]\s[A-Z]|\b\w+\d\w*\b")

SENT_SPLIT = re.compile(r"(?<=[.!?\u201d\"')])\s+(?=[A-Z\u201c\"'(\[])")


def clean_page(raw):
    """Page text -> one flowing string: drop running heads, join lines, fix end-of-line hyphen breaks."""
    lines = [ln.rstrip() for ln in raw.splitlines()]
    while lines:
        s = lines[0].strip()
        if not s or re.fullmatch(r"[\dIVXivx]+", s) or not re.search(r"[a-z]", s) or re.fullmatch(r"(?:[A-Z]\s*){1,3}\d*", s):
            lines.pop(0)
            continue
        if s.upper() == s and re.fullmatch(r"(?:[A-Za-z]\s+){1,}[A-Za-z]", s):
            lines.pop(0)
            continue
        break
    while lines and not lines[-1].strip():
        lines.pop()
    out, buf = [], ""
    for ln in lines:
        s = ln.strip()
        if not s:
            continue
        if s.upper() == s and len(s) > 2 and re.search(r"[A-Z]{3}", s):
            if buf:
                out.append(buf)
                buf = ""
            continue
        if not buf:
            buf = s
        elif buf.endswith("-") or buf.endswith("\u2013"):
            buf = buf[:-1] + s
        else:
            buf = buf + " " + s
    if buf:
        out.append(buf)
    return " ".join(out)


def sentences_of(text):
    t = re.sub(r"\s+", " ", text).strip()
    for a in ("cf", "e.g", "i.e", "ca", "vs", "Mr", "Mrs", "Dr", "St", "no", "bk", "ch", "chs", "pp", "p", "fig", "figs", "viz", "vol", "ed", "eds", "trans", "B.C", "A.D"):
        t = re.sub(r"\b" + re.escape(a) + r"\.", lambda m: m.group(0).replace(".", "\u2024"), t)
    t = re.sub(r"\b([A-Z])\.", "\\1\u2024", t)
    out = []
    for s in SENT_SPLIT.split(t):
        s = s.replace("\u2024", ".").strip()
        s = re.sub(r"\s+([,;:.!?])", r"\1", s)
        if len(s) < 50 or len(s) > 420:
            continue
        if not re.match(r"^[\"'\u201c(\[]?[A-Z]", s):
            continue
        if s.count("(") != s.count(")") or s.count("\u201c") != s.count("\u201d"):
            continue
        if re.search(r"[~_|^`]|\*\*|=====|\b_+\b", s):
            continue
        letters = sum(1 for c in s if c.isalpha())
        if letters < 40:
            continue
        ups = sum(1 for c in s if c.isupper())
        if ups > letters * 0.40:
            continue
        if re.search(r"\b(?:C H A P T E R|CHAPTER \d|see (?:Chapter|pp?\.)|Fig(?:ure)?\.? \d)\b", s):
            continue
        if CAPTION.search(s) or VERSE.search(s) or OCR_JUNK.search(s):
            continue
        if re.search(r"\b[a-z]+[A-Z][a-z]+\b|[a-z]\.[a-z]{1,2}\b|\b[a-z]{2,}\d[a-z0-9]*\b", s):
            continue
        words = s.split()
        odd = sum(1 for w in words if not re.search(r"[A-Za-z]{2,}", w))
        if odd > len(words) * 0.22:
            continue
        out.append(s)
    return out


def norm(s):
    s = s.lower().replace("\u2019", "'").replace("\u2013", "-").replace("\u2014", "-")
    s = re.sub(r"'s\b", "", s)
    s = re.sub(r"[^a-z0-9]+", " ", s)
    return " " + " ".join(s.split()) + " "


GENERIC = {"the", "of", "and", "a", "an", "in", "at", "on", "to", "for", "from", "with", "book", "myth", "myths", "house"}


def name_forms(e):
    """Name forms to look for in the book text (title without brackets, aliases, Roman name)."""
    forms = set()
    title = e["title"]
    t0 = re.sub(r"\s*\([^)]*\)", "", title).strip()
    cands = [t0, title]
    if " - " in t0:
        cands.append(t0.split(" - ")[0].strip())
    if "/" in t0:
        cands.extend(x.strip() for x in t0.split("/"))
    if " and " in t0:
        cands.extend(x.strip() for x in t0.split(" and "))
    cands.extend(e.get("aka") or [])
    if e.get("romanName"):
        cands.append(e["romanName"])
    for c in cands:
        c = re.sub(r"\s*\([^)]*\)", "", str(c)).strip()
        if c.lower().startswith("the "):
            c2 = c[4:].strip()
            n2 = norm(c2).strip()
            if len(n2) >= 3:
                forms.add(n2)
        n = norm(c).strip()
        if len(n) >= 2 and n not in GENERIC:
            forms.add(n)
        ws = n.split()
        if len(ws) >= 2:
            # a two-word title such as "Amphion Orchomenus" is usually printed by its first name
            if len(ws[0]) >= 4 and ws[0] not in GENERIC:
                forms.add(ws[0])
    return sorted(forms)


def build_index(entities):
    tok = defaultdict(set)
    for eid, forms in entities:
        for f in forms:
            if f in GENERIC:
                continue
            for w in f.split():
                if len(w) >= 2:
                    tok[w].add(eid)
    return tok


def find_sentences(sents, tok, forms_of, accept, start_forms):
    """Scan all sentences once. accept(eid, normed_text) -> strength (0 = no match)."""
    hits = defaultdict(list)
    for page, ch, si, text, nt in sents:
        words = set(w for w in nt.split() if len(w) >= 2)
        cand = set()
        for w in words:
            s = tok.get(w)
            if s:
                cand |= s
        for eid in cand:
            st = accept(eid, nt)
            if st:
                starts = any(nt.startswith(" " + f + " ") for f in start_forms[eid])
                hits[eid].append((page, ch, si, text, st, starts))
    return hits


def entity_strength(forms_of, eid, nt):
    cnt = 0
    starts = False
    for f in forms_of[eid]:
        k = nt.count(" " + f + " ")
        if k:
            cnt += k
            if nt.startswith(" " + f + " "):
                starts = True
    if not cnt:
        return 0.0
    return cnt + (0.5 if starts else 0.0)


ROLE_RE = re.compile(r"\b(is|was|are|were|became|becomes|called|known|means|worshipped|honored|honoured|rules?|god|goddess|hero|heroine|king|queen|prince|princess|daughter|son|wife|husband|mother|father|children|parents|brother|sister)\b")


def pick_paragraphs(cands, budget, max_paras, used, page_hits, top_ch, home_ch, starts_of):
    """Choose up to max_paras passages on different pages (different chapters preferred)."""
    if not cands:
        return []
    scored = []
    for (page, ch, si, text, st, _starts) in cands:
        sc = 2.4 * st
        ph = page_hits.get(page, 1)
        sc += min(3.0, (ph - 1) * 0.6)           # pages that talk about the name a lot
        if ch in home_ch:
            sc += 4.0
        elif ch == top_ch:
            sc += 1.2
        if ch in (27, 28):
            sc -= 2.8            # later art, music and film chapters are not about the figure
        elif ch in (1, 2):
            sc -= 1.2
        if starts_of.get(text):
            sc += 1.4
        else:
            sc -= 0.4
        if ROLE_RE.search(text):
            sc += 0.7
        w = len(text.split())
        if 14 <= w <= 40:
            sc += 0.4
        if text in used:
            sc -= 2.8
        if '"' in text or "\u201c" in text:
            sc -= 2.2
        if "; " in text and text.count(";") >= 3:
            sc -= 0.8
        caps = sum(1 for k, w in enumerate(text.split()) if k > 0 and w[:1].isupper())
        if caps >= 5:
            sc -= 0.35 * (caps - 4)
        scored.append((sc, page, ch, text))
    scored.sort(key=lambda x: (-x[0], x[1]))
    chosen = []
    pages_used = set()
    chapters_used = set()
    total = 0
    pool = scored[:]
    while pool and len(chosen) < max_paras:
        best = None
        best_sc = None
        best_i = None
        for i, item in enumerate(pool):
            sc, page, ch, text = item
            if page in pages_used:
                continue
            adj = sc - (1.4 if ch in chapters_used else 0.0)
            if text in used:
                adj -= 2.0
            if best is None or adj > best_sc:
                best, best_sc, best_i = item, adj, i
        if best is None:
            break
        pool.pop(best_i)
        sc, page, ch, text = best
        if chosen and (best_sc < 0.8 or total + len(text) > budget + 140):
            break
        if not chosen and sc < 0.8:
            break
        chosen.append((ch, page, text))
        pages_used.add(page)
        chapters_used.add(ch)
        total += len(text)
        if total >= budget:
            break
    return chosen


def main():
    args = sys.argv[1:]
    sample = args[args.index("--sample") + 1] if "--sample" in args else None
    stats_only = "--stats" in args

    raw = TXT.read_text(encoding="utf-8", errors="ignore")
    parts = re.split(r"===== PAGE (\d+) =====", raw)
    pages = {int(parts[i]): parts[i + 1] for i in range(1, len(parts), 2)}
    sents = []
    for p in sorted(pages):
        if p not in CHAP_OF:
            continue
        flow = clean_page(pages[p])
        for si, s in enumerate(sentences_of(flow)):
            sents.append((p, CHAP_OF[p], si, s, norm(s)))
    print(f"book: {len(pages)} pages, {len(sents)} sentences")

    final = json.loads(FINAL.read_text(encoding="utf-8"))
    entries = final["entries"]
    myths_doc = json.loads(MYTHS.read_text(encoding="utf-8"))
    myths = myths_doc["myths"]
    src_short = {s["key"]: s["short"] for s in final["meta"]["sources"]}

    # ---- entries ----
    ent_forms = {}
    ent_entities = []
    for i, e in enumerate(entries):
        f = name_forms(e)
        ent_forms[("e", i)] = f
        ent_entities.append((("e", i), f))
    tok = build_index(ent_entities)
    hits = find_sentences(sents, tok, ent_forms, lambda eid, nt: entity_strength(ent_forms, eid, nt), ent_forms)

    by_rank = sorted(range(len(entries)), key=lambda i: entries[i].get("rank") or 9999)

    def budget_for(e):
        r = e.get("rank") or 9999
        if r <= 25:
            return (3, 1150)
        if r <= 100:
            return (3, 800)
        if r <= 350:
            return (2, 560)
        return (2, 340)

    # chapters named after the entry (for example ch. 8 Athena, ch. 22 Heracles)
    home_ch = {}
    for i, e in enumerate(entries):
        hc = set()
        for ch, title in CH_TITLE.items():
            tn = norm(title)
            if any((" " + f + " ") in tn for f in ent_forms[("e", i)] if len(f) >= 4):
                hc.add(ch)
        home_ch[i] = hc

    used = set()
    for i in by_rank:
        e = entries[i]
        cands = hits.get(("e", i), [])
        if not cands:
            e.pop("bd", None)
            continue
        # the chapter the book talks about this name most often
        ch_cnt = defaultdict(int)
        page_hits = defaultdict(int)
        starts_of = {}
        for page, ch, si, text, st, starts in cands:
            ch_cnt[ch] += 1
            page_hits[page] += 1
            starts_of[text] = starts
        top_ch = max(ch_cnt, key=lambda c: (ch_cnt[c], -c))
        maxp, budget = budget_for(e)
        chosen = pick_paragraphs(cands, budget, maxp, used, page_hits, top_ch, home_ch[i], starts_of)
        if not chosen:
            e.pop("bd", None)
            continue
        paras = [[ch, page, page, text] for ch, page, text in chosen]
        for _, _, _, text in paras:
            used.add(text)
        e["bd"] = paras
        pset = set()
        for ch, p1, p2, text in paras:
            pset.update(range(p1, p2 + 1))
        src = e.setdefault("src", {})
        src["book"] = sorted(set(src.get("book") or []) | pset)
        if sample == e["key"]:
            print("==", e["key"], e["title"], "rank", e.get("rank"))
            for ch, p1, p2, text in paras:
                print(f"  [ch. {ch}, pp. {p1}-{p2}] {text}")

    # ---- myths ----
    ent_index = {e["key"]: i for i, e in enumerate(entries)}
    myth_forms = {}
    myth_entities = []
    for mk, m in myths.items():
        anchors = [c[0] for c in (m.get("cast") or []) if c and c[0] in ent_index]
        lead = set(m.get("lead") or [])
        forms = set()
        lead_forms = set()
        for k in anchors:
            for f in ent_forms[("e", ent_index[k])]:
                forms.add(f)
                if k in lead:
                    lead_forms.add(f)
        for w in re.findall(r"[a-z]{5,}", norm(mk)):
            if w not in ("book", "myth", "myths", "return", "returns", "story", "death", "battle", "birth", "with", "after", "great"):
                forms.add(w)
        myth_forms[mk] = (sorted(forms), sorted(lead_forms))
        myth_entities.append((mk, sorted(forms)))
    mtok = build_index(myth_entities)

    def myth_strength(mk, nt):
        forms, lead_forms = myth_forms[mk]
        n = 0
        nl = 0
        for f in forms:
            if nt.count(" " + f + " "):
                n += 1
        for f in lead_forms:
            if nt.count(" " + f + " "):
                nl += 1
        if n >= 2 and nl >= 1:
            return n + nl + 1.0
        if nl >= 2:
            return nl + 1.5
        if n >= 4:
            return n * 0.5
        return 0.0

    mhits = find_sentences(sents, mtok, {mk: myth_forms[mk][0] for mk in myth_forms}, myth_strength, {mk: myth_forms[mk][0] for mk in myth_forms})

    used_m = set(used)
    myth_order = sorted(myths.keys(), key=lambda k: (entries[ent_index[k]].get("rank") or 9999) if k in ent_index else 9999)
    for mk in myth_order:
        m = myths[mk]
        cands = mhits.get(mk, [])
        if not cands:
            m.pop("bd", None)
            continue
        ch_cnt = defaultdict(int)
        page_hits = defaultdict(int)
        starts_of = {}
        for page, ch, si, text, st, starts in cands:
            ch_cnt[ch] += 1
            page_hits[page] += 1
            starts_of[text] = starts
        top_ch = max(ch_cnt, key=lambda c: (ch_cnt[c], -c))
        chosen = pick_paragraphs(cands, 760, 2, used_m, page_hits, top_ch, set(), starts_of)
        if not chosen:
            m.pop("bd", None)
            continue
        paras = [[ch, page, page, text] for ch, page, text in chosen]
        for _, _, _, text in paras:
            used_m.add(text)
        m["bd"] = paras
        pset = set()
        for ch, p1, p2, text in paras:
            pset.update(range(p1, p2 + 1))
        cits = m.setdefault("citations", [])
        bk = next((c for c in cits if c.get("key") == "book"), None)
        if bk is None:
            cits.append({"key": "book", "short": src_short.get("book", "Morford & Lenardon"), "pages": sorted(pset)})
        else:
            bk["pages"] = sorted(set(bk.get("pages") or []) | pset)
        if sample == mk:
            print("== myth", mk, (m.get("hook") or "")[:70])
            for ch, p1, p2, text in paras:
                print(f"  [ch. {ch}, pp. {p1}-{p2}] {text}")

    total_entry_paras = sum(len(e.get("bd") or []) for e in entries)
    total_entry_chars = sum(len(x[3]) for e in entries for x in (e.get("bd") or []))
    total_myth_paras = sum(len(m.get("bd") or []) for m in myths.values())
    total_myth_chars = sum(len(x[3]) for m in myths.values() for x in (m.get("bd") or []))
    print(f"entries with book detail: {sum(1 for e in entries if e.get('bd'))} of {len(entries)} | paragraphs: {total_entry_paras} | chars: {total_entry_chars} | book pages cited: {len({p for e in entries for p in (e.get('src', {}).get('book') or [])})}")
    print(f"myths with book detail: {sum(1 for m in myths.values() if m.get('bd'))} of {len(myths)} | paragraphs: {total_myth_paras} | chars: {total_myth_chars}")
    if stats_only:
        return 0
    FINAL.write_text(json.dumps(final, ensure_ascii=False, indent=1), encoding="utf-8")
    MYTHS.write_text(json.dumps(myths_doc, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print("wrote final.json and myths.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
