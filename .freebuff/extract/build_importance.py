"""Score every entry by importance and store `imp` (0-100) and `rank` on each entry in final.json.

Score = 0.45 * links + 0.30 * notes + 0.25 * role, each part scaled to 0..1:

- links: half from the number of links (degree), half from PageRank over the link graph.
- notes: how often the name (title or alias) appears in the 11 study PDF texts (log-scaled),
  plus a small share for how many different study sources cite the entry.
- role: the part the entry plays in its phase of the myth. The main anchors of each phase
  (Zeus, Heracles, Odysseus, Achilles, Athena, and the core gods and heroes around them)
  get a role score; every other entry gets a small share from its rank by links inside its phase.

Writes importance.json (full report) and adds imp/rank/mentions to final.json.
"""
import json
import math
import re
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
M = ROOT.parents[1]
FINAL = M / "final.json"
LINKS = M / "links.json"
TEXT = ROOT / "text"
REPORT = ROOT / "importance.json"

# Phase anchors: the figures a student is expected to meet first in each phase.
ANCHORS = {
    # Creation & the Titans
    "chaos": 0.70, "gaia": 0.95, "uranus": 0.90, "cronus": 0.95, "rhea": 0.80, "zeus": 1.00,
    "prometheus": 0.90, "epimetheus": 0.55, "atlas": 0.65, "pandora": 0.85, "oceanus": 0.55,
    "tethys": 0.45, "hyperion": 0.50, "theia": 0.35, "coeus": 0.30, "phoebe": 0.30, "themis": 0.45,
    "mnemosyne": 0.40, "iapetus": 0.55, "tartarus": 0.35, "eros": 0.40, "nyx": 0.35, "erebus": 0.30,
    "helios": 0.55, "selene": 0.40, "eos": 0.40,
    # The Olympians
    "hera": 0.95, "poseidon": 0.95, "hades": 0.95, "athena": 1.00, "apollo": 0.95, "artemis": 0.85,
    "ares": 0.80, "aphrodite": 0.90, "hermes": 0.85, "hephaestus": 0.80, "demeter": 0.85,
    "hestia": 0.60, "dionysus": 0.80, "persephone": 0.80, "hebe": 0.35, "eileithyia": 0.25,
    "thetis": 0.55, "nereus": 0.30, "amphitrite": 0.35, "iris": 0.30, "charon": 0.40,
    "cerberus": 0.60, "minotaur": 0.60, "medusa": 0.70, "pegasus": 0.55, "typhoeus": 0.55,
    "cyclopes": 0.45, "titans": 0.60, "olympians": 0.65, "muses": 0.45, "fates": 0.55,
    "furies": 0.45, "nymphs": 0.40,
    # Age of Heroes
    "herakles": 1.00, "perseus": 0.95, "theseus": 0.95, "jason": 0.95, "oedipus": 0.95,
    "medea": 0.80, "minos": 0.85, "aegeus": 0.55, "aeetes": 0.55,
    "orpheus": 0.75, "atalanta": 0.70, "bellerophon": 0.75, "daedalus": 0.80, "icarus": 0.70,
    "ariadne": 0.70, "antigone": 0.75, "creon-thebes": 0.50, "creon-corinth": 0.30, "laius": 0.55, "jocasta": 0.55,
    "eteocles": 0.45, "polynices": 0.50, "meleager": 0.60, "peleus": 0.55,
    "telamon": 0.45, "argus-panoptes": 0.35, "melampus": 0.30, "sisyphus": 0.55, "tantalus": 0.55,
    "pelops": 0.65, "cadmus": 0.85, "harmonia": 0.40, "europa": 0.70, "io": 0.55, "danae": 0.45,
    "alcmene": 0.50, "amphitryon": 0.35, "eurystheus": 0.55, "deianira": 0.50, "iole": 0.35,
    "argonauts": 0.70, "sphinx": 0.55, "hydra": 0.55, "nemean-lion": 0.50,
    "amazons": 0.50, "centaurs": 0.45, "satyrs": 0.20, "silens": 0.20,
    # Trojan War
    "achilles": 1.00, "hector": 0.95, "agamemnon": 0.90, "menelaus": 0.80, "paris": 0.95,
    "helen": 0.95, "priam": 0.85, "hecuba": 0.70, "patroclus": 0.75, "ajax-greater": 0.60, "ajax-lesser": 0.35,
    "diomedes": 0.65, "odysseus": 1.00, "nestor": 0.55, "calchas": 0.45, "cassandra": 0.70,
    "andromache": 0.60, "astyanax": 0.45, "sarpedon": 0.50, "glaucus-lycian": 0.35, "aeneas": 1.00,
    "deiphobus": 0.40, "pandarus": 0.35, "troilus": 0.40, "trojan-war": 0.75,
    "iliad-book-1": 0.45, "iliad-book-9": 0.45, "iliad-book-16": 0.45, "iliad-book-18": 0.45,
    "iliad-book-22": 0.45, "iliad-book-24": 0.45, "wooden-horse": 0.65, "sinon": 0.35,
    "laocoon": 0.40, "penthesilea": 0.45, "memnon": 0.45, "philoctetes": 0.45,
    # The Returns
    "penelope": 0.85, "telemachus": 0.70, "circe": 0.75, "calypso": 0.60, "nausicaa": 0.55,
    "alcinous": 0.45, "arete": 0.25, "polyphemus": 0.65, "sirens": 0.50, "scylla": 0.55,
    "charybdis": 0.50, "lotus-eaters": 0.35, "aeolus-winds": 0.45,
    "tiresias": 0.55, "elpenor": 0.30, "argos-dog": 0.30, "eumaeus": 0.35, "laertes": 0.35,
    "suitors": 0.40, "antinous": 0.35, "dido": 0.90, "turnus": 0.70,
    "lavinia": 0.45, "latinus": 0.40, "evander": 0.40, "acestes": 0.2, "sibyl-cumae": 0.55,
    "anchises": 0.60, "ascanius": 0.50, "creusa-troy": 0.35, "venus": 0.70, "juno": 0.65,
    "jupiter": 0.70, "neptune": 0.50, "vulcan": 0.35, "pluto": 0.35, "proserpina": 0.35,
    "aeneid-book-1": 0.35, "aeneid-book-2": 0.40, "aeneid-book-4": 0.40, "aeneid-book-6": 0.45,
    "aeneid-book-12": 0.35,
    # Rome & After
    "romulus": 0.95, "remus": 0.75, "numa-pompilius": 0.55, "tullus-hostilius": 0.35, "ancus-martius": 0.30,
    "horatius": 0.60, "horatius-champion": 0.35, "horatius-myth": 0.40, "camilla": 0.45, "rhea-silvia": 0.50,
    "romulus-and-remus": 0.60, "founding-of-rome": 0.65, "rome": 0.70, "mars": 0.65, "numitor": 0.40,
    "amulius": 0.35, "tarpeia": 0.35, "sabines": 0.35, "hersilia": 0.30, "titus-tatius": 0.35, "cybele": 0.35,
}


