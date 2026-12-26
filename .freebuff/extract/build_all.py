"""Run the whole build: data -> links -> both HTML pages -> verification.

Run from the Mythology folder:  python .freebuff/extract/build_all.py
(If the data modules in .freebuff/extract/data changed, run gen_minor.py and
fix_sources.py first, as described in README.md.)
"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEPS = ["build_entries.py", "build_links.py", "build_importance.py", "build_myths.py", "build_book_notes.py",
         "build_web_page.py", "check_pages.py", "verify.py"]


def main():
    for step in STEPS:
        print(f"--- {step}")
        r = subprocess.run([sys.executable, str(HERE / step)])
        if r.returncode != 0:
            print(f"build stopped: {step} failed ({r.returncode})")
            return r.returncode
    print("build complete")
    return 0


if __name__ == "__main__":
    sys.exit(main())
