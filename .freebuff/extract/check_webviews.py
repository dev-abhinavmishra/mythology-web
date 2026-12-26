"""Browser check for the two cast-web views: By type (organized) and Story order.

Runs at 1440 and 390, in 2D and 3D, for the full web (#web), and checks the
focused cast web (#cast=, #around=) and widening. Prints PASS/FAIL lines and
saves screenshots web-type-2d-<w>.png, web-type-3d-<w>.png,
web-story-2d-<w>.png and web-story-3d-<w>.png.
"""
import json
import pathlib
import sys
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "screenshots"
LOGS = []
FAILS = []
# counts come from the data files so the checks follow the data
_ENT = json.loads((ROOT / "final.json").read_text(encoding="utf-8"))["entries"]
NE = len(_ENT)
NMYTHE = sum(1 for e in _ENT if e["type"] == "myth")
NM = json.loads((ROOT / "myths.json").read_text(encoding="utf-8"))["meta"]["count"]


def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + ("" if cond else " | " + str(detail)[:300]))
    if not cond:
        FAILS.append(name)


def watch(page, tag):
    def on_console(msg):
        if msg.type == "error":
            LOGS.append((tag, "console: " + msg.text))
    page.on("console", on_console)
    page.on("pageerror", lambda e: LOGS.append((tag, "pageerror: " + str(e))))
    return lambda: [x for x in LOGS if x[0] == tag]


def dbg(page, expr):
    return page.evaluate("() => { const d = window.__mythDebug; return " + expr + "; }")


def overlap_count(rects, tol=0):
    n = 0
    for i in range(len(rects)):
        a = rects[i]
        for j in range(i + 1, len(rects)):
            b = rects[j]
            if a["x"] < b["x"] + b["w"] - tol and a["x"] + a["w"] > b["x"] + tol and a["y"] < b["y"] + b["h"] - tol and a["y"] + a["h"] > b["y"] + tol:
                n += 1
    return n


CLIP_JS = """() => {
  const bad = [];
  const els = document.querySelectorAll('body *');
  for (const el of els) {
    if (el.closest('[hidden]') || el.closest('.sr-only') || el.closest('canvas')) continue;
    if (el.closest('#glOverlay') || el.closest('#viewWeb') && el.closest('[hidden]')) continue;
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden') continue;
    const r = el.getBoundingClientRect();
    if (r.width === 0 || r.height === 0) continue;
    if (el.scrollWidth > el.clientWidth + 2 && cs.overflowX !== 'visible' && cs.overflowX !== 'auto' && cs.overflowX !== 'scroll' && el.children.length === 0) {
      bad.push('x:' + (el.className || el.tagName) + ':' + (el.textContent || '').trim().slice(0, 30));
    }
    if (el.scrollHeight > el.clientHeight + 2 && (cs.overflowY === 'hidden') && el.children.length === 0) {
      bad.push('y:' + (el.className || el.tagName) + ':' + (el.textContent || '').trim().slice(0, 30));
    }
  }
  return bad.slice(0, 10);
}"""

BBOX_JS = """(byStation) => {
  const d = window.__mythDebug;
  const groups = {};
  for (const e of FINAL.entries) {
    const p = d.project(e.key);
    if (!p) continue;
    if (p.z !== undefined && p.z < 0) continue;
    const g = byStation ? d.storyOf(e.key) : e.type;
    if (g === null) continue;
    const k = String(g);
    if (!groups[k]) groups[k] = { x0: 1e9, y0: 1e9, x1: -1e9, y1: -1e9, n: 0 };
    const b = groups[k];
    b.x0 = Math.min(b.x0, p.x); b.y0 = Math.min(b.y0, p.y);
    b.x1 = Math.max(b.x1, p.x); b.y1 = Math.max(b.y1, p.y); b.n++;
  }
  return Object.keys(groups).map(k => {
    const b = groups[k];
    return { k: k, x: b.x0, y: b.y0, w: b.x1 - b.x0, h: b.y1 - b.y0, n: b.n };
  });
}"""