def norm(s):
    s = unicodedata.normalize("NFD", s or "")
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn")
    return s.lower()


def study_texts():
    out = {}
    for f in sorted(TEXT.glob("*.txt")):
        if "results" in f.stem or "njcl" in f.stem:
            continue
        out[f.stem] = norm(f.read_text(encoding="utf-8", errors="ignore"))
    return out


def name_forms(e):
    forms = set()
    title = re.sub(r"\([^)]*\)", " ", e["title"]).strip()
    if len(title) >= 3:
        forms.add(norm(title))
    for a in e.get("aka", []):
        a = norm(re.sub(r"\([^)]*\)", " ", a).strip())
        if len(a) >= 3:
            forms.add(a)
    return sorted(forms)


def page_rank(entries, edges, iters=30, damp=0.85):
    ids = [e["key"] for e in entries]
    nb = defaultdict(list)
    for a, b, _rel in edges:
        nb[a].append(b)
        nb[b].append(a)
    n = len(ids)
    pr = {k: 1.0 / n for k in ids}
    for _ in range(iters):
        new = {}
        base = (1 - damp) / n
        for k in ids:
            s = sum(pr.get(m, 0) / max(1, len(nb.get(m, ()))) for m in nb.get(k, ()))
            new[k] = base + damp * s
        pr = new
    return pr


