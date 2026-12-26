"""Sanity checks for the generated HTML pages: JS syntax, external URLs, links to local files."""
import pathlib
import re
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
TOOLS = pathlib.Path(__file__).resolve().parent / "tools"


def check(name):
    p = ROOT / name
    if not p.exists():
        print(f"{name}: MISSING")
        return False
    html = p.read_text(encoding="utf-8")
    ok = True
    # external URLs
    urls = re.findall(r"https?://[^\s\"'<>)]+", html)
    if urls:
        ok = False
        print(f"{name}: external URLs found: {urls[:5]}")
    # remote-loading tags / css
    for pat in [r"<link[^>]+href=[\"']https?:", r"<script[^>]+src=", r"@import", r"fetch\(", r"XMLHttpRequest", r"url\([\"']?//"]:
        if re.search(pat, html, re.I):
            ok = False
            print(f"{name}: suspicious pattern {pat}")
    scripts = re.findall(r"<script>(.*?)</script>", html, re.S)
    with tempfile.TemporaryDirectory() as td:
        for i, s in enumerate(scripts):
            f = pathlib.Path(td) / f"{name}.{i}.js"
            f.write_text(s, encoding="utf-8")
            if not s.strip().startswith("window."):
                r = subprocess.run(["node", "--check", str(f)], capture_output=True, text=True)
                if r.returncode != 0:
                    ok = False
                    print(f"{name}: script {i} syntax error:\n{r.stderr[:1200]}")
                    continue
            # ES5 syntax check: the whole inline script must parse as ES5 (acorn, ecmaVersion 5)
            r5 = subprocess.run(["node", str(TOOLS / "es5check.js"), str(f)], capture_output=True, text=True)
            if r5.returncode != 0:
                ok = False
                print(f"{name}: script {i} is not valid ES5: {(r5.stdout + r5.stderr).strip()[:900]}")
            else:
                print(f"{name}: script {i} OK (ES5, {len(s)//1024} KB)")
    size = p.stat().st_size / 1024
    print(f"{name}: {size:.0f} KB, {'OK' if ok else 'FAILED'}")
    return ok


if __name__ == "__main__":
    names = sys.argv[1:] or ["index.html", "mythology-web.html", "mythology-timeline.html"]
    results = [check(n) for n in names]
    sys.exit(0 if all(results) else 1)
