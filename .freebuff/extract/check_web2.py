"""Round 2 browser checks for index.html: 2D/3D, importance, labels, pins, trail, print, phone 390."""
import json
import pathlib
import sys
import tempfile
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = pathlib.Path(tempfile.gettempdir()) / "myth_smoke"
OUT.mkdir(exist_ok=True)
LOGS = []
FAILS = []


def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + ((" | " + str(detail)) if detail != "" else ""))
    if not cond:
        FAILS.append(name)


def watch(page, tag):
    page.on("console", lambda m: LOGS.append((tag, "console." + m.type, m.text)) if m.type == "error" else None)
    page.on("pageerror", lambda e: LOGS.append((tag, "pageerror", str(e))))


def debug(page, expr):
    return page.evaluate("() => { const d = window.__mythDebug; return " + expr + "; }")


def pick_isolated(page):
    """Find a visible node in the middle of the view with no close neighbour."""
    return page.evaluate("""() => {
      const d = window.__mythDebug;
      const rect = (document.getElementById('gl').offsetParent !== null ? document.getElementById('gl') : document.getElementById('stage')).getBoundingClientRect();
      const cands = FINAL.entries.filter(e => e.rank <= 60).map(e => ({ key: e.key, title: MYTH.dispName(e), p: d.project(e.key) }));
      const ok = [];
      for (const c of cands) {
        if (!c.p || c.p.x < 60 || c.p.y < 90 || c.p.x > rect.width - 60 || c.p.y > rect.height - 60) continue;
        if (c.p.z !== undefined && c.p.z < 0) continue;
        let min = 1e9;
        for (const o of cands) { if (o === c || !o.p) continue; const dd = Math.hypot(o.p.x - c.p.x, o.p.y - c.p.y); if (dd < min) min = dd; }
        if (min > 26) ok.push({ key: c.key, title: c.title, x: c.p.x, y: c.p.y, clear: min });
      }
      ok.sort((a, b) => b.clear - a.clear);
      return ok.slice(0, 3);
    }""")


import json as _json
_ENT = _json.loads((ROOT / "final.json").read_text(encoding="utf-8"))["entries"]
NE = len(_ENT)
NL = _json.loads((ROOT / "links.json").read_text(encoding="utf-8"))["stats"]["totalLinks"]
NPH_TROJAN = sum(1 for e in _ENT if e["phase"] == "trojan")


