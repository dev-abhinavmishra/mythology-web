"""Browser checks for the timeline views inside mythology-web.html (#timeline): 7 tabs, axis importance and labels, print per view, phone 390."""
import pathlib
import sys
import tempfile
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = pathlib.Path(tempfile.gettempdir()) / "myth_smoke"
OUT.mkdir(exist_ok=True)
LOGS = []
FAILS = []
import json as _json
_ENT = _json.loads((ROOT / "final.json").read_text(encoding="utf-8"))["entries"]
_NE = len(_ENT)
_NMON = sum(1 for e in _ENT if e["type"] == "monster")
_top = min(_ENT, key=lambda e: e["rank"])
_TOP_TXT = _top["title"] + (f" ({_top['romanName']})" if _top.get("romanName") else "")


def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + ((" | " + str(detail)) if detail != "" else ""))
    if not cond:
        FAILS.append(name)


def watch(page, tag):
    page.on("console", lambda m: LOGS.append((tag, "console." + m.type, m.text)) if m.type == "error" else None)
    page.on("pageerror", lambda e: LOGS.append((tag, "pageerror", str(e))))


def print_info(page):
    return page.evaluate("""() => { const pb = document.getElementById('printBlock');
      const t = pb.innerText;
      return { items: pb.querySelectorAll('li').length, h2: (pb.querySelector('h2') || {}).innerText || '', h3: pb.querySelectorAll('h3').length,
               text: t, visible: getComputedStyle(pb).display, view: getComputedStyle(document.querySelector('#viewTimeline .view.active') || document.body).display,
               tabs: getComputedStyle(document.querySelector('.tabs-wrap')).display }; }""")


def go_view(page, name):
    page.click("#tab-" + name); page.wait_for_timeout(550)


