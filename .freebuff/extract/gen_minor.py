"""Generate auto_minor.py: small, accurate stub entries for minor names that other entries link to."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from check_data import load, REF_FIELDS  # noqa: E402

PLACES = set("""acropolis actium africa amyclae aricia attica boeotia capitol celainae chios cleonae colonus
colophon crommyon cures elis gades hyperborea isthmus italy lyctus mount-cymbalon mount-nysa mount-sipylus
nysa orchomenus palatine peloponnese phlegra phocis pisa rhodes roma salmacis sipylus taenarum tauris tenedos
themiscyra thessaly mount-olympus mount-caucasus lake-stymphalus river-anauros river-ladon river-pactolus""".split())
PHASE_SUFFIX = {"acropolis": "olympians", "amyclae": "olympians", "celainae": "olympians", "colophon": "olympians",
                "mount-cymbalon": "olympians", "mount-nysa": "olympians", "nysa": "olympians", "salmacis": "olympians",
                "actium": "legacy", "aricia": "legacy", "capitol": "legacy", "cures": "legacy", "italy": "legacy",
                "palatine": "legacy", "roma": "legacy", "lyctus": "creation", "phlegra": "creation",
                "rhodes": "trojan", "tauris": "trojan", "tenedos": "trojan", "africa": "returns"}
SKIP = {"", "snake", "herself", "peace", "sea"}
TITLES = {"mount-olympus": "Mount Olympus", "mount-caucasus": "Mount Caucasus", "lake-stymphalus": "Lake Stymphalus",
          "river-anauros": "River Anauros", "river-ladon": "River Ladon", "river-pactolus": "River Pactolus",
          "mount-cymbalon": "Mount Cymbalon", "mount-nysa": "Mount Nysa", "mount-sipylus": "Mount Sipylus",
          "allecto": "Allecto", "hippomenes": "Hippomenes", "peisistratus": "Peisistratus", "heracles": "Heracles",
          "hercules": "Hercules", "pheres": "Pheres", "procis": "Procris", "phoenix": "Phoenix",
          "phoenix-agenor": "Phoenix (son of Agenor)", "narcissus": "Narcissus", "adonis": "Adonis"}
ALIASES = {"allecto": "alecto", "hippomenes": "melanion", "peisistratus": "pisistratus", "heracles": "herakles",
           "hercules": "herakles", "mount-olympus": "olympus", "mount-caucasus": "caucasus",
           "lake-stymphalus": "stymphalus", "river-anauros": "anaurus", "river-pactolus": "pactolus"}

REL = {"children": ("Child of {ref}."), "parents": ("Parent of {ref}."), "siblings": ("Sibling of {ref}."),
       "spouse": ("Married to {ref}."), "consorts": ("Consort of {ref}."), "kills": ("Killed by {ref}."),
       "fights": ("Fought {ref}."), "helps": ("Helped by {ref}."), "tricks": ("Tricked by {ref}."),
       "features": ("Appears in the myth {ref}."), "members": ("Member of {ref}."), "at": ("Place of {ref}."),
       "setting": ("Setting of {ref}."), "blinds": ("Blinded by {ref}.")}


def title_of(k):
    if k in TITLES:
        return TITLES[k]
    return " ".join(w.capitalize() for w in k.split("-"))


def main():
    entries, _ = load()
    entries = [(m, e) for m, e in entries if m != "auto_minor"]
    keys = {e["key"]: e for _, e in entries}
    missing = {}
    for _, e in entries:
        for f in REF_FIELDS:
            v = e.get(f)
            vals = [v] if isinstance(v, str) else (v if isinstance(v, list) else [])
            for x in vals:
                if not isinstance(x, str) or x in keys or x in SKIP or x in ALIASES:
                    continue
                if f == "killed_by" or (len(x) < 3):
                    continue
                missing.setdefault(x, []).append((e["key"], f))
    rows = []
    for k in sorted(missing):
        refs = missing[k]
        r0, f0 = refs[0]
        ref = keys.get(r0)
        if ref is None:
            continue
        if k in PLACES:
            typ, ph = "place", PHASE_SUFFIX.get(k, "heroes")
            desc = "A place named in the notes in connection with " + ", ".join(sorted({keys[r]["title"] for r, _ in refs[:3]})) + "."
            tag = "Place of myth."
        else:
            typ = "hero"
            ph = ref.get("phase", "heroes")
            parts = []
            for r, f in refs[:4]:
                tpl = REL.get(f)
                if tpl:
                    parts.append(tpl.format(ref=keys[r]["title"]))
            desc = "Named in the notes. " + " ".join(parts)
            tag = "Minor figure."
        order = ref.get("order", 500)
        rows.append({"key": k, "title": title_of(k), "type": typ, "phase": ph, "order": order,
                     "desc": desc, "tag": tag, "src": ref.get("src", {"csk": [45]})})
    out = ROOT / "data" / "auto_minor.py"
    lines = ["from . import E", "", "# Minor names generated from the links other entries make to them", "ENTRIES = ["]
    for r in rows:
        lines.append(" E(" + json.dumps(r["key"]) + "," + json.dumps(r["title"]) + "," + json.dumps(r["type"]) + ","
                     + json.dumps(r["phase"]) + "," + str(r["order"]) + "," + json.dumps(r["desc"]) + ","
                     + json.dumps(r["tag"]) + "," + json.dumps(r["src"]) + "),")
    lines.append("]")
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("wrote auto_minor.py:", len(rows), "entries")


if __name__ == "__main__":
    main()