def desktop(p, b):
    ctx = b.new_context(viewport={"width": 1440, "height": 900})
    page = ctx.new_page(); watch(page, "web")
    page.goto((ROOT / "index.html").as_uri() + "#web"); page.wait_for_timeout(900)

    # --- load, stats, performance hooks ---
    stat = page.inner_text("#statVis")
    check(f"web loads with {NE} entries / {NL} links", str(NE) in stat and str(NL) in stat, stat)
    perf = page.evaluate("() => window.__mythPerf")
    check("perf hook reports startup and draw time", perf and perf["initMs"] > 0 and perf["draws"] > 0 and perf["drawMsSum"] > 0, perf)
    check("no external URLs in page", "http://" not in (ROOT / "index.html").read_text(encoding="utf-8").replace("%3A%2F%2F", "") and "https://" not in (ROOT / "index.html").read_text(encoding="utf-8"))

    # --- importance sizing ---
    zr = debug(page, "d.zoomRatio()")
    pz = debug(page, "d.project('zeus')"); ph = debug(page, "d.project('herakles')"); po = debug(page, "d.project('odysseus')")
    pa = debug(page, "d.project('achilles')"); pat = debug(page, "d.project('athena')")
    minor_key = page.evaluate("() => { const s = FINAL.entries.slice().sort((a, b) => b.rank - a.rank); return s[0].key + '|' + s[0].title; }")
    mk, mtitle = minor_key.split("|")
    pm = debug(page, "d.project(" + json.dumps(mk) + ")")
    check("2D at full zoom out (zoom ratio ~1)", 0.95 <= zr <= 1.06, round(zr, 3))
    check("Zeus, Heracles, Odysseus, Achilles, Athena are all clearly bigger than a minor entry",
          all(x["r"] > pm["r"] * 2.2 for x in [pz, ph, po, pa, pat]), {"zeus": round(pz["r"], 1), "minor": round(pm["r"], 1), "minorKey": mk})
    check("Zeus and Heracles are the two largest of the five", pz["r"] >= max(po["r"], pa["r"], pat["r"]) and ph["r"] >= max(po["r"], pa["r"], pat["r"]), {"zeus": round(pz["r"], 2), "herakles": round(ph["r"], 2)})

    # --- labels by importance at full zoom out ---
    labels = debug(page, "d.labels()")
    check("full zoom out shows a limited major-name label set (<= 16)", 6 <= len(labels) <= 16, len(labels))
    check("major names are labelled at full zoom out", all(k in labels for k in ["zeus", "herakles", "athena"]), labels[:14])
    check("minor figure's label is hidden at full zoom out", mk not in labels and mtitle not in labels, mtitle)
    page.screenshot(path=str(OUT / "r2-web-1-2d-fit.png"))

    # --- zoom in: more labels appear ---
    for _ in range(4):
        page.click("#zoomIn"); page.wait_for_timeout(120)
    page.wait_for_timeout(300)
    zr2 = debug(page, "d.zoomRatio()")
    labels2 = debug(page, "d.labels()")
    check("zooming in raises zoom ratio and label budget", zr2 > 2.0 and len(labels2) > len(labels), {"ratio": round(zr2, 2), "labels": len(labels2)})
    page.screenshot(path=str(OUT / "r2-web-2-2d-zoom.png"))
    page.click("#fitBtn"); page.wait_for_timeout(300)

    # --- 2D drag pan ---
    page.locator("#stage").scroll_into_view_if_needed(); page.wait_for_timeout(200)
    before = debug(page, "d.project('zeus')")
    box = page.locator("#stage").bounding_box()
    cx, cy = box["x"] + box["width"] / 2, box["y"] + box["height"] / 2
    page.mouse.move(cx, cy); page.mouse.down(); page.mouse.move(cx + 120, cy + 60, steps=6); page.mouse.up(); page.wait_for_timeout(250)
    after = debug(page, "d.project('zeus')")
    check("2D drag pans the map", abs(after["x"] - before["x"]) > 40 or abs(after["y"] - before["y"]) > 20,
          {"dx": round(after["x"] - before["x"], 1), "dy": round(after["y"] - before["y"], 1)})
    page.click("#fitBtn"); page.wait_for_timeout(250)

    # --- 2D wheel zoom + search ---
    page.locator("#stage").scroll_into_view_if_needed(); page.wait_for_timeout(200)
    box = page.locator("#stage").bounding_box()
    page.mouse.move(box["x"] + box["width"] / 2, box["y"] + box["height"] / 2); page.mouse.wheel(0, -240); page.wait_for_timeout(350)
    check("wheel zooms in 2D", debug(page, "d.zoomRatio()") > 1.1, page.inner_text("#zoomLevel"))
    page.click("#fitBtn"); page.wait_for_timeout(250)

    page.fill("#q", "zeus"); page.wait_for_timeout(300); page.keyboard.press("Enter"); page.wait_for_timeout(600)
    check("2D search opens Zeus", page.inner_text("#detail h2") == "Zeus (Jupiter)", page.inner_text("#detail h2"))
    dbook = page.locator("#detail .book-detail")
    check("web entry panel shows book detail with chapter and page", dbook.count() == 1 and dbook.locator(".bd-para").count() >= 1 and "Morford and Lenardon, Classical Mythology, 7th ed., ch." in dbook.inner_text(), dbook.inner_text()[:160].replace("\n", " ") if dbook.count() else "none")
    zsel = debug(page, "d.zoomRatio()")
    check("search zooms in and selects", debug(page, "d.sel()") == "zeus" and zsel > 1.2, round(zsel, 2))

    # --- 3D switch keeps state ---
    page.click("#mode3d"); page.wait_for_timeout(800)
    check("3D toggle switches mode", debug(page, "d.mode()") == "3d" and page.evaluate("document.body.classList.contains('mode-3d')"))
    check("3D keeps the selection", debug(page, "d.sel()") == "zeus" and page.inner_text("#detail h2") == "Zeus (Jupiter)")
    perf3 = page.evaluate("() => window.__mythPerf")
    check("3D draws through WebGL with labels", perf3["mode"] == "3d" and perf3["draws"] > perf["draws"], {"draws": perf3["draws"], "lastDrawMs": perf3["lastDrawMs"]})
    gl_info = page.evaluate("""() => { const gl = document.getElementById('gl'); const r = gl.getBoundingClientRect();
        const px = new Uint8Array(4 * 64); const c = gl.getContext ? null : null; return { w: Math.round(r.width), h: Math.round(r.height), cw: gl.width, ch: gl.height }; }""")
    check("3D canvas has size", gl_info["w"] > 400 and gl_info["h"] > 300, gl_info)
    labels3 = debug(page, "d.labels()")
    check("3D shows labels", len(labels3) > 0 and "zeus" in labels3, labels3[:10])
    zr3 = debug(page, "d.zoomRatio()")
    check("3D keeps the zoom ratio from 2D", abs(zr3 - zsel) < 0.35, {"2d": round(zsel, 2), "3d": round(zr3, 2)})
    page.screenshot(path=str(OUT / "r2-web-3-3d-selected.png"))

    debug(page, "d.select(null, false)"); page.wait_for_timeout(300)  # clear the selection so the normal importance labels return
    page.click("#resetCam"); page.wait_for_timeout(600)
    zr3fit = debug(page, "d.zoomRatio()")
    check("3D reset view returns to fit", 0.95 <= zr3fit <= 1.08, round(zr3fit, 3))
    pz3 = debug(page, "d.project('zeus')"); pm3 = debug(page, "d.project(" + json.dumps(mk) + ")")
    check("3D keeps importance sizing", pz3["r"] > pm3["r"] * 1.8, {"zeus": round(pz3["r"], 1), "minor": round(pm3["r"], 1)})
    labels3f = debug(page, "d.labels()")
    check("3D at fit hides the minor label and labels majors", mk not in labels3f and "zeus" in labels3f and len(labels3f) <= 16, len(labels3f))
    page.screenshot(path=str(OUT / "r2-web-4-3d-fit.png"))

    # --- 3D orbit + pan + zoom ---
    page.locator("#gl").scroll_into_view_if_needed(); page.wait_for_timeout(200)
    b0 = debug(page, "d.project('athena')")
    gbox = page.locator("#gl").bounding_box()
    gx, gy = gbox["x"] + gbox["width"] / 2, gbox["y"] + gbox["height"] / 2
    page.keyboard.down("Shift"); page.mouse.move(gx, gy); page.mouse.down(); page.mouse.move(gx + 110, gy + 20, steps=6); page.mouse.up(); page.keyboard.up("Shift")
    page.wait_for_timeout(300)
    b1 = debug(page, "d.project('athena')")
    check("3D Shift+drag orbits the camera", abs(b1["x"] - b0["x"]) > 15 or abs(b1["y"] - b0["y"]) > 6, {"dx": round(b1["x"] - b0["x"], 1), "dy": round(b1["y"] - b0["y"], 1)})
    page.keyboard.down("Shift"); page.mouse.move(gx, gy); page.mouse.down(); page.mouse.move(gx - 110, gy - 20, steps=6); page.mouse.up(); page.keyboard.up("Shift"); page.wait_for_timeout(200)
    page.mouse.move(gx, gy); page.mouse.down(); page.mouse.move(gx + 90, gy + 40, steps=5); page.mouse.up(); page.wait_for_timeout(250)
    page.click("#resetCam"); page.wait_for_timeout(500)
    page.locator("#gl").scroll_into_view_if_needed(); page.wait_for_timeout(200)
    gbox = page.locator("#gl").bounding_box()
    page.mouse.move(gbox["x"] + gbox["width"] / 2, gbox["y"] + gbox["height"] / 2); page.mouse.wheel(0, -240); page.wait_for_timeout(350)
    check("3D wheel zooms in", debug(page, "d.zoomRatio()") > 1.1, page.inner_text("#zoomLevel"))
    page.click("#resetCam"); page.wait_for_timeout(500)

    # --- 3D click a node opens its detail ---
    page.click("#resetCam"); page.wait_for_timeout(500)
    page.locator("#gl").scroll_into_view_if_needed(); page.wait_for_timeout(200)
    gbox = page.locator("#gl").bounding_box()
    cand = pick_isolated(page)
    clicked = False; got = ""; wanted = ""
    for c in (cand or []):  # the clicked point must open exactly that node, not just any node
        page.mouse.click(gbox["x"] + c["x"], gbox["y"] + c["y"]); page.wait_for_timeout(500)
        got = page.inner_text("#detail h2"); wanted = c["title"]
        clicked = got == wanted and debug(page, "d.sel()") == c["key"]
        if clicked:
            break
    check("3D click opens that exact node's detail", clicked, {"wanted": wanted, "got": got, "tried": len(cand or [])})
    if not clicked:
        print("  candidates:", cand)
    page.screenshot(path=str(OUT / "r2-web-5-3d-click.png"))

    # --- 3D search and filters ---
    page.fill("#q", "odysseus"); page.wait_for_timeout(300); page.keyboard.press("Enter"); page.wait_for_timeout(600)
    check("3D search opens Odysseus", page.inner_text("#detail h2") == "Odysseus (Ulysses)" and debug(page, "d.mode()") == "3d", page.inner_text("#detail h2"))
    page.click('#typeChips [data-type="monster"]'); page.wait_for_timeout(250)
    page.select_option("#phaseSel", "returns"); page.wait_for_timeout(350)
    stat3 = page.inner_text("#statVis")
    check("3D filters change the entry count", f"of {NE} entries" in stat3 and str(NE) not in stat3.split("Showing")[1].split("of")[0], stat3)
    page.select_option("#groupSel", "Phaeacians") if page.locator('#groupSel option[value="Phaeacians"]').count() else None
    page.wait_for_timeout(300)
    page.screenshot(path=str(OUT / "r2-web-6-3d-filtered.png"))
    page.click("#resetFilters"); page.wait_for_timeout(400)
    check("Reset filters restores all entries in 3D", f"Showing {NE} of {NE}" in page.inner_text("#statVis"), page.inner_text("#statVis"))

    # --- pins and trail ---
    page.fill("#q", "zeus"); page.wait_for_timeout(250); page.keyboard.press("Enter"); page.wait_for_timeout(500)
    check("detail has a Pin button", page.locator("#detail [data-pin]").count() == 1)
    page.click("#detail [data-pin]"); page.wait_for_timeout(350)
    check("pin adds Zeus to the trail in 3D", debug(page, "d.pins()") == ["zeus"] and page.inner_text("#trailCount") == "(1)", debug(page, "d.pins()"))
    check("pin button reflects pinned state", page.get_attribute("#detail [data-pin]", "aria-pressed") == "true")
    page.fill("#q", "athena"); page.wait_for_timeout(250); page.keyboard.press("Enter"); page.wait_for_timeout(500)
    page.click("#detail [data-pin]"); page.wait_for_timeout(350)
    pins3 = debug(page, "d.pins()")
    check("second pin joins the trail", pins3 == ["zeus", "athena"], pins3)
    step_txt = page.locator("#trailList .trail-step").first.inner_text() if page.locator("#trailList .trail-step").count() else ""
    check("link between pinned entries is listed", "linked:" in step_txt, step_txt)
    check("trail tray is open with two pins", page.locator("#trailList .trail-item").count() == 2 and not page.locator("#trailBody").is_hidden(), page.locator("#trailList .trail-item").count())
    page.screenshot(path=str(OUT / "r2-web-7-3d-trail.png"))

    # filters hide pinned entries: trail stays
    page.select_option("#phaseSel", "trojan"); page.wait_for_timeout(450)
    pins_f = debug(page, "d.pins()")
    labels_f = debug(page, "d.labels()")
    check("trail survives a filter that hides the pins", pins_f == ["zeus", "athena"] and page.locator("#trailList .trail-item").count() == 2, {"pins": pins_f, "visible": page.inner_text("#statVis")})
    check("hidden pins keep labels/markers", "zeus" in labels_f and "athena" in labels_f, [k for k in labels_f if k in ("zeus", "athena")])
    check("filtered pinned link still shown in tray", "linked:" in (page.locator("#trailList .trail-step").first.inner_text()))
    page.screenshot(path=str(OUT / "r2-web-8-3d-trail-filtered.png"))

    # switch to 2D with filter still on: pins, filter, labels survive
    page.click("#mode2d"); page.wait_for_timeout(600)
    check("2D switch keeps mode, filter and pins", debug(page, "d.mode()") == "2d" and debug(page, "d.pins()") == ["zeus", "athena"] and page.input_value("#phaseSel") == "trojan",
          {"mode": debug(page, "d.mode()"), "stat": page.inner_text("#statVis")})
    labels_f2 = debug(page, "d.labels()")
    check("2D filtered view still labels hidden pins", "zeus" in labels_f2 and "athena" in labels_f2, len(labels_f2))
    page.screenshot(path=str(OUT / "r2-web-9-2d-trail-filtered.png"))
    page.click("#resetFilters"); page.wait_for_timeout(400)
    check("reset restores the 2D view", f"Showing {NE}" in page.inner_text("#statVis"))

    # trail survives reload
    page.wait_for_timeout(200)
    page.reload(); page.wait_for_timeout(900)
    pins_r = debug(page, "d.pins()")
    check("trail survives a page reload", pins_r == ["zeus", "athena"], pins_r)
    check("trail tray reopens with saved pins", page.locator("#trailList .trail-item").count() == 2 and not page.locator("#trailBody").is_hidden())
    check("mode choice is remembered after reload", debug(page, "d.mode()") == "2d", debug(page, "d.mode()"))

    # reorder pins
    page.locator('#trailList [data-pinup="1"]').click(); page.wait_for_timeout(250)
    check("pin order can be changed", debug(page, "d.pins()") == ["athena", "zeus"], debug(page, "d.pins()"))

    # --- print: readable list of entries in view ---
    page.emulate_media(media="print"); page.wait_for_timeout(300)
    pinfo = page.evaluate("""() => { const pb = document.getElementById('printBlock');
        return { items: pb.querySelectorAll('li').length, text: pb.innerText,
                 visible: getComputedStyle(pb).display, canvas: getComputedStyle(document.querySelector('.explorer')).display,
                 toolbar: getComputedStyle(document.querySelector('.toolbar')).display, top: getComputedStyle(document.querySelector('.top')).display,
                 webgl: getComputedStyle(document.getElementById('gl')).display }; }""")
    check("print shows the list block and hides the app UI", pinfo["visible"] == "block" and pinfo["canvas"] == "none" and pinfo["toolbar"] == "none" and pinfo["top"] == "none" and pinfo["webgl"] == "none", pinfo)
    check("print lists every entry in view", pinfo["items"] == NE, pinfo["items"])
    check("printed list is readable text", "Zeus" in pinfo["text"] and "entries in view" in pinfo["text"] and "Sources:" in pinfo["text"], pinfo["text"][:120].replace("\n", " "))
    page.screenshot(path=str(OUT / "r2-web-10-print.png"), full_page=False)
    page.emulate_media(media="screen"); page.wait_for_timeout(200)
    page.select_option("#phaseSel", "trojan"); page.wait_for_timeout(400)
    page.emulate_media(media="print"); page.wait_for_timeout(250)
    items_f = page.evaluate("() => document.getElementById('printBlock').querySelectorAll('li').length")
    meta_f = page.evaluate("() => document.querySelector('#printBlock .print-meta').innerText")
    check("print follows the active filter (phase: Trojan War)", items_f == NPH_TROJAN and "phase: The Trojan War" in meta_f, {"items": items_f, "meta": meta_f[:100]})
    page.emulate_media(media="screen"); page.wait_for_timeout(200)

    # clear trail
    page.click("#trailClear"); page.wait_for_timeout(350)
    check("Clear trail removes all pins", debug(page, "d.pins()") == [] and page.inner_text("#trailCount") == "(0)" and page.locator("#trailList .trail-item").count() == 0)
    check("Clear trail button hides when empty", page.locator("#trailClear").is_hidden())
    page.reload(); page.wait_for_timeout(800)
    check("cleared trail stays cleared after reload", debug(page, "d.pins()") == [], debug(page, "d.pins()"))

    # deep link
    page.goto((ROOT / "index.html").as_uri() + "#e=herakles"); page.wait_for_timeout(1000)
    check("deep link #e=herakles opens Heracles", page.inner_text("#detail h2") == "Heracles (Hercules)" and debug(page, "d.sel()") == "herakles", page.inner_text("#detail h2"))
    page.close(); ctx.close()


