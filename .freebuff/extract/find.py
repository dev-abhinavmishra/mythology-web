"""Find which pages of which extracted PDF mention a term.

Usage: python .freebuff/extract/find.py "Daphne" "Apollo" ...
Prints: term -> {source: [pages]}
"""
import re, sys
from pathlib import Path

TEXT = Path(__file__).resolve().parent / "text"
_CACHE = {}


def load():
    if _CACHE:
        return _CACHE
    for f in sorted(TEXT.glob("*.txt")):
        if f.stem.endswith("_njcl_results"):
            continue
        raw = f.read_text(encoding="utf-8")
        parts = re.split(r"\n===== PAGE (\d+) =====\n", raw)
        _CACHE[f.stem] = [(int(parts[i]), parts[i + 1].lower()) for i in range(1, len(parts), 2)]
    return _CACHE


def find(term, sources=None):
    pages = {}
    t = term.lower()
    for slug, pgs in load().items():
        if sources and slug not in sources:
            continue
        hits = [n for n, txt in pgs if t in txt]
        if hits:
            pages[slug] = hits
    return pages


if __name__ == "__main__":
    for term in sys.argv[1:]:
        res = find(term)
        print(f"{term}: " + "  ".join(f"{k}={v}" for k, v in res.items()))