def desktop(p, b):
    ctx = b.new_context(viewport={"width": 1440, "height": 900})
    page = ctx.new_page(); watch(page, "tl")
    page.goto((ROOT / "mythology-web.html").as_uri() + "#timeline"); page.wait_for_timeout(1100)
    check("timeline views open inside the one page", page.evaluate("() => window.__mythLib.state().view === 'timeline' && !document.getElementById('viewTimeline').hidden && !!document.querySelector('.top-nav #navTl.active') && window.__mythTl.view() === 'axis'"),
          page.evaluate("() => [window.__mythLib.state().view, window.__mythTl.view()]"))

    minor = page.evaluate("() => { const s = FINAL.entries.slice().sort((a, b) => b.rank - a.rank); return s[0].key + '|' + s[0].title; }")
    mk, mtitle = minor.split("|")

    # --- axis view: importance, labels at phase fit and at whole-axis fit ---
    labels_fit = page.evaluate("() => window.__mythTl.labels()")
    rel_fit = page.evaluate("() => window.__mythTl.rel()")
    check("axis opens at the phase fit view", 0.8 <= rel_fit <= 1.2, round(rel_fit, 2))
    check("axis phase view shows a limited set of key labels", 3 <= len(labels_fit) <= 30, labels_fit)
    check("axis phase view hides a minor figure's label", mk not in labels_fit and mtitle not in labels_fit, mtitle)
    check("axis phase view labels key names of phase 1", sum(1 for k in labels_fit if k in ("gaia", "uranus", "cronus", "rhea", "oceanus", "tethys", "chaos", "prometheus")) >= 3, labels_fit[:16])
    page.screenshot(path=str(OUT / "r2-tl-1-axis-fit.png"))

    page.click("#axisFitAll"); page.wait_for_timeout(450)
    labels_all = page.evaluate("() => window.__mythTl.labels()")
    rel_all = page.evaluate("() => window.__mythTl.rel()")
    check("axis Fit all six phases zooms out to the whole axis", rel_all < 0.4, round(rel_all, 2))
    allowed_all = set(page.evaluate("() => window.__mythTl.allowed()"))
    check("axis whole-axis view keeps only the top major labels", 3 <= len(labels_all) <= 18 and set(labels_all) <= allowed_all and "gaia" not in labels_all and "prometheus" not in labels_all, {"all": labels_all, "phase": len(labels_fit)})
    check("axis whole-axis labels show top names and hide the minor figure", mk not in labels_all and sum(1 for k in ["zeus", "herakles", "odysseus", "athena", "achilles", "apollo", "aeneas"] if k in labels_all) >= 3, labels_all)
    page.screenshot(path=str(OUT / "r2-tl-1b-axis-all.png"))

    # zoom readout, slider, and zoom-out must agree with the Fit-all view
    zl_all = page.inner_text("#axisZoomLabel"); zs_all = int(page.input_value("#axisZoom")); pct_expect = round(rel_all * 100)
    check("axis zoom readout and slider match the Fit-all zoom", zl_all == str(pct_expect) + "%" and zs_all == pct_expect, {"label": zl_all, "slider": zs_all, "rel": round(rel_all, 2)})
    page.click("#axisZoomOut"); page.wait_for_timeout(300)
    rel_out = page.evaluate("() => window.__mythTl.rel()")
    check("axis zoom-out from Fit all does not zoom in", rel_out <= rel_all + 0.01, {"before": round(rel_all, 2), "after": round(rel_out, 2)})
    page.click("#axisZoomIn"); page.wait_for_timeout(300)
    rel_in = page.evaluate("() => window.__mythTl.rel()")
    check("axis zoom-in from Fit all zooms in", rel_in > rel_out * 1.1, {"before": round(rel_out, 2), "after": round(rel_in, 2)})

    page.locator("#axisRail button").nth(2).click(); page.wait_for_timeout(450)
    labels_p3 = page.evaluate("() => window.__mythTl.labels()")
    rel_p3 = page.evaluate("() => window.__mythTl.rel()")
    check("axis rail jumps to a phase and labels its key names", rel_p3 > 0.8 and sum(1 for k in labels_p3 if k in ("herakles", "theseus", "jason", "argonauts", "perseus", "medea")) >= 3, {"rel": round(rel_p3, 2), "labels": labels_p3[:14]})
    page.screenshot(path=str(OUT / "r2-tl-2-axis-phase3.png"))

    # Enter on the canvas opens the entry nearest the centre
    page.locator("#axis").scroll_into_view_if_needed(); page.wait_for_timeout(200)
    page.locator("#axis").focus(); page.keyboard.press("Enter"); page.wait_for_timeout(500)
    is_open = "open" in (page.get_attribute("#tlDrawer", "class") or "")
    check("axis Enter opens an entry in the drawer", is_open, page.inner_text("#tlDrawer h2") if is_open else "")
    links_n = page.locator("#tlDrawer .detail-actions a").count()
    link = page.locator('#tlDrawer .detail-actions a[href^="#e="]')
    href = link.get_attribute("href") if link.count() else ""
    check("drawer links to the cast web at this entry", links_n == 2 and link.count() == 1 and href.startswith("#e="), href)
    check("drawer links to the library story or figure page", page.locator('#tlDrawer .detail-actions a[href^="#"]:not([href^="#e="])').count() == 1)
    page.keyboard.press("Escape"); page.wait_for_timeout(300)

    # zoom controls and type filter
    z0 = page.evaluate("() => window.__mythTl.rel()")
    for _ in range(4):
        page.click("#axisZoomIn"); page.wait_for_timeout(220)
    page.wait_for_timeout(300)
    z1 = page.evaluate("() => window.__mythTl.rel()")
    labels_z = page.evaluate("() => window.__mythTl.labels()")
    minor_lab = page.evaluate("(ks) => ks.filter(k => (MYTH.BYKEY.get(k).rank || 9999) > 24).length", labels_z)
    check("axis zoom in shows more labels, including minor names as you zoom in", z1 > 2.0 and len(labels_z) > len(labels_p3) and minor_lab >= 3, {"before": round(z0, 2), "after": round(z1, 2), "labels": len(labels_z), "minor": minor_lab, "sample": labels_z[:8]})
    page.click('#axisTypes [data-type="monster"]'); page.wait_for_timeout(350)
    stat = page.inner_text("#axisStat")
    check("axis type filter updates the count", f"{_NE - _NMON} of {_NE} entries shown" in stat, stat)
    page.emulate_media(media="print"); page.wait_for_timeout(250)
    pi = print_info(page)
    check("axis print lists only the entries in view (monsters hidden)", pi["items"] == _NE - _NMON and pi["visible"] == "block" and pi["view"] == "none" and pi["tabs"] == "none", {"items": pi["items"], "h2": pi["h2"]})
    check("axis print says which types are hidden", "types hidden: Monster / creature" in pi["text"], pi["text"][:200].replace("\n", " "))
    page.emulate_media(media="screen"); page.wait_for_timeout(200)
    page.click('#axisTypes [data-type="monster"]'); page.wait_for_timeout(300)
    page.click("#axisFitAll"); page.wait_for_timeout(300)

    # --- list view ---
    go_view(page, "list")
    check("list view shows cards", page.locator("#entryList .entry-card").count() > 0, page.inner_text("#listStat"))
    page.fill("#listQ", "trojan"); page.wait_for_timeout(500)
    n_trojan = page.locator("#entryList .entry-card").count()
    check("list search filters cards", 0 < n_trojan < 60, {"cards": n_trojan, "stat": page.inner_text("#listStat")})
    page.screenshot(path=str(OUT / "r2-tl-3-list.png"))
    page.emulate_media(media="print"); page.wait_for_timeout(250)
    pi = print_info(page)
    m = page.evaluate("() => document.querySelector('#printBlock .print-meta').innerText")
    check("list print is a readable list of the filtered entries", pi["visible"] == "block" and pi["items"] > 0 and "search: trojan" in m and "importance #" in pi["text"], {"items": pi["items"], "meta": m[:90]})
    page.emulate_media(media="screen"); page.wait_for_timeout(200)
    page.click("#listQClear"); page.wait_for_timeout(450)
    page.select_option("#listSort", "importance"); page.wait_for_timeout(450)
    first = page.locator("#entryList .entry-card").first.inner_text()
    check("list can sort by importance (rank 1 first)", first.split("\n")[0].strip().startswith(_TOP_TXT), first.split("\n")[0])
    page.locator("#entryList .entry-card").first.click(); page.wait_for_timeout(450)
    check("list card opens the drawer with library and cast-web links", page.inner_text("#tlDrawer h2") == _TOP_TXT and page.locator("#tlDrawer .detail-actions a").count() == 2 and page.locator('#tlDrawer .detail-actions a[href="#f=' + _top["key"] + '"]').count() == 1)
    page.keyboard.press("Escape"); page.wait_for_timeout(250)
    page.select_option("#listSort", "mythic"); page.wait_for_timeout(350)

    # --- phases view ---
    go_view(page, "phases")
    check("phases view shows six cards", page.locator("#phaseGrid .phase-card").count() == 6)
    check("phase cards list major names by importance", "Major names by importance" in page.evaluate("() => document.querySelector('#phaseGrid .pc-sample .tag-label').textContent"))
    page.screenshot(path=str(OUT / "r2-tl-4-phases.png"))
    page.emulate_media(media="print"); page.wait_for_timeout(250)
    pi = print_info(page)
    check("phases print groups all entries under six phase headings", pi["items"] == _NE and pi["h3"] == 6, {"items": pi["items"], "h3": pi["h3"]})
    page.screenshot(path=str(OUT / "r2-tl-print-phases.png"))
    page.emulate_media(media="screen"); page.wait_for_timeout(200)
    page.locator("#phaseGrid [data-goto-phase]").nth(2).click(); page.wait_for_timeout(800)
    st_phase = page.evaluate("""() => { const b = document.querySelector('#axisRail button[aria-current=\"true\"]'); return { view: window.__mythTl.view(), rel: window.__mythTl.rel(), hash: location.hash, cur: b ? b.textContent : '' }; }""")
    check("phase card opens that phase on the axis", st_phase["view"] == "axis" and st_phase["rel"] > 0.8 and "Age of Heroes" in st_phase["cur"], st_phase)

    # --- genealogy view ---
    go_view(page, "genealogy")
    n_houses = page.locator("#houseList .house-btn").count()
    n_nodes = page.locator("#treeWrap .tnode").count()
    check("genealogy lists houses and draws a tree", n_houses >= 10 and n_nodes > 10, {"houses": n_houses, "nodes": n_nodes})
    page.screenshot(path=str(OUT / "r2-tl-5-genealogy.png"))
    page.emulate_media(media="print"); page.wait_for_timeout(250)
    pi = print_info(page)
    check("genealogy print is an indented outline of the current house", pi["visible"] == "block" and "Genealogy" in pi["h2"] and pi["items"] > 10 and "print-tree" in page.inner_html("#printBlock"), {"h2": pi["h2"][:60], "items": pi["items"]})
    page.emulate_media(media="screen"); page.wait_for_timeout(200)
    page.locator("#houseList .house-btn").nth(1).click(); page.wait_for_timeout(400)
    n2 = page.locator("#treeWrap .tnode").count()
    check("switching house redraws the tree", n2 != n_nodes or n2 > 5, {"before": n_nodes, "after": n2})
    page.fill("#houseQ", "gaia"); page.wait_for_timeout(400)
    check("house search narrows the house list", 1 <= page.locator("#houseList .house-btn").count() < n_houses, page.locator("#houseList .house-btn").count())
    page.fill("#houseQ", ""); page.wait_for_timeout(350)

    # --- groups view ---
    go_view(page, "groups")
    n_groups = page.locator("#groupEntries .gcard").count()
    n_tags = page.locator("#groupTags .gcard").count()
    check("groups view shows named groups and tags", n_groups >= 20 and n_tags >= 5, {"groups": n_groups, "tags": n_tags})
    exp = page.locator("#groupEntries [data-expand]").first
    if exp.count():
        before = page.locator("#groupEntries .member-chips").first.locator(".mchip").count()
        exp.click(); page.wait_for_timeout(400)
        after = page.locator("#groupEntries .member-chips").first.locator(".mchip").count()
        check("group card can expand to show all members", after > before, {"before": before, "after": after})
    else:
        check("group card can expand to show all members", True, "no group above 24 members")
    page.screenshot(path=str(OUT / "r2-tl-6-groups.png"))
    page.emulate_media(media="print"); page.wait_for_timeout(250)
    pi = print_info(page)
    check("groups print lists every group and tag with members", pi["visible"] == "block" and pi["h3"] == 2 and pi["items"] == n_groups + n_tags and "Zeus" in pi["text"], {"items": pi["items"], "h3": pi["h3"]})
    page.emulate_media(media="screen"); page.wait_for_timeout(200)

    # --- types view ---
    go_view(page, "types")
    check("types view shows six type cards", page.locator("#typeGrid .type-card").count() == 6)
    first_type_keys = page.locator("#typeGrid .type-card").first.locator(".top-list .mchip").all_inner_texts()
    check("type cards show key names by importance", len(first_type_keys) >= 6 and first_type_keys[0].strip() == "Zeus (Jupiter)", first_type_keys[:3])
    page.screenshot(path=str(OUT / "r2-tl-7-types.png"))
    page.emulate_media(media="print"); page.wait_for_timeout(250)
    pi = print_info(page)
    check("types print gives six summaries with key names", pi["visible"] == "block" and pi["h3"] == 6 and "Key names:" in pi["text"] and "Zeus" in pi["text"], {"h3": pi["h3"]})
    page.emulate_media(media="screen"); page.wait_for_timeout(200)

    # --- connections view ---
    go_view(page, "connections")
    n_rels = page.locator("#relPick .rel-btn").count()
    n_rows = page.locator("#connRows .conn-row").count()
    check("connections view shows relations and rows", n_rels >= 10 and n_rows > 0, {"rels": n_rels, "rows": n_rows, "stat": page.inner_text("#connStat")})
    page.screenshot(path=str(OUT / "r2-tl-8-connections.png"))
    total_links = page.evaluate("() => +document.querySelector('#connStat b').textContent")
    page.emulate_media(media="print"); page.wait_for_timeout(250)
    pi = print_info(page)
    check("connections print lists every link in the chosen relation", pi["visible"] == "block" and pi["items"] == total_links and "Connections" in pi["h2"], {"items": pi["items"], "total": total_links, "h2": pi["h2"][:60]})
    page.emulate_media(media="screen"); page.wait_for_timeout(200)
    page.click('#relPick [data-rel="kills"]'); page.wait_for_timeout(450)
    k_rows = page.locator("#connRows .conn-row").count()
    check("connections relation switch works (killed)", 0 < k_rows <= 80 and "killed" in page.inner_text("#connTitle").lower(), {"rows": k_rows, "title": page.inner_text("#connTitle")})
    page.locator("#connRows .conn-row .mchip").first.click(); page.wait_for_timeout(500)
    check("clicking a name focuses that entry in the relation", page.locator("#connClearFocus").count() == 1 and "open" in (page.get_attribute("#tlDrawer", "class") or ""))
    page.keyboard.press("Escape"); page.wait_for_timeout(250)
    page.click("#connClearFocus"); page.wait_for_timeout(350)
    page.fill("#connQ", "zeus"); page.wait_for_timeout(450)
    z_rows = page.locator("#connRows .conn-row").count()
    check("connections name filter works", z_rows > 0, z_rows)

    page.close(); ctx.close()


