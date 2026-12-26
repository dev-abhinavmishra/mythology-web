"""Print a compact page-by-page preview of an extracted PDF text.

Usage: python .freebuff/extract/peek.py <text-slug> [chars_per_page]
Used to scan long outlines quickly while building entries.
"""
import re, sys
from pathlib import Path

TEXT = Path(__file__).resolve().parent / "text"


def pages(slug):
    raw = (TEXT / f"{slug}.txt").read_text(encoding="utf-8")
    parts = re.split(r"\n===== PAGE (\d+) =====\n", raw)
    out = []
    for i in range(1, len(parts), 2):
        out.append((int(parts[i]), parts[i + 1]))
    return out


def main():
    slug = sys.argv[1]
    limit = int(sys.argv[2]) if len(sys.argv) > 2 else 320
    for n, t in pages(slug):
        lines = [re.sub(r"\s+", " ", l).strip() for l in t.splitlines()]
        lines = [l for l in lines if l and not re.fullmatch(r"[\d\W_]+", l)]
        s = " | ".join(lines)
        print(f"[p{n}] {s[:limit]}")
        if len(s) > limit:
            print(f"      ... ({len(s)} chars total)")


if __name__ == "__main__":
    main()
