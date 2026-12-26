"""Round 2b checks and repo screenshots.

Covers: web 2D/3D at 1440 and 390; all seven timeline views (the Timeline view of the same page)
at 1440 and 390; the axis label budget and collision rule; pin trail across reload; study notes
show/hide; search that finds an entry and flies to it. Saves one screenshot per view in screenshots/.
"""
import json
import pathlib
import sys
import tempfile
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[2]
SHOTS = ROOT / "screenshots"
SHOTS.mkdir(exist_ok=True)
OUT = pathlib.Path(tempfile.gettempdir()) / "myth_smoke"
OUT.mkdir(exist_ok=True)
LOGS = []
FAILS = []
TL_VIEWS = ["axis", "list", "phases", "genealogy", "groups", "types", "connections"]


def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + ((" | " + str(detail)) if detail != "" else ""))
    if not cond:
        FAILS.append(name)


def watch(page, tag):
    page.on("console", lambda m: LOGS.append((tag, "console." + m.type, m.text)) if m.type == "error" else None)
    page.on("pageerror", lambda e: LOGS.append((tag, "pageerror", str(e))))


def debug(page, expr):
    return page.evaluate("() => { const d = window.__mythDebug; return " + expr + "; }")


def shot(page, name):
    page.screenshot(path=str(SHOTS / name))
    print("screenshot ->", "screenshots/" + name, (SHOTS / name).stat().st_size // 1024, "KB")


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
    return page.evaluate("""() => ({ labels: window.__mythTl.labels(), rects: window.__mythTl.rects(),
        allowed: window.__mythTl.allowed(), rel: window.__mythTl.rel(), view: window.__mythTl.view(),
        zoom: document.getElementById('axisZoomLabel').textContent, slider: document.getElementById('axisZoom').value })""")


def minor_key(page):
    s = page.evaluate("() => { const s = FINAL.entries.slice().sort((a, b) => b.rank - a.rank); return s[0].key + '|' + s[0].title; }")
    return s.split("|")


def rank_of(page, keys):
    return page.evaluate("(keys) => keys.map(k => (FINAL.entries.find(e => e.key === k) || {}).rank || 9999)", keys)


def web_desktop(b):
    print("\n=== WEB desktop 1440 ===")
    ctx = b.new_context(viewport={"width": 1440, "height": 900})
    page = ctx.new_page(); watch(page, "web-1440")
    page.goto((ROOT / "mythology-web.html").as_uri() + "#web"); page.wait_for_timeout(1000)
    mk, mtitle = minor_key(page)

    # 2D labels at fit
    labels = debug(page, "d.labels()")
    check("2D 1440: full zoom out labels a limited set of major names", 6 <= len(labels) <= 16 and all(k in labels for k in ["zeus", "herakles", "athena"]), labels)
    check("2D 1440: minor figure label is hidden at full zoom out", mk not in labels and mtitle not in labels, mtitle)

    # search finds an entry and flies to it
    page.fill("#q", "herakles"); page.wait_for_timeout(350)
    sug = page.locator("#suggest button").first.inner_text() if page.locator("#suggest button").count() else ""
    check("2D 1440: search suggests Heracles", "Heracles" in sug, sug.replace("\n", " "))
    page.keyboard.press("Enter"); page.wait_for_timeout(900)
    pos = debug(page, "d.project('herakles')")
    box = page.evaluate("() => { const r = document.getElementById('stage').getBoundingClientRect(); return { w: r.width, h: r.height }; }")
    zr = debug(page, "d.zoomRatio()")
    check("2D 1440: search opens Heracles and flies to it", debug(page, "d.sel()") == "herakles" and page.inner_text("#detail h2") == "Heracles (Hercules)" and zr > 1.25 and abs(pos["x"] - box["w"] / 2) < box["w"] * 0.3 and abs(pos["y"] - box["h"] / 2) < box["h"] * 0.3,
          {"zoom": round(zr, 2), "pos": [round(pos["x"]), round(pos["y"])], "box": [round(box["w"]), round(box["h"])]})

    # study notes: visible by default, hide, reload, show
    note_txt = page.locator("#detail .study-note .desc").inner_text()
    check("1440: detail shows the study note by default", page.get_attribute("#notesToggle", "aria-pressed") == "true" and len(note_txt) > 40 and page.locator("#detail .study-note").first.is_visible(), note_txt[:70])
    page.click("#notesToggle"); page.wait_for_timeout(300)
    hidden_state = page.evaluate("() => ({ cls: document.body.classList.contains('notes-hidden'), pressed: document.getElementById('notesToggle').getAttribute('aria-pressed'), note: !!document.querySelector('#detail .study-note').offsetParent, hint: getComputedStyle(document.querySelector('#detail .notes-off-hint')).display })")
    check("1440: Study notes button hides notes and shows the hint", hidden_state["cls"] and hidden_state["pressed"] == "false" and not hidden_state["note"] and hidden_state["hint"] != "none", hidden_state)
    page.reload(); page.wait_for_timeout(1000)
    check("1440: hidden notes stay hidden after reload", page.evaluate("() => document.body.classList.contains('notes-hidden')") and page.get_attribute("#notesToggle", "aria-pressed") == "false" and not page.locator("#detail .study-note").first.is_visible())
    page.click("#notesToggle"); page.wait_for_timeout(300)
    check("1440: Study notes button shows notes again", not page.evaluate("() => document.body.classList.contains('notes-hidden')") and page.locator("#detail .study-note").first.is_visible())

    # filtered list panel: notes on cards follow the toggle
    page.click("#listWrap summary"); page.wait_for_timeout(400)
    n_cards = page.locator("#visList .entry-card").count()
    first_note = page.locator("#visList .entry-card .ec-note").first.inner_text()
    check("1440: filtered list shows entry cards with study notes", n_cards == 300 and len(first_note) > 20, {"cards": n_cards, "note": first_note[:50]})
    page.click("#notesToggle"); page.wait_for_timeout(300)
    check("1440: list hides the notes on cards when notes are off", not page.locator("#visList .entry-card .ec-note").first.is_visible() and page.locator("#visList .entry-card .ec-tag").first.is_visible())
    page.click("#notesToggle"); page.wait_for_timeout(300)
    check("1440: list shows the notes on cards again", page.locator("#visList .entry-card .ec-note").first.is_visible())

    # pin one entry, reload, trail is still there
    page.fill("#q", ""); page.click("#qClear"); page.wait_for_timeout(200)
    page.evaluate("() => window.__mythDebug.select(null, false)"); page.wait_for_timeout(250)
    page.fill("#q", "zeus"); page.wait_for_timeout(300); page.keyboard.press("Enter"); page.wait_for_timeout(800)
    page.click("#detail [data-pin]"); page.wait_for_timeout(350)
    check("1440: pin one entry (Zeus)", debug(page, "d.pins()") == ["zeus"] and page.inner_text("#trailCount") == "(1)", debug(page, "d.pins()"))
    page.reload(); page.wait_for_timeout(1000)
    pins_after = debug(page, "d.pins()")
    tray_open = not page.locator("#trailBody").is_hidden()
    tray_text = page.locator("#trailList").inner_text() if tray_open else ""
    check("1440: pin trail is still there after reload", pins_after == ["zeus"] and tray_open and "Zeus" in tray_text and page.inner_text("#trailCount") == "(1)", {"pins": pins_after, "tray": tray_text.replace("\n", " | ")[:80]})
    page.click("#trailClear"); page.wait_for_timeout(350)
    check("1440: Clear trail empties the trail", debug(page, "d.pins()") == [] and page.locator("#trailList .trail-item").count() == 0)
    page.evaluate("() => window.__mythDebug.select(null, false)")
    page.click("#listWrap summary"); page.wait_for_timeout(300)  # close the list panel
    page.fill("#q", ""); page.wait_for_timeout(150)
    page.click("#fitBtn"); page.wait_for_timeout(400)
    page.evaluate("window.scrollTo(0, 0)"); page.wait_for_timeout(200)
    page.locator("#stageWrap").scroll_into_view_if_needed(); page.wait_for_timeout(400)
    shot(page, "web-2d-1440.png")

    # 3D at 1440
    page.click("#mode3d"); page.wait_for_timeout(800); page.click("#resetCam"); page.wait_for_timeout(700)
    page.locator("#gl").scroll_into_view_if_needed(); page.wait_for_timeout(400)
    labels3 = debug(page, "d.labels()")
    perf3 = page.evaluate("() => window.__mythPerf")
    check("3D 1440: WebGL draws frames with labels", debug(page, "d.mode()") == "3d" and perf3["mode"] == "3d" and perf3["draws"] > 0 and len(labels3) > 0, {"labels": len(labels3), "lastDrawMs": perf3["lastDrawMs"]})
    check("3D 1440: full zoom out keeps only major labels", mk not in labels3 and all(k in labels3 for k in ["zeus", "herakles"]) and len(labels3) <= 16, labels3)
    shot(page, "web-3d-1440.png")
    page.fill("#q", "athena"); page.wait_for_timeout(300); page.keyboard.press("Enter"); page.wait_for_timeout(800)
    check("3D 1440: search opens Athena in 3D", debug(page, "d.sel()") == "athena" and page.inner_text("#detail h2") == "Athena (Minerva)" and debug(page, "d.mode()") == "3d", page.inner_text("#detail h2"))
    ctx.close()


def web_mobile(b):
    print("\n=== WEB phone 390 ===")
    ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True)
    page = ctx.new_page(); watch(page, "web-390")
    page.goto((ROOT / "mythology-web.html").as_uri() + "#web"); page.wait_for_timeout(1000)
    mk, mtitle = minor_key(page)
    sw = page.evaluate("[document.documentElement.scrollWidth, window.innerWidth]")
    check("390 web: no horizontal overflow", sw[0] <= sw[1], sw)
    hh = page.evaluate("() => Math.round(document.getElementById('notesToggle').getBoundingClientRect().height)")
    check("390 web: Study notes button is at least 44 px tall", hh is not None and hh >= 44, hh)
    labels = debug(page, "d.labels()")
    check("390 web 2D: fit shows major labels only", 6 <= len(labels) <= 16 and "zeus" in labels and mk not in labels and mtitle not in labels, len(labels))
    page.locator("#stageWrap").scroll_into_view_if_needed(); page.wait_for_timeout(400)
    shot(page, "web-2d-390.png")
    page.tap("#mode3d"); page.wait_for_timeout(900); page.tap("#resetCam"); page.wait_for_timeout(700)
    page.locator("#stageWrap").scroll_into_view_if_needed(); page.wait_for_timeout(400)
    labels3 = debug(page, "d.labels()")
    check("390 web 3D: draws labels, major names only", debug(page, "d.mode()") == "3d" and len(labels3) > 0 and "zeus" in labels3 and mk not in labels3, labels3)
    shot(page, "web-3d-390.png")
    # search opens the detail sheet with its study note
    page.fill("#q", "zeus"); page.wait_for_timeout(300); page.keyboard.press("Enter"); page.wait_for_timeout(900)
    sheet_open = "open" in (page.get_attribute("#detail", "class") or "")
    check("390 web: search opens Zeus in the detail sheet with a study note", sheet_open and page.inner_text("#detail h2") == "Zeus (Jupiter)" and page.locator("#detail .study-note .desc").first.is_visible() and debug(page, "d.sel()") == "zeus")
    page.locator("#detail [data-close]").first.tap(); page.wait_for_timeout(500)
    page.locator("#notesToggle").scroll_into_view_if_needed(); page.wait_for_timeout(300)
    page.tap("#notesToggle"); page.wait_for_timeout(300)
    check("390 web: Study notes button hides notes", page.evaluate("() => document.body.classList.contains('notes-hidden')") and page.get_attribute("#notesToggle", "aria-pressed") == "false")
    page.fill("#q", "zeus"); page.wait_for_timeout(300); page.keyboard.press("Enter"); page.wait_for_timeout(800)
    hint = page.evaluate("() => { const h = document.querySelector('#detail .notes-off-hint'); return getComputedStyle(h).display; }")
    check("390 web: hidden note shows the hint in the sheet", not page.locator("#detail .study-note").first.is_visible() and hint != "none", hint)
    page.locator("#detail [data-close]").first.tap(); page.wait_for_timeout(450)
    page.tap("#notesToggle"); page.wait_for_timeout(300)
    ctx.close()