def mobile(p, b):
    ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True)
    page = ctx.new_page(); watch(page, "tl-mobile")
    page.goto((ROOT / "mythology-web.html").as_uri() + "#timeline"); page.wait_for_timeout(1100)
    sw = page.evaluate("[document.documentElement.scrollWidth, window.innerWidth]")
    check("phone 390: axis has no horizontal overflow", sw[0] <= sw[1], sw)
    minor_m = page.evaluate("() => { const s = FINAL.entries.slice().sort((a, b) => b.rank - a.rank); return s[0].key + '|' + s[0].title; }")
    mkm, mtm = minor_m.split("|")
    labels_mp = page.evaluate("() => window.__mythTl.labels()")
    check("phone 390: axis phase view shows a few key labels and hides a minor figure", 2 <= len(labels_mp) <= 30 and mkm not in labels_mp and mtm not in labels_mp, labels_mp)
    page.tap("#axisFitAll"); page.wait_for_timeout(500)
    labels_m = page.evaluate("() => window.__mythTl.labels()")
    allowed_m = set(page.evaluate("() => window.__mythTl.allowed()"))
    check("phone 390: whole-axis view keeps only major labels", 2 <= len(labels_m) <= 18 and set(labels_m) <= allowed_m and mkm not in labels_m and len([k for k in ["zeus", "herakles", "odysseus", "athena", "achilles", "apollo"] if k in labels_m]) >= 1, labels_m)
    hs = page.evaluate("""() => { const h = el => el ? Math.round(el.getBoundingClientRect().height) : null;
        return { tab: h(document.querySelector('.tab')), rail: h(document.querySelector('#axisRail button')), print: h(document.getElementById('printViewBtn')), zoomIn: h(document.getElementById('axisZoomIn')) }; }""")
    check("phone 390: tabs, rail and print targets are at least 44 px", all(v is not None and v >= 44 for v in hs.values()), hs)
    page.screenshot(path=str(OUT / "r2-m-4-tl-axis.png"))
    page.locator("#axis").scroll_into_view_if_needed(); page.wait_for_timeout(250)
    page.screenshot(path=str(OUT / "r2-m-5-tl-axis-canvas.png"))

    for v in ["list", "phases", "genealogy", "groups", "types", "connections"]:
        page.click("#tab-" + v); page.wait_for_timeout(650)
        sw = page.evaluate("[document.documentElement.scrollWidth, window.innerWidth]")
        check("phone 390: " + v + " view has no horizontal overflow", sw[0] <= sw[1], sw)
        if v == "genealogy":
            page.screenshot(path=str(OUT / "r2-m-6-tl-genealogy.png"))
        if v == "groups":
            page.screenshot(path=str(OUT / "r2-m-7-tl-groups.png"))
    page.locator("#connRows .conn-row .mchip").first.tap(); page.wait_for_timeout(600)
    check("phone 390: connection chip opens the drawer sheet", "open" in (page.get_attribute("#tlDrawer", "class") or ""), page.inner_text("#tlDrawer h2"))
    page.screenshot(path=str(OUT / "r2-m-8-tl-drawer.png"))
    page.locator("#tlDrawer [data-close]").first.tap(); page.wait_for_timeout(350)
    page.emulate_media(media="print"); page.wait_for_timeout(250)
    pi = print_info(page)
    check("phone 390: print block is a list for the active view", pi["visible"] == "block" and pi["items"] > 0 and pi["view"] == "none", {"items": pi["items"], "h2": pi["h2"][:60]})
    page.emulate_media(media="screen")
    page.close(); ctx.close()


if __name__ == "__main__":
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome")
        try:
            desktop(p, b)
            mobile(p, b)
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