EXPECTED_STORY_JS = """() => {
  const md = window.MYTHS, myths = md.myths, meta = md.meta;
  const by = new Set(FINAL.entries.map(e => e.key));
  const seen = new Set(), exp = {}, stations = [];
  const re = /\\[\\[([^\\[\\]|]+)(?:\\|[^\\[\\]]*)?\\]\\]/g;
  for (const cy of meta.cycles) {
    for (const mk of cy.myths) {
      const m = myths[mk];
      if (!m) continue;
      const ks = [];
      const add = k => { if (typeof k === 'string' && by.has(k) && ks.indexOf(k) === -1) ks.push(k); };
      for (const s of m.sections || []) {
        let mt; re.lastIndex = 0;
        while ((mt = re.exec(s.text || ''))) add(mt[1]);
      }
      for (const c of m.cast || []) add(c[0]);
      for (const k of m.lead || []) add(k);
      for (const k of m.places || []) add(k);
      for (const t of m.terms || []) add(t && t[0]);
      let fresh = 0;
      for (const k of ks) { if (!seen.has(k)) { seen.add(k); exp[k] = stations.length; fresh++; } }
      stations.push({ key: mk, fresh: fresh });
    }
  }
  const rest = FINAL.entries.filter(e => !seen.has(e.key)).map(e => e.key);
  return { exp: exp, stations: stations, rest: rest };
}"""


DOTS_JS = """() => {
  const d = window.__mythDebug;
  const el = document.getElementById('gl');
  const box = (el.offsetParent !== null && getComputedStyle(el).display !== 'none') ? el : document.getElementById('stage');
  const b = box.getBoundingClientRect();
  const labels = new Set(d.labels());
  let rmin = 1e9, rmax = 0;
  const named = [], all = [];
  for (const e of FINAL.entries) {
    const p = d.project(e.key);
    if (!p || !(p.r > 0)) continue;
    if (p.z !== 0 && p.z < 5) continue;
    if (p.x < 0 || p.y < 0 || p.x > b.width || p.y > b.height) continue;
    if (p.r < rmin) rmin = p.r;
    if (p.r > rmax) rmax = p.r;
    all.push({ x: p.x, y: p.y, r: p.r });
    if (labels.has(e.key)) named.push({ x: p.x, y: p.y, r: p.r });
  }
  return { rmin: rmin, rmax: rmax, named: named, all: all };
}"""


def label_dot_hits(rects, dots, pad=0.5):
    n = 0
    for a in rects:
        for p in dots:
            cx = min(max(p["x"], a["x"]), a["x"] + a["w"])
            cy = min(max(p["y"], a["y"]), a["y"] + a["h"])
            dx, dy = p["x"] - cx, p["y"] - cy
            if dx * dx + dy * dy < (p["r"] + pad) ** 2:
                n += 1
    return n


def canvas_rect(page):
    return page.evaluate("""() => {
      const gl = document.getElementById('gl'), st = document.getElementById('stage');
      const el = (gl.offsetParent !== null && getComputedStyle(gl).display !== 'none') ? gl : st;
      const r = el.getBoundingClientRect();
      return { w: Math.round(r.width), h: Math.round(r.height) };
    }""")