def timeline_desktop(b):
    print("\n=== TIMELINE desktop 1440 ===")
    ctx = b.new_context(viewport={"width": 1440, "height": 900})
    page = ctx.new_page(); watch(page, "tl-1440")
    page.goto((ROOT / "mythology-web.html").as_uri() + "#timeline"); page.wait_for_timeout(1100)
    mk, mtitle = minor_key(page)
    has3d = page.evaluate("() => !!(document.querySelector('#viewTimeline #gl, #viewTimeline #mode3d, #viewTimeline .mode-3d'))")
    check("timeline views have no 3D mode (2D canvas only) and sit in the one page", not has3d and page.evaluate("() => window.__mythLib.state().view === 'timeline' && !!document.querySelector('#navTl.active')"), page.evaluate("() => window.__mythLib.state().view"))

    # axis labels: phase fit
    s = tl_state(page)
    check("axis 1440 at phase fit: limited key labels, no overlap, minor hidden", 3 <= len(s["labels"]) <= 30 and overlap_count(s["rects"]) == 0 and mk not in s["labels"] and abs(s["rel"] - 1) < 0.05,
          {"labels": len(s["labels"]), "overlaps": overlap_count(s["rects"])})
    # whole axis
    page.click("#axisFitAll"); page.wait_for_timeout(500)
    s_all = tl_state(page)
    extra = [k for k in s_all["labels"] if k not in s_all["allowed"]]
    check("axis 1440 Fit all: labels are major names only (top 12 + top of each type)", 3 <= len(s_all["labels"]) <= 18 and not extra and mk not in s_all["labels"], {"labels": s_all["labels"], "notAllowed": extra})
    check("axis 1440 Fit all: no label overlap", overlap_count(s_all["rects"]) == 0, overlap_count(s_all["rects"]))
    pct = round(s_all["rel"] * 100)
    check("axis 1440 Fit all: zoom label and slider match the zoom", s_all["zoom"] == str(pct) + "%" and int(s_all["slider"]) == pct, {"label": s_all["zoom"], "slider": s_all["slider"], "rel": round(s_all["rel"], 3)})
    page.click("#axisZoomOut"); page.wait_for_timeout(300)
    s_out = tl_state(page)
    check("axis 1440: zoom-out from Fit all does not zoom in", s_out["rel"] <= s_all["rel"] + 0.01, {"before": round(s_all["rel"], 3), "after": round(s_out["rel"], 3)})

    # phase 3: zoom in, more names appear, minor names appear, never an overlap
    page.locator("#axisRail button").nth(2).click(); page.wait_for_timeout(500)
    s_fit = tl_state(page)
    counts = [len(s_fit["labels"])]; overlaps = [overlap_count(s_fit["rects"])]; zoomed_labels = []
    for _ in range(4):
        page.click("#axisZoomIn"); page.wait_for_timeout(350)
        st = tl_state(page)
        counts.append(len(st["labels"])); overlaps.append(overlap_count(st["rects"])); zoomed_labels += st["labels"]
    ranks = rank_of(page, list(dict.fromkeys(zoomed_labels)))
    check("axis 1440: zooming in shows more labels than the phase fit", max(counts) > counts[0], counts)
    check("axis 1440: zooming in reveals minor names (rank > 60)", any(r > 60 for r in ranks), {"zoomedLabels": len(set(zoomed_labels)), "maxRank": max(ranks) if ranks else 0})
    check("axis 1440: no label overlap at any zoom step", sum(overlaps) == 0, {"overlaps": overlaps, "counts": counts})
    allowed_zoom = set(page.evaluate("() => window.__mythTl.allowed()"))
    check("axis 1440: zoomed labels stay inside the node area (no overlap with rail)", all(r["x"] >= 106 for r in tl_state(page)["rects"]), tl_state(page)["rects"][:2])

    # list view + notes toggle + search
    page.click("#tab-list"); page.wait_for_timeout(600)
    vis_note = page.locator("#entryList .entry-card .ec-note").first.is_visible()
    check("list 1440: cards show study notes by default", vis_note and page.locator("#entryList .entry-card").count() > 0)
    page.click("#notesToggle"); page.wait_for_timeout(300)
    check("list 1440: Study notes button hides the notes on cards", not page.locator("#entryList .entry-card .ec-note").first.is_visible() and page.get_attribute("#notesToggle", "aria-pressed") == "false" and page.locator("#entryList .entry-card .ec-tag").first.is_visible())
    page.locator("#entryList .entry-card").first.click(); page.wait_for_timeout(500)
    drawer_hidden = not page.locator("#tlDrawer .study-note").first.is_visible() and page.locator("#tlDrawer .notes-off-hint").first.is_visible()
    check("list 1440: entry panel hides its note and shows the hint when notes are off", drawer_hidden)
    page.keyboard.press("Escape"); page.wait_for_timeout(300)
    page.click("#notesToggle"); page.wait_for_timeout(300)
    check("list 1440: Study notes button shows notes again", page.locator("#entryList .entry-card .ec-note").first.is_visible() and page.get_attribute("#notesToggle", "aria-pressed") == "true")
    page.fill("#listQ", "minotaur"); page.wait_for_timeout(450)
    titles = page.locator("#entryList .entry-card b").all_inner_texts()
    check("list 1440: search finds the Minotaur", 0 < len(titles) < 60 and any("Minotaur" in t for t in titles), titles[:3])
    page.click("#listQClear"); page.wait_for_timeout(400)
    page.evaluate("window.scrollTo(0, 0)"); page.wait_for_timeout(200)

    # every view: active panel, visible content, one screenshot each
    page.click("#tab-axis"); page.wait_for_timeout(500); page.click("#axisFitAll"); page.wait_for_timeout(500)
    for v in TL_VIEWS:
        page.locator("#tab-" + v).scroll_into_view_if_needed(); page.wait_for_timeout(150)
        page.click("#tab-" + v); page.wait_for_timeout(650)
        info = page.evaluate("""(v) => { const el = document.getElementById('view-' + v); const sw = document.documentElement.scrollWidth, iw = window.innerWidth;
            return { active: el.classList.contains('active'), nodes: el.querySelectorAll('button, canvas, .entry-card, .phase-card, .gcard, .type-card, .conn-row, .house-btn, .tnode').length, sw: sw, iw: iw, view: window.__mythTl.view() }; }""", v)
        check("timeline 1440 view '" + v + "': active with content and no horizontal overflow", info["active"] and info["view"] == v and info["nodes"] > 0 and info["sw"] <= info["iw"], info)
        if v == "axis":
            page.locator("#axis").scroll_into_view_if_needed(); page.wait_for_timeout(350)
        else:
            page.evaluate("window.scrollTo(0, 0)"); page.wait_for_timeout(200)
        shot(page, "timeline-" + v + "-1440.png")
    ctx.close()