def mobile(p, b):
    ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True)
    page = ctx.new_page(); watch(page, "web-mobile")
    page.goto((ROOT / "index.html").as_uri() + "#web"); page.wait_for_timeout(1000)
    sw = page.evaluate("[document.documentElement.scrollWidth, window.innerWidth]")
    check("phone 390: no horizontal overflow", sw[0] <= sw[1], sw)
    hs = page.evaluate("""() => { const h = s => { const el = document.querySelector(s); return el ? Math.round(el.getBoundingClientRect().height) : null; };
        return { mode2d: h('#mode2d'), mode3d: h('#mode3d'), trailToggle: h('#trailToggle'), zoomIn: h('#zoomIn'), fit: h('#fitBtn'), chip: h('#typeChips .chip') }; }""")
    check("phone 390: main tap targets are at least 44 px", all(v is not None and v >= 44 for v in hs.values()), hs)
    labels_m = debug(page, "d.labels()")
    check("phone 390: 2D fit shows major labels only", 6 <= len(labels_m) <= 16 and "zeus" in labels_m, len(labels_m))
    page.screenshot(path=str(OUT / "r2-m-1-web-2d.png"))

    page.tap("#mode3d"); page.wait_for_timeout(900)
    check("phone 390: 3D toggle works", debug(page, "d.mode()") == "3d", debug(page, "d.mode()"))
    labels_m3 = debug(page, "d.labels()"); perf_m = page.evaluate("() => window.__mythPerf")
    check("phone 390: 3D draws labels and frames", len(labels_m3) > 0 and perf_m["draws"] > 0 and perf_m["mode"] == "3d", {"labels": len(labels_m3), "lastDrawMs": perf_m["lastDrawMs"]})
    page.screenshot(path=str(OUT / "r2-m-2-web-3d.png"))

    page.fill("#q", "athena"); page.wait_for_timeout(300); page.keyboard.press("Enter"); page.wait_for_timeout(900)
    check("phone 390: 3D search opens the detail sheet", "open" in (page.get_attribute("#detail", "class") or "") and page.inner_text("#detail h2") == "Athena (Minerva)", page.inner_text("#detail h2"))
    page.screenshot(path=str(OUT / "r2-m-3-web-3d-detail.png"))
    page.tap("#detail [data-pin]"); page.wait_for_timeout(450)
    check("phone 390: pin from the detail sheet", debug(page, "d.pins()") == ["athena"], debug(page, "d.pins()"))
    page.tap("#detail [data-pin]"); page.wait_for_timeout(350)
    page.locator("#detail [data-close]").first.tap(); page.wait_for_timeout(400)
    check("phone 390: detail sheet closes", "open" not in (page.get_attribute("#detail", "class") or ""))
    page.tap("#mode2d"); page.wait_for_timeout(500)
    check("phone 390: back to 2D with fit labels", debug(page, "d.mode()") == "2d" and len(debug(page, "d.labels()")) > 0)

    # tap a node on the canvas: the detail sheet must stay open (2D, then 3D)
    def tap_node(mode):
        page.fill("#q", "herakles"); page.wait_for_timeout(300); page.keyboard.press("Enter"); page.wait_for_timeout(900)
        page.locator("#detail [data-close]").first.tap(); page.wait_for_timeout(600)
        page.locator("#stage" if mode == "2d" else "#gl").scroll_into_view_if_needed(); page.wait_for_timeout(450)
        pt = page.evaluate("""() => { const gl = document.getElementById('gl'), st = document.getElementById('stage');
            const el = (gl.offsetParent !== null) ? gl : st; const r = el.getBoundingClientRect();
            const p = window.__mythDebug.project('herakles');
            return { x: r.left + p.x, y: r.top + p.y, inView: p.x > 10 && p.y > 10 && r.top + p.y < innerHeight - 10 && r.left + p.x < innerWidth - 10 }; }""")
        page.touchscreen.tap(pt["x"], pt["y"]); page.wait_for_timeout(800)
        cls1 = page.get_attribute("#detail", "class") or ""; t1 = page.inner_text("#detail h2")
        page.wait_for_timeout(600)
        cls2 = page.get_attribute("#detail", "class") or ""
        ok = pt["inView"] and "open" in cls2 and t1 == "Heracles (Hercules)" and debug(page, "d.sel()") == "herakles" and not page.locator("#backdrop").is_hidden()
        return ok, {"pt": {k: round(v, 1) if isinstance(v, (int, float)) else v for k, v in pt.items()}, "title": t1, "cls": cls2, "sel": debug(page, "d.sel()")}
    ok2, info2 = tap_node("2d")
    check("phone 390: tap a node in 2D opens and keeps the detail sheet", ok2, info2)
    page.locator("#detail [data-close]").first.tap(); page.wait_for_timeout(500)
    page.tap("#mode3d"); page.wait_for_timeout(900)
    ok3, info3 = tap_node("3d")
    check("phone 390: tap a node in 3D opens and keeps the detail sheet", ok3 and debug(page, "d.mode()") == "3d", info3)
    page.locator("#detail [data-close]").first.tap(); page.wait_for_timeout(500)
    page.tap("#mode2d"); page.wait_for_timeout(600)

    sw2 = page.evaluate("[document.documentElement.scrollWidth, window.innerWidth]")
    check("phone 390: still no horizontal overflow after 3D", sw2[0] <= sw2[1], sw2)
    page.emulate_media(media="print"); page.wait_for_timeout(250)
    p_m = page.evaluate("() => ({ items: document.getElementById('printBlock').querySelectorAll('li').length, canvas: getComputedStyle(document.getElementById('gl')).display })")
    check("phone 390: print block is a list, not a canvas", p_m["items"] == NE and p_m["canvas"] == "none", p_m)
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