def view_checks(page, tag, view, mode, width, label):
    """Label, overlap, clipping and separation checks for one view and mode."""
    arrange = dbg(page, "d.arrange()")
    check(f"{label}: {view} {mode} is the active layout", arrange == view, arrange)
    box = canvas_rect(page)
    labels = dbg(page, "d.labels()")
    rects = dbg(page, "d.labelRects()")
    perf = page.evaluate("() => window.__mythPerf")
    ov = overlap_count(rects)
    inside = all(r["x"] >= -1 and r["y"] >= 45 and r["x"] + r["w"] <= box["w"] + 1 and r["y"] + r["h"] <= box["h"] + 1 for r in rects)
    check(f"{label}: {view} {mode} labels major names only at fit", (6 if width >= 800 else 5) <= len(labels) <= 16 and "zeus" in labels and "herakles" in labels, labels)
    check(f"{label}: {view} {mode} labels do not overlap", ov == 0 and len(rects) == len(labels), {"overlaps": ov, "labels": len(labels), "rects": len(rects)})
    check(f"{label}: {view} {mode} labels stay inside the map", inside, rects[:2])
    dots = page.evaluate(DOTS_JS)
    named_hits = label_dot_hits(rects, dots["named"])
    check(f"{label}: {view} {mode} labels do not cover the named dots", named_hits == 0, {"hits": named_hits, "labels": len(labels)})
    check(f"{label}: {view} {mode} dot size follows importance at fit (largest / smallest)", dots["rmax"] / max(dots["rmin"], 0.01) >= 6.0, {"min": round(dots["rmin"], 2), "max": round(dots["rmax"], 2)})
    print(f"  dots {label} {view} {mode}: {dots['rmin']:.2f} .. {dots['rmax']:.2f} px")
    stations = view == "story"
    boxes = page.evaluate(BBOX_JS, stations)
    sep_ov = overlap_count(boxes, tol=4)
    n_groups = len(boxes)
    exp_groups = NM + 1 if stations else 6
    check(f"{label}: {view} {mode} groups keep their own space", n_groups >= exp_groups - 15 and sep_ov == 0, {"groups": n_groups, "overlaps": sep_ov})
    check(f"{label}: {view} {mode} draws through the WebGL layer when 3D", (perf["mode"] == "3d") == (mode == "3d"), perf["mode"])
    print(f"  perf {label} {view} {mode}: draws={perf['draws']} lastDrawMs={perf['lastDrawMs']} labels={perf['lastLabels']} arrangeMs={perf['arrangeMs']} zoom={round(dbg(page, 'd.zoomRatio()'), 2)}")
    return labels, rects, perf


def zoom_sweep(page, tag, view, mode, width, label):
    """Zoom in and out: labels never overlap each other or cover a named dot, and stay visible when zoomed out."""
    def grab():
        rects = dbg(page, "d.labelRects()")
        labels = dbg(page, "d.labels()")
        dots = page.evaluate(DOTS_JS)
        return labels, overlap_count(rects), label_dot_hits(rects, dots["named"])
    steps = [grab()]
    for _ in range(4):
        page.click("#zoomIn"); page.wait_for_timeout(150)
        steps.append(grab())
    for _ in range(8):
        page.click("#zoomOut"); page.wait_for_timeout(150)
        steps.append(grab())
    page.click("#fitBtn"); page.wait_for_timeout(350)
    worst_ov = max(s[1] for s in steps)
    worst_dot = max(s[2] for s in steps)
    check(f"{label}: {view} {mode} labels never overlap each other at any zoom step ({len(steps)} steps)", worst_ov == 0, {"overlaps": worst_ov, "counts": [len(s[0]) for s in steps]})
    check(f"{label}: {view} {mode} labels never cover a named dot at any zoom step", worst_dot == 0, {"hits": worst_dot})
    out = steps[12]
    check(f"{label}: {view} {mode} labels stay visible when zoomed out", len(out[0]) >= 5 and "zeus" in out[0] and "herakles" in out[0], out[0])


SEL_JS = """() => {
  const d = window.__mythDebug;
  const sel = d.sel();
  const allowed = new Set([sel]);
  for (const n of (MYTH.NB.get(sel) || [])) allowed.add(n.key);
  const labels = d.labels();
  return { sel: sel, labels: labels, allowed: Array.from(allowed), extra: labels.filter(k => !allowed.has(k)), rects: d.labelRects() };
}"""