def main():
    data = json.loads(FINAL.read_text(encoding="utf-8"))
    links = json.loads(LINKS.read_text(encoding="utf-8"))
    entries = data["entries"]
    edges = links["links"]
    known = {e["key"] for e in entries}
    dead = sorted(k for k in ANCHORS if k not in known)
    if dead:
        raise SystemExit("build_importance.py: ANCHORS keys not found in final.json: " + ", ".join(dead))
    texts = study_texts()
    joined = "\n".join(texts.values())
    deg = Counter()
    for a, b, _rel in edges:
        deg[a] += 1
        deg[b] += 1
    pr = page_rank(entries, edges)
    max_deg = max(deg.values()) or 1
    max_pr = max(pr.values()) or 1.0

    mentions = {}
    for e in entries:
        m = 0
        for form in name_forms(e):
            m += len(re.findall(r"(?<![a-z])" + re.escape(form) + r"(?![a-z])", joined))
        mentions[e["key"]] = m
    max_log = math.log1p(max(mentions.values()) or 1)
    n_sources = len(data["meta"]["sources"])

    # phase-relative degree percentile (small structural part of "role")
    by_phase = defaultdict(list)
    for e in entries:
        by_phase[e["phase"]].append(e["key"])
    phase_pct = {}
    for ph, keys in by_phase.items():
        ordered = sorted(keys, key=lambda k: -deg[k])
        for i, k in enumerate(ordered):
            phase_pct[k] = 1 - i / max(1, len(ordered) - 1)

    rows = []
    for e in entries:
        k = e["key"]
        link_score = 0.55 * (deg[k] / max_deg) + 0.45 * (pr[k] / max_pr)
        link_score = min(1.0, link_score * 1.35)
        notes_score = 0.78 * (math.log1p(mentions[k]) / max_log) + 0.22 * (len(e["src"]) / n_sources)
        anchor = ANCHORS.get(k)
        role = anchor if anchor is not None else 0.12 * phase_pct[k]
        score = 0.45 * link_score + 0.30 * notes_score + 0.25 * role
        rows.append({"key": k, "title": e["title"], "type": e["type"], "phase": e["phase"], "score": score,
                     "links": link_score, "notes": notes_score, "role": role, "degree": deg[k],
                     "pagerank": round(pr[k] * len(entries), 3), "mentions": mentions[k], "sources": len(e["src"])})

    rows.sort(key=lambda r: (-r["score"], r["title"]))
    top = rows[0]["score"] or 1.0
    for i, r in enumerate(rows):
        r["rank"] = i + 1
        r["imp"] = round(min(1.0, r["score"] / top) * 100, 1)
    by_key = {r["key"]: r for r in rows}
    for e in entries:
        r = by_key[e["key"]]
        e["imp"] = r["imp"]
        e["rank"] = r["rank"]
        e["mentions"] = r["mentions"]
    FINAL.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    REPORT.write_text(json.dumps({"weights": {"links": 0.45, "notes": 0.30, "role": 0.25}, "entries": rows}, ensure_ascii=False, indent=1), encoding="utf-8")

    print("importance: scored", len(rows), "entries; top 20:")
    for r in rows[:20]:
        print(f"  {r['rank']:>3}. {r['title']:<28} imp {r['imp']:>5}  (links {r['degree']}, mentions {r['mentions']}, role {r['role']:.2f})")
    for probe in ("zeus", "herakles", "odysseus", "achilles", "athena"):
        r = by_key.get(probe)
        if r:
            print(f"  probe {r['title']}: rank {r['rank']}, imp {r['imp']}")
    low = rows[len(rows) // 2]
    print("median entry:", low["title"], "rank", low["rank"], "imp", low["imp"])


if __name__ == "__main__":
    main()