def timeline_mobile(b):
    print("\n=== TIMELINE phone 390 ===")
    ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True)
    page = ctx.new_page(); watch(page, "tl-390")
    page.goto((ROOT / "mythology-web.html").as_uri() + "#timeline"); page.wait_for_timeout(1100)
    mk, mtitle = minor_key(page)
    sw = page.evaluate("[document.documentElement.scrollWidth, window.innerWidth]")
    check("390 timeline: no horizontal overflow on axis", sw[0] <= sw[1], sw)
    hs = page.evaluate("""() => { const h = id => Math.round(document.getElementById(id).getBoundingClientRect().height);
        return { notes: h('notesToggle'), print: h('printViewBtn'), tab: Math.round(document.querySelector('.tab').getBoundingClientRect().height) }; }""")
    check("390 timeline: Study notes, Print and tab targets are at least 44 px", all(v >= 44 for v in hs.values()), hs)
    page.click("#axisFitAll"); page.wait_for_timeout(500)
    s = tl_state(page)
    extra = [k for k in s["labels"] if k not in s["allowed"]]
    check("390 timeline Fit all: major names only and no overlap", 2 <= len(s["labels"]) <= 18 and not extra and mk not in s["labels"] and overlap_count(s["rects"]) == 0, {"labels": s["labels"], "notAllowed": extra})
    check("390 timeline Fit all: zoom readout matches the slider", s["zoom"] == str(round(s["rel"] * 100)) + "%" and int(s["slider"]) == round(s["rel"] * 100), {"label": s["zoom"], "slider": s["slider"]})
    page.screenshot(path=str(OUT / "r2b-tl-390-fitall.png"))
    page.click("#axisFitPhase"); page.wait_for_timeout(450)
    s = tl_state(page)
    check("390 timeline phase fit: key labels, no overlap, minor hidden", len(s["labels"]) >= 2 and overlap_count(s["rects"]) == 0 and mk not in s["labels"], {"labels": len(s["labels"])})
    page.locator("#axis").scroll_into_view_if_needed(); page.wait_for_timeout(300)

    for v in TL_VIEWS:
        page.locator("#tab-" + v).scroll_into_view_if_needed(); page.wait_for_timeout(200)
        page.tap("#tab-" + v); page.wait_for_timeout(700)
        info = page.evaluate("""(v) => { const el = document.getElementById('view-' + v);
            return { active: el.classList.contains('active'), nodes: el.querySelectorAll('button, canvas, .entry-card, .phase-card, .gcard, .type-card, .conn-row, .house-btn, .tnode').length,
                     sw: document.documentElement.scrollWidth, iw: window.innerWidth, view: window.__mythTl.view() }; }""", v)
        check("390 timeline view '" + v + "': active with content and no horizontal overflow", info["active"] and info["view"] == v and info["nodes"] > 0 and info["sw"] <= info["iw"], info)
        if v == "list":
            check("390 timeline list: cards show study notes", page.locator("#entryList .entry-card .ec-note").first.is_visible())
            page.locator("#notesToggle").scroll_into_view_if_needed(); page.wait_for_timeout(200)
            page.tap("#notesToggle"); page.wait_for_timeout(350)
            check("390 timeline list: Study notes button hides notes", not page.locator("#entryList .entry-card .ec-note").first.is_visible() and page.get_attribute("#notesToggle", "aria-pressed") == "false")
            page.tap("#notesToggle"); page.wait_for_timeout(350)
            check("390 timeline list: Study notes button shows notes again", page.locator("#entryList .entry-card .ec-note").first.is_visible())
        if v == "axis":
            page.locator("#axis").scroll_into_view_if_needed(); page.wait_for_timeout(350)
        else:
            page.evaluate("(v) => { const el = document.getElementById('view-' + v); window.scrollTo(0, el.getBoundingClientRect().top + window.scrollY - 6); }", v); page.wait_for_timeout(300)
        shot(page, "timeline-" + v + "-390.png")
    ctx.close()


if __name__ == "__main__":
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome")
        try:
            web_desktop(b)
            web_mobile(b)
            timeline_desktop(b)
            timeline_mobile(b)
        finally:
            b.close()
    print("--- console/page errors ---")
    for l in LOGS:
        print(l)
    if not LOGS:
        print("none")
    print("--- FAILS:", len(FAILS), "---")
    for f in FAILS:
        print(" -", f)
    sys.exit(1 if (FAILS or LOGS) else 0)