def selection_checks(page, tag, view, mode, width, label):
    """While a node is selected, only it and its direct connections may show names."""
    before = dbg(page, "d.labels()")
    page.evaluate("() => window.__mythDebug.select('zeus', false)")
    page.wait_for_timeout(550)
    box = canvas_rect(page)
    s = page.evaluate(SEL_JS)
    inside = all(r["x"] >= -1 and r["y"] >= 45 and r["x"] + r["w"] <= box["w"] + 1 and r["y"] + r["h"] <= box["h"] + 1 for r in s["rects"])
    check(f"{label}: {view} {mode} selection shows only the selected node and its connections", s["sel"] == "zeus" and not s["extra"] and "zeus" in s["labels"] and 2 <= len(s["labels"]) <= len(s["allowed"]), {"labels": len(s["labels"]), "allowed": len(s["allowed"]), "extra": s["extra"][:6]})
    check(f"{label}: {view} {mode} selection labels do not overlap and stay inside the map", overlap_count(s["rects"]) == 0 and inside, {"overlaps": overlap_count(s["rects"]), "labels": len(s["labels"])})
    page.screenshot(path=str(OUT / f"web-{view}-{mode}-sel-{width}.png"))
    page.evaluate("() => window.__mythDebug.select(null, false)")
    page.wait_for_timeout(550)
    after = dbg(page, "d.labels()")
    check(f"{label}: {view} {mode} clearing the selection restores the importance labels", after == before and len(after) >= 5 and "zeus" in after, {"before": len(before), "after": len(after)})


