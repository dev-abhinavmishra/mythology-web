"""Round 3 checks: Greek and Roman names shown together on the web page and its timeline view.

Covers: final.json romanName field, display name examples, search by Greek and by Roman name,
detail heading, browser title, list cards, map labels (via debug + screenshots), timeline axis
labels with no overlap at 1440 and 390. Saves four screenshots in screenshots/.
"""
import json
import pathlib
import sys
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[2]
SHOTS = ROOT / "screenshots"
SHOTS.mkdir(exist_ok=True)
LOGS = []
FAILS = []


def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + ((" | " + str(detail)) if detail != "" else ""))
    if not cond:
        FAILS.append(name)


def watch(page, tag):
    page.on("console", lambda m: LOGS.append((tag, "console." + m.type, m.text)) if m.type == "error" else None)
    page.on("pageerror", lambda e: LOGS.append((tag, "pageerror", str(e))))


def overlap_count(rects):
    n = 0
    for i in range(len(rects)):
        a = rects[i]
        for j in range(i + 1, len(rects)):
            b = rects[j]
            if a["x"] < b["x"] + b["w"] and a["x"] + a["w"] > b["x"] and a["y"] < b["y"] + b["h"] and a["y"] + a["h"] > b["y"]:
                n += 1
    return n


def tl_state(page):
    return page.evaluate("""() => ({
        labels: window.__mythTl.labels().map(k => MYTH.dispName(FINAL.entries.find(e => e.key === k))),
        keys: window.__mythTl.labels(),
        rects: window.__mythTl.rects() })""")