def run(width, label, p):
    mobile = width < 800
    tag = f"{label}-{width}"
    b = p.chromium.launch(channel="chrome")
    ctx = b.new_context(viewport={"width": width, "height": 900 if not mobile else 844},
                        device_scale_factor=2 if mobile else 1, is_mobile=mobile, has_touch=mobile)
    page = ctx.new_page()
    logs = watch(page, tag)
    url = (ROOT / "index.html").as_uri()
    page.goto(url + "#web")
    page.wait_for_timeout(1100)

    # ---------- organized view: default for the full web ----------
    check(f"{label}: full web opens in the By type view", dbg(page, "d.arrange()") == "type", dbg(page, "d.arrange()"))
    check(f"{label}: By type is the pressed switch button", page.get_attribute("#arrangeType", "aria-pressed") == "true" and page.get_attribute("#arrangeStory", "aria-pressed") == "false")
    check(f"{label}: layout switch is visible on the full web", page.locator("#arrangeSwitch").is_visible())
    zs = dbg(page, "d.zones()")
    types = [z["type"] for z in zs if z["kind"] == "type"]
    exp_types = page.evaluate("() => Array.from(new Set(FINAL.entries.map(e => e.type)))")
    check(f"{label}: six type zones cover every type", len(zs) == 6 and all(z["kind"] == "type" for z in zs) and sorted(types) == sorted(exp_types) and sum(z["count"] for z in zs) == NE, zs)
    ls = dbg(page, "d.layoutSize()")
    check(f"{label}: By type layout has six zone cells", ls["cur"] == "type" and ls["LW"] == 4200 and ls["LH"] == 2160, ls)
    if mobile:
        hs = page.evaluate("""() => { const h = s => { const el = document.querySelector(s); return el ? Math.round(el.getBoundingClientRect().height) : null; };
            return { arrangeType: h('#arrangeType'), arrangeStory: h('#arrangeStory'), type: h('#arrangeType') }; }""")
        check(f"{label}: layout switch tap targets are at least 44 px", all(v is not None and v >= 44 for v in hs.values()), hs)

    view_checks(page, tag, "type", "2d", width, label)
    zoom_sweep(page, tag, "type", "2d", width, label)
    selection_checks(page, tag, "type", "2d", width, label)
    check(f"{label}: type view 2D has no clipped text", not page.evaluate(CLIP_JS), page.evaluate(CLIP_JS))
    check(f"{label}: type view 2D has no horizontal page scroll", page.evaluate("() => document.documentElement.scrollWidth <= window.innerWidth + 1"))
    page.locator("#stageWrap").scroll_into_view_if_needed(); page.wait_for_timeout(350)
    page.screenshot(path=str(OUT / f"web-type-2d-{width}.png"))

    # zoom in: more labels appear, still no overlap
    for _ in range(3):
        page.click("#zoomIn"); page.wait_for_timeout(140)
    page.wait_for_timeout(300)
    zlabels = dbg(page, "d.labels()")
    zrects = dbg(page, "d.labelRects()")
    check(f"{label}: type view 2D zoom shows more names and still no overlap", len(zlabels) > 12 and overlap_count(zrects) == 0, {"labels": len(zlabels), "overlaps": overlap_count(zrects)})
    page.click("#fitBtn"); page.wait_for_timeout(350)

    # 3D in By type
    page.click("#mode3d"); page.wait_for_timeout(1000)
    view_checks(page, tag, "type", "3d", width, label)
    zoom_sweep(page, tag, "type", "3d", width, label)
    selection_checks(page, tag, "type", "3d", width, label)
    check(f"{label}: type view 3D has no console errors", not logs(), logs()[:2])
    page.locator("#gl").scroll_into_view_if_needed(); page.wait_for_timeout(400)
    page.screenshot(path=str(OUT / f"web-type-3d-{width}.png"))

    # ---------- story order view, switched while in 3D ----------
    page.click("#arrangeStory"); page.wait_for_timeout(1000)
    check(f"{label}: switch to Story order works from 3D", dbg(page, "d.arrange()") == "story" and page.get_attribute("#arrangeStory", "aria-pressed") == "true" and page.get_attribute("#arrangeType", "aria-pressed") == "false", dbg(page, "d.arrange()"))
    check(f"{label}: Story order choice is saved", page.evaluate("() => localStorage.getItem('myth-web-arrange-v1')") == "story")
    ls2 = dbg(page, "d.layoutSize()")
    check(f"{label}: Story order layout is wider than tall in rows", ls2["cur"] == "story" and ls2["LW"] == 7040 and ls2["LH"] > 3000, ls2)
    view_checks(page, tag, "story", "3d", width, label)
    zoom_sweep(page, tag, "story", "3d", width, label)
    selection_checks(page, tag, "story", "3d", width, label)
    check(f"{label}: story view 3D has no console errors", not logs(), logs()[:2])
    page.locator("#gl").scroll_into_view_if_needed(); page.wait_for_timeout(400)
    page.screenshot(path=str(OUT / f"web-story-3d-{width}.png"))

    page.click("#mode2d"); page.wait_for_timeout(800)
    view_checks(page, tag, "story", "2d", width, label)
    zoom_sweep(page, tag, "story", "2d", width, label)
    selection_checks(page, tag, "story", "2d", width, label)
    check(f"{label}: story view 2D has no clipped text", not page.evaluate(CLIP_JS), page.evaluate(CLIP_JS))
    check(f"{label}: story view 2D has no horizontal page scroll", page.evaluate("() => document.documentElement.scrollWidth <= window.innerWidth + 1"))
    page.locator("#stageWrap").scroll_into_view_if_needed(); page.wait_for_timeout(350)
    page.screenshot(path=str(OUT / f"web-story-2d-{width}.png"))

    # story order data: stations match first appearance across the myths in library order
    exp = page.evaluate(EXPECTED_STORY_JS)
    got = page.evaluate("""() => { const d = window.__mythDebug; const out = {};
        for (const e of FINAL.entries) out[e.key] = d.storyOf(e.key);
        return { map: out, count: d.storyCount(), rest: d.restKeys(), zones: d.zones() }; }""")
    mism = [k for k, v in exp["exp"].items() if got["map"].get(k) != v]
    rest_bad = [k for k in exp["rest"] if got["map"].get(k) != -1]
    check(f"{label}: story stations follow library order for all {NMYTHE} myth entries", got["count"] == NM and len(exp["exp"]) >= NMYTHE and not mism, {"stations": got["count"], "expected": len(exp["exp"]), "mismatch": mism[:5]})
    rest_zone = [z for z in got["zones"] if z["kind"] == "rest"]
    check(f"{label}: entries not in any myth sit in the last labelled band", len(rest_zone) == 1 and rest_zone[0]["name"] == "Not in any myth" and rest_zone[0]["count"] == len(exp["rest"]) == len(got["rest"]) and not rest_bad and got["zones"][-1]["kind"] == "rest" and len(got["zones"]) == NM + 1,
          {"rest": len(exp["rest"]), "zone": rest_zone[:1], "bad": rest_bad[:3]})
    mixed = page.evaluate("""() => { const d = window.__mythDebug; const st = {};
        for (const e of FINAL.entries) { const s = d.storyOf(e.key); if (s < 0) continue; (st[s] = st[s] || new Set()).add(e.type); }
        let n = 0; for (const k in st) if (st[k].size > 1) n++; return n; }""")
    check(f"{label}: story stations mix types together (no grouping)", mixed >= 20, mixed)
    first_station = page.evaluate("""() => { const d = window.__mythDebug;
        const keys = FINAL.entries.filter(e => d.storyOf(e.key) === 0).map(e => e.key);
        return { keys: keys, zeus: d.storyOf('zeus'), chaos: d.storyOf('chaos'), titanomachy: d.storyOf('titanomachy'), aeneas: d.storyOf('aeneas'), romulus: d.storyOf('romulus') }; }""")
    check(f"{label}: the first station is the first myth (creation from Chaos)", first_station["chaos"] == 0 and first_station["zeus"] == 2 and first_station["titanomachy"] == 20 and first_station["romulus"] == 131 and first_station["aeneas"] > first_station["zeus"], first_station)

    # zoom in on the story view: station names appear, no label overlap, station bands stay separate
    for _ in range(4):
        page.click("#zoomIn"); page.wait_for_timeout(140)
    page.wait_for_timeout(350)
    zr = dbg(page, "d.zoomRatio()")
    zlabels = dbg(page, "d.labels()")
    zrects = dbg(page, "d.labelRects()")
    st_boxes = page.evaluate(BBOX_JS, True)
    check(f"{label}: story view zoom shows more names with no overlap", zr > 2.2 and len(zlabels) >= 12 and overlap_count(zrects) == 0, {"zoom": round(zr, 2), "labels": len(zlabels), "overlaps": overlap_count(zrects)})
    page.locator("#stageWrap").scroll_into_view_if_needed(); page.wait_for_timeout(300)
    page.screenshot(path=str(OUT / f"web-story-2d-zoom-{width}.png"))
    page.click("#fitBtn"); page.wait_for_timeout(350)

    # ---------- pin trail survives layout and mode switches ----------
    page.evaluate("() => { const d = window.__mythDebug; if (d.pins().length) d.pins().slice().forEach(k => d.pin(k)); d.pin('zeus'); d.pin('herakles'); d.pin('athena'); }")
    page.wait_for_timeout(400)
    pins0 = dbg(page, "d.pins()")
    check(f"{label}: three pins set in story 2D", pins0 == ["zeus", "herakles", "athena"], pins0)
    check(f"{label}: pinned names are labelled in story 2D", all(k in dbg(page, "d.labels()") for k in ("zeus", "herakles", "athena")))
    page.click("#arrangeType"); page.wait_for_timeout(900)
    check(f"{label}: trail survives a switch to By type", dbg(page, "d.pins()") == pins0 and dbg(page, "d.arrange()") == "type" and page.locator("#trailList .trail-item").count() == 3, dbg(page, "d.pins()"))
    check(f"{label}: pinned names are labelled in By type 2D", all(k in dbg(page, "d.labels()") for k in ("zeus", "herakles", "athena")))
    page.click("#mode3d"); page.wait_for_timeout(900)
    check(f"{label}: trail survives a switch to 3D in By type", dbg(page, "d.pins()") == pins0 and dbg(page, "d.mode()") == "3d" and page.locator("#trailList .trail-item").count() == 3)
    page.click("#arrangeStory"); page.wait_for_timeout(900)
    check(f"{label}: trail survives a switch to Story order in 3D", dbg(page, "d.pins()") == pins0 and dbg(page, "d.arrange()") == "story" and page.locator("#trailList .trail-item").count() == 3 and page.locator("#trailList .trail-step").count() == 2, dbg(page, "d.pins()"))
    page.click("#mode2d"); page.wait_for_timeout(700)

    # ---------- choice and pins are remembered after reload ----------
    page.reload(); page.wait_for_timeout(1100)
    check(f"{label}: Story order is remembered after reload", dbg(page, "d.arrange()") == "story" and page.get_attribute("#arrangeStory", "aria-pressed") == "true", dbg(page, "d.arrange()"))
    check(f"{label}: pins are remembered after reload", dbg(page, "d.pins()") == pins0, dbg(page, "d.pins()"))
    page.click("#arrangeType"); page.wait_for_timeout(900)
    page.reload(); page.wait_for_timeout(1100)
    check(f"{label}: By type is remembered after reload", dbg(page, "d.arrange()") == "type" and page.get_attribute("#arrangeType", "aria-pressed") == "true", dbg(page, "d.arrange()"))

    # ---------- focused cast web keeps its own arrangement; switch returns on widen ----------
    page.goto(url + "#cast=judgment-of-paris"); page.wait_for_timeout(1100)
    check(f"{label}: focused cast web keeps the cast arrangement", dbg(page, "d.arrange()") == "cast" and (dbg(page, "d.focusSize()") or 0) >= 3, [dbg(page, "d.arrange()"), dbg(page, "d.focusSize()")])
    check(f"{label}: layout switch is hidden while focused", page.locator("#arrangeSwitch").is_hidden())
    page.click("#focusWiden"); page.wait_for_timeout(900)
    check(f"{label}: widen brings back the full web and the layout switch", dbg(page, "d.arrange()") == "type" and page.locator("#arrangeSwitch").is_visible() and page.locator("#arrangeType").is_visible(), dbg(page, "d.arrange()"))
    page.click("#arrangeStory"); page.wait_for_timeout(900)
    page.goto(url + "#around=athena"); page.wait_for_timeout(1100)
    check(f"{label}: figure-focused web (#around=) keeps the cast arrangement", dbg(page, "d.arrange()") == "cast" and page.locator("#arrangeSwitch").is_hidden(), dbg(page, "d.arrange()"))
    page.click("#focusWiden"); page.wait_for_timeout(900)
    check(f"{label}: widening from a figure returns to the saved Story order view", dbg(page, "d.arrange()") == "story" and page.get_attribute("#arrangeStory", "aria-pressed") == "true", dbg(page, "d.arrange()"))

    # cleanup: reset saved view and pins for later checks
    page.click("#arrangeType"); page.wait_for_timeout(700)
    page.evaluate("() => { const d = window.__mythDebug; d.pins().slice().forEach(k => d.pin(k)); }")
    page.wait_for_timeout(300)
    check(f"{label}: no console errors in the whole run", not logs(), logs()[:3])
    b.close()


def main():
    OUT.mkdir(exist_ok=True)
    with sync_playwright() as p:
        run(1440, "desktop", p)
        run(390, "phone", p)
    print("console log entries:", len(LOGS))
    for x in LOGS[:10]:
        print("  LOG", x)
    print(f"checks: {len(FAILS)} failed")
    print("RESULT:", "PASS" if not FAILS and not LOGS else "FAIL")
    return 0 if not FAILS and not LOGS else 1


if __name__ == "__main__":
    sys.exit(main())