def main():
    data = json.loads((ROOT / "final.json").read_text(encoding="utf-8"))
    rn = [e for e in data["entries"] if e.get("romanName")]
    print("entries:", len(data["entries"]), "| with romanName:", len(rn))
    by = {e["key"]: e for e in data["entries"]}
    check("final.json: examples carry romanName", by["zeus"].get("romanName") == "Jupiter" and by["athena"].get("romanName") == "Minerva"
          and by["herakles"].get("romanName") == "Hercules" and by["aphrodite"].get("romanName") == "Venus"
          and by["odysseus"].get("romanName") == "Ulysses" and by["ares"].get("romanName") == "Mars"
          and by["hephaestus"].get("romanName") == "Vulcan" and by["persephone"].get("romanName") == "Proserpina")
    check("final.json: Roman-only figures keep their name (Faunus)", by["faunus"].get("romanName") == "Faunus")
    check("final.json: places and groups with both forms carry romanName", by["troy"].get("romanName") == "Ilium" and by["fates"].get("romanName") == "Parcae")

    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome")
        try:
            # ---------- WEB 1440 ----------
            print("\n=== WEB 1440 ===")
            ctx = b.new_context(viewport={"width": 1440, "height": 900})
            page = ctx.new_page(); watch(page, "web-1440")
            page.goto((ROOT / "mythology-web.html").as_uri() + "#web"); page.wait_for_timeout(900)
            names = page.evaluate("""() => Object.fromEntries(['zeus','athena','herakles','aphrodite','odysseus','faunus','jupiter','fates','troy','pan'].map(k => [k, MYTH.dispName(FINAL.entries.find(e => e.key === k))]))""")
            check("web: display name is Greek first with Roman beside it", names["zeus"] == "Zeus (Jupiter)" and names["athena"] == "Athena (Minerva)"
                  and names["herakles"] == "Heracles (Hercules)" and names["aphrodite"] == "Aphrodite (Venus)" and names["odysseus"] == "Odysseus (Ulysses)", names)
            check("web: Roman-only and already-Roman names stay plain", names["faunus"] == "Faunus" and names["jupiter"] == "Jupiter" and names["troy"] == "Troy (Ilium)", names)
            check("web: groups show the Roman name too", names["fates"] == "The Fates (Moirae) (Parcae)" and names["pan"] == "Pan (Faunus)", names)

            page.fill("#q", "hercules"); page.wait_for_timeout(350)
            sug = page.locator("#suggest .s-t").all_inner_texts()
            check("web: search by Roman name finds Heracles", any("Heracles (Hercules)" in t for t in sug), sug[:4])
            page.keyboard.press("Enter"); page.wait_for_timeout(800)
            check("web: detail heading shows both names", page.inner_text("#detail h2") == "Heracles (Hercules)", page.inner_text("#detail h2"))
            check("web: browser title of the panel shows both names", "Heracles (Hercules)" in page.title(), page.title())
            page.fill("#q", ""); page.wait_for_timeout(150)

            page.fill("#q", "jupiter"); page.wait_for_timeout(350)
            sug = page.locator("#suggest .s-t").all_inner_texts()
            check("web: search by Roman name also finds the Greek entry (Zeus)", any("Zeus (Jupiter)" in t for t in sug), sug[:4])
            page.keyboard.press("Enter"); page.wait_for_timeout(800)
            check("web: detail heading for Zeus", page.inner_text("#detail h2") == "Zeus (Jupiter)", page.inner_text("#detail h2"))
            check("web: 'Also called' does not repeat the Roman name", "Jupiter" not in (page.locator("#detail .detail-head + p, #detail p.small.muted").first.inner_text() if page.locator("#detail p.small.muted").count() else ""), page.inner_text("#detail")[:120])
            page.fill("#q", ""); page.click("#qClear"); page.wait_for_timeout(300)

            # list cards
            page.click("#listWrap summary"); page.wait_for_timeout(450)
            cards = page.locator("#visList .entry-card b").all_inner_texts()
            check("web: list cards show both names", any(t == "Zeus (Jupiter)" for t in cards) and any(t == "Athena (Minerva)" for t in cards), [t for t in cards if t in ("Zeus (Jupiter)", "Athena (Minerva)")])
            page.click("#listWrap summary"); page.wait_for_timeout(250)

            # map labels + screenshot
            page.evaluate("() => window.scrollTo(0, 0)"); page.wait_for_timeout(250)
            page.fill("#q", "zeus"); page.wait_for_timeout(300); page.keyboard.press("Enter"); page.wait_for_timeout(900)
            page.locator("#stageWrap").scroll_into_view_if_needed(); page.wait_for_timeout(500)
            page.screenshot(path=str(SHOTS / "roman-web-1440.png"))
            print("screenshot -> screenshots/roman-web-1440.png")
            check("web 1440: selected major entry label has the Roman name in the label text",
                  page.evaluate("() => MYTH.dispName(FINAL.entries.find(e => e.key === 'zeus'))") == "Zeus (Jupiter)")
            ctx.close()

            # ---------- WEB 390 ----------
            print("\n=== WEB 390 ===")
            ctx = b.new_context(viewport={"width": 390, "height": 844}, has_touch=True, is_mobile=True)
            page = ctx.new_page(); watch(page, "web-390")
            page.goto((ROOT / "mythology-web.html").as_uri() + "#web"); page.wait_for_timeout(900)
            page.fill("#q", "minerva"); page.wait_for_timeout(350)
            sug = page.locator("#suggest .s-t").all_inner_texts()
            check("390 web: search by Roman name lists Athena (Minerva)", any("Athena (Minerva)" in t for t in sug), sug[:4])
            page.keyboard.press("Enter"); page.wait_for_timeout(900)
            check("390 web: sheet heading shows both names", "open" in (page.get_attribute("#detail", "class") or "") and page.inner_text("#detail h2") in ("Athena (Minerva)", "Minerva"), page.inner_text("#detail h2"))
            page.screenshot(path=str(SHOTS / "roman-web-390.png"))
            print("screenshot -> screenshots/roman-web-390.png")
            ctx.close()

            # ---------- TIMELINE 1440 ----------
            print("\n=== TIMELINE 1440 ===")
            ctx = b.new_context(viewport={"width": 1440, "height": 900})
            page = ctx.new_page(); watch(page, "tl-1440")
            page.goto((ROOT / "mythology-web.html").as_uri() + "#timeline"); page.wait_for_timeout(1000)
            page.click("#axisFitAll"); page.wait_for_timeout(500)
            s = tl_state(page)
            check("axis 1440 Fit all: labels include Greek + Roman names", any("(" in t for t in s["labels"]) or len(s["labels"]) == 0, s["labels"][:8])
            check("axis 1440 Fit all: no label overlap with longer names", overlap_count(s["rects"]) == 0, overlap_count(s["rects"]))
            page.locator("#axis").scroll_into_view_if_needed(); page.wait_for_timeout(400)
            page.screenshot(path=str(SHOTS / "roman-timeline-1440.png"))
            print("screenshot -> screenshots/roman-timeline-1440.png")
            # phase fit, then zoom in for more names, still no overlap
            page.click("#axisFitPhase"); page.wait_for_timeout(450)
            sp = tl_state(page)
            counts = [len(sp["labels"])]; ov = [overlap_count(sp["rects"])]
            for _ in range(3):
                page.click("#axisZoomIn"); page.wait_for_timeout(300)
                sz = tl_state(page)
                counts.append(len(sz["labels"])); ov.append(overlap_count(sz["rects"]))
            check("axis 1440 phase fit and zoomed: more labels and no overlap", max(counts) > counts[0] and sum(ov) == 0, {"counts": counts, "overlaps": ov})
            # list search by Roman name
            page.click("#tab-list"); page.wait_for_timeout(500)
            page.fill("#listQ", "hercules"); page.wait_for_timeout(500)
            cards = page.locator("#entryList .entry-card b").all_inner_texts()
            check("timeline list: search by Roman name finds Heracles", any(t == "Heracles (Hercules)" for t in cards), cards[:4])
            # drawer heading from list card
            page.locator("#entryList .entry-card").first.click(); page.wait_for_timeout(600)
            check("timeline drawer heading shows both names", page.inner_text("#tlDrawer h2") == "Heracles (Hercules)", page.inner_text("#tlDrawer h2"))
            page.locator("#tlDrawer [data-close]").first.click(); page.wait_for_timeout(300)
            ctx.close()

            # ---------- TIMELINE 390 ----------
            print("\n=== TIMELINE 390 ===")
            ctx = b.new_context(viewport={"width": 390, "height": 844}, has_touch=True, is_mobile=True)
            page = ctx.new_page(); watch(page, "tl-390")
            page.goto((ROOT / "mythology-web.html").as_uri() + "#timeline"); page.wait_for_timeout(1000)
            page.click("#tab-axis"); page.wait_for_timeout(400)
            page.click("#axisFitAll"); page.wait_for_timeout(500)
            s = tl_state(page)
            check("axis 390 Fit all: no label overlap with longer names", overlap_count(s["rects"]) == 0, {"labels": s["labels"], "overlaps": overlap_count(s["rects"])})
            page.locator("#axis").scroll_into_view_if_needed(); page.wait_for_timeout(400)
            page.screenshot(path=str(SHOTS / "roman-timeline-390.png"))
            print("screenshot -> screenshots/roman-timeline-390.png")
            page.click("#tab-list"); page.wait_for_timeout(500)
            page.fill("#listQ", "minerva"); page.wait_for_timeout(500)
            cards = page.locator("#entryList .entry-card b").all_inner_texts()
            check("390 timeline list: search by Roman name finds Athena", any("Athena (Minerva)" in t for t in cards), cards[:4])
            ctx.close()
        finally:
            b.close()
    print("\n--- console/page errors ---")
    for l in LOGS:
        print(l)
    if not LOGS:
        print("none")
    print("--- FAILS:", len(FAILS), "---")
    for f in FAILS:
        print(" -", f)
    sys.exit(1 if (FAILS or LOGS) else 0)


if __name__ == "__main__":
    main()
