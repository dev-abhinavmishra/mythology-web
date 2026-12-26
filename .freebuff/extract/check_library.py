"""Round 5 browser checks for the myth library page (index.html).

Views checked at 1440 and 390 wide: library (home), filters, search, myth reader,
figure page, cast web 2D and 3D (entered from a myth, focused, then widened),
study notes toggle (saved), pin trail, legacy #e= link, optional timeline link.
Also prints overlap, clipped-text and console-error checks and saves screenshots.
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
# counts come from the data files so the checks follow the data
NM = json.loads((ROOT / "myths.json").read_text(encoding="utf-8"))["meta"]
NE = len(json.loads((ROOT / "final.json").read_text(encoding="utf-8"))["entries"])
NCYC = len(NM["cycles"])
COUNT_LINE = f"{NM['count']} myths in {NCYC} cycles"


def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + ((" | " + str(detail)) if detail != "" else ""))
    if not cond:
        FAILS.append(name)


def watch(page, tag):
    page.on("console", lambda m: LOGS.append((tag, "console." + m.type, m.text)) if m.type == "error" else None)
    page.on("pageerror", lambda e: LOGS.append((tag, "pageerror", str(e))))


def debug(page, expr):
    return page.evaluate("() => { const d = window.__mythDebug; return " + expr + "; }")


def lib(page, expr):
    return page.evaluate("() => { const l = window.__mythLib; return " + expr + "; }")


def shot(page, name, full=False):
    page.screenshot(path=str(SHOTS / name), full_page=full)
    print("screenshot ->", "screenshots/" + name, (SHOTS / name).stat().st_size // 1024, "KB")


def page_logs(tag):
    return [x for x in LOGS if x[0] == tag]


def overlap_count(rects):
    n = 0
    for i in range(len(rects)):
        a = rects[i]
        for j in range(i + 1, len(rects)):
            b = rects[j]
            if a["x"] < b["x"] + b["w"] and a["x"] + a["w"] > b["x"] and a["y"] < b["y"] + b["h"] and a["y"] + a["h"] > b["y"]:
                n += 1
    return n


CLIP_JS = """() => {
  const bad = [];
  const els = document.querySelectorAll('body *');
  for (const el of els) {
    if (el.closest('[hidden]') || el.closest('.sr-only') || el.closest('canvas')) continue;
    if (el.closest('#glOverlay')) continue;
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
    if (el.scrollWidth > el.clientWidth + 2 && cs.overflowX === 'visible' && el.clientWidth > 0 && !el.closest('.chips') && !el.closest('.src-list') && el.children.length === 0 && r.width > 10) {
      bad.push('vx:' + (el.className || el.tagName) + ':' + (el.textContent || '').trim().slice(0, 30));
    }
  }
  return bad.slice(0, 12);
}"""


def clipped(page):
    return page.evaluate(CLIP_JS)


def run(width, label, p):
    tag = f"{label}-{width}"
    logs_before = len(LOGS)
    mobile = width < 800
    b = p.chromium.launch(channel="chrome")
    ctx = b.new_context(viewport={"width": width, "height": 900 if not mobile else 844},
                        device_scale_factor=1, is_mobile=mobile, has_touch=mobile)
    page = ctx.new_page()
    watch(page, tag)
    url = (ROOT / "index.html").as_uri()
    page.goto(url)
    page.wait_for_timeout(900)

    # --- library home ---
    check(f"{label}: library is the home view", lib(page, "l.state().view") == "lib", lib(page, "l.state().view"))
    cards = page.locator(".myth-card").count()
    check(f"{label}: all {NM['count']} myth cards show", cards == NM["count"], cards)
    check(f"{label}: 15 cycle blocks show", page.locator(".cycle-block").count() == 15, page.locator(".cycle-block").count())
    check(f"{label}: library count line", COUNT_LINE in page.inner_text("#libCount"), page.inner_text("#libCount"))
    card = page.locator('.myth-card[data-myth="birth-of-athena"]')
    ctext = card.inner_text()
    check(f"{label}: card has hook, Roman title and figures",
          "Roman: The Birth of Minerva" in ctext and "Athena (Minerva)" in ctext and card.locator(".mc-hook").inner_text().strip() != "",
          ctext[:110].replace("\n", " / "))
    card = page.locator('.myth-card[data-myth="titanomachy"]')
    check(f"{label}: card links to reader", card.get_attribute("href") == "#m=titanomachy", card.get_attribute("href"))
    check(f"{label}: no clipped text on library", not clipped(page), clipped(page))
    check(f"{label}: no horizontal page scroll on library",
          page.evaluate("() => document.documentElement.scrollWidth <= window.innerWidth + 1"),
          page.evaluate("() => document.documentElement.scrollWidth + ' > ' + window.innerWidth"))
    shot(page, f"library-{width}.png")

    # --- study notes toggle: on by default, saved ---
    check(f"{label}: study notes on by default", page.get_attribute("#notesToggle", "aria-pressed") == "true")
    check(f"{label}: reader note hidden on library", page.locator(".study-note").count() == 0)
    page.click("#notesToggle")
    page.wait_for_timeout(150)
    check(f"{label}: notes toggle turns off", page.get_attribute("#notesToggle", "aria-pressed") == "false" and page.evaluate("() => document.body.classList.contains('notes-hidden')"))
    check(f"{label}: notes choice saved", page.evaluate("() => localStorage.getItem('myth-notes-v1')") == "0")
    page.reload()
    page.wait_for_timeout(800)
    check(f"{label}: notes choice survives reload", page.get_attribute("#notesToggle", "aria-pressed") == "false")
    page.click("#notesToggle")
    page.wait_for_timeout(150)
    check(f"{label}: notes toggle turns back on", page.get_attribute("#notesToggle", "aria-pressed") == "true")

    # --- filters: cycle, figure, place, source, search ---
    page.click('[data-cycle="heracles"]')
    page.wait_for_timeout(300)
    check(f"{label}: cycle filter narrows to 20 Heracles myths", page.locator(".myth-card").count() == 20 and page.locator(".cycle-block").count() == 1,
          page.locator(".myth-card").count())
    check(f"{label}: cycle filter shows one cycle block", page.locator(".cycle-block h2").inner_text() == "Heracles", page.locator(".cycle-block h2").inner_text())
    page.click('[data-cycle="all"]')
    page.wait_for_timeout(250)
    page.select_option("#libFig", "athena")
    page.wait_for_timeout(300)
    fig_n = page.locator(".myth-card").count()
    check(f"{label}: figure filter finds Athena myths", 10 <= fig_n <= 80, fig_n)
    page.select_option("#libFig", "all")
    page.select_option("#libPlace", "crete")
    page.wait_for_timeout(300)
    check(f"{label}: place filter finds Crete myths", 3 <= page.locator(".myth-card").count() <= 40, page.locator(".myth-card").count())
    page.select_option("#libPlace", "all")
    page.select_option("#libSource", "ovid")
    page.wait_for_timeout(300)
    ovid_n = page.locator(".myth-card").count()
    check(f"{label}: source filter finds Ovid myths", 20 <= ovid_n <= NM["count"], ovid_n)
    page.select_option("#libSource", "all")
    page.wait_for_timeout(200)

    page.fill("#libQ", "hercules")
    page.wait_for_timeout(400)
    sugg = page.locator("#libSuggest button").count()
    check(f"{label}: search by Roman name offers Heracles", sugg >= 1, sugg)
    page.fill("#libQ", "minerva")
    page.wait_for_timeout(400)
    check(f"{label}: search by Roman name offers Athena", page.locator('#libSuggest button[data-k="athena"]').count() >= 1)
    check(f"{label}: search narrows the library", page.locator(".myth-card").count() < NM["count"], page.locator(".myth-card").count())
    page.click("#libQClear")
    page.wait_for_timeout(300)
    check(f"{label}: clear search restores {NM['count']} myths", page.locator(".myth-card").count() == NM["count"], page.locator(".myth-card").count())
    page.fill("#libQ", "zzzznotaname")
    page.wait_for_timeout(350)
    check(f"{label}: empty search state shows", page.locator(".lib-empty").count() == 1)
    page.click("[data-lib-reset]")
    page.wait_for_timeout(300)
    check(f"{label}: reset filters restores every myth", page.locator(".myth-card").count() == NM["count"])

    # --- myth reader ---
    page.goto(url + "#m=heracles-first-labor")
    page.wait_for_timeout(700)
    check(f"{label}: reader opens the myth", lib(page, "l.state().view") == "myth" and page.inner_text("#reader-title") == "The First Labor: The Nemean Lion",
          page.inner_text("#reader-title") if page.locator("#reader-title").count() else "none")
    check(f"{label}: reader has numbered sections", page.locator(".act").count() >= 3, page.locator(".act").count())
    check(f"{label}: reader has cast with roles", page.locator(".cast-row").count() >= 3 and page.locator(".cast-role").first.inner_text().strip() != "",
          page.locator(".cast-row").count())
    check(f"{label}: reader links names inline", page.locator(".story .ilink").count() >= 3, page.locator(".story .ilink").count())
    check(f"{label}: reader lists sources with chapters", "ch. 16" in page.inner_text(".reader-side"), page.inner_text(".reader-side")[-220:].replace("\n", " "))
    check(f"{label}: reader has variants and notes", page.locator(".variant-item").count() >= 1, page.locator(".variant-item").count())
    check(f"{label}: reader has study note", page.locator(".reader-note .desc").count() == 1 and len(page.inner_text(".reader-note .desc")) > 40)
    bd = page.locator(".story .book-detail")
    bdt = bd.inner_text() if bd.count() else ""
    check(f"{label}: reader shows book detail with chapter and page", bd.count() == 1 and bd.locator(".bd-para").count() >= 1 and "Morford and Lenardon, Classical Mythology, 7th ed., ch." in bdt and ", p. " in bdt, bdt[:160].replace("\n", " "))
    check(f"{label}: reader sources list the book", "Morford & Lenardon, Classical Mythology (7th ed.)" in page.inner_text(".reader-side .src-list"), page.inner_text(".reader-side .src-list")[:160])
    nxt = page.locator(".reader-next .next-card").first.inner_text()
    check(f"{label}: reader shows next myth in cycle", "Second Labor" in nxt, nxt.replace("\n", " / ")[:80])
    check(f"{label}: reader shows related myths and figure chips", page.locator(".next-col").count() == 3 and page.locator(".reader-next .chip-link").count() >= 3)
    check(f"{label}: reader title no clipped text", not clipped(page), clipped(page))
    shot(page, f"myth-reader-{width}.png")

    # notes hidden state on the reader
    page.click("#notesToggle")
    page.wait_for_timeout(200)
    check(f"{label}: notes off hides the reader study note", not page.locator(".reader-note").is_visible() or page.locator(".reader-note").evaluate("el => getComputedStyle(el).display") == "none")
    check(f"{label}: notes-off hint shows", page.locator("#viewMyth .notes-off-hint").is_visible())
    page.click("#notesToggle")
    page.wait_for_timeout(200)

    # inline link to a figure page
    first_link = page.locator(".story .ilink").first
    lk_href = first_link.get_attribute("href")
    first_link.click()
    page.wait_for_timeout(600)
    check(f"{label}: inline link opens a figure page", lib(page, "l.state().view") == "figure" and lk_href.startswith("#f="), lib(page, "l.state().view"))
    check(f"{label}: figure page has title and study note", page.locator("#figure-title").count() == 1 and page.locator(".fig-main .study-note .desc").count() == 1)
    fbd = page.locator(".fig-main .book-detail")
    fbdt = fbd.inner_text() if fbd.count() else ""
    check(f"{label}: figure page shows book detail with chapter and page", fbd.locator(".bd-para").count() >= 1 and "Morford and Lenardon, Classical Mythology, 7th ed., ch." in fbdt, fbdt[:160].replace("\n", " "))
    check(f"{label}: figure page lists myths with roles", page.locator(".fig-myth").count() >= 1 and page.locator(".fig-myth .fm-role").count() >= 1,
          page.locator(".fig-myth").count())
    check(f"{label}: figure page has family", page.locator(".fig-side .rel-group").count() >= 1, page.locator(".fig-side .rel-group").count())
    check(f"{label}: figure page no clipped text", not clipped(page), clipped(page))
    check(f"{label}: figure page no horizontal scroll", page.evaluate("() => document.documentElement.scrollWidth <= window.innerWidth + 1"))
    shot(page, f"figure-{width}.png")

    # figure page for a Greek/Roman god pair
    page.goto(url + "#f=athena")
    page.wait_for_timeout(600)
    title = page.inner_text("#figure-title")
    check(f"{label}: Athena figure page shows Greek and Roman names", title == "Athena (Minerva)", title)
    check(f"{label}: Athena figure page has myths", page.locator(".fig-myth").count() >= 10, page.locator(".fig-myth").count())
    abd = page.locator(".fig-main .book-detail .bd-para").count()
    check(f"{label}: Athena figure page has book paragraphs and a book source chip", abd >= 1 and page.locator('.fig-side .src-chip:has-text("Morford & Lenardon, Classical Mythology (7th ed.)")').count() == 1, {"paragraphs": abd})
    check(f"{label}: figure page links to cast web", page.locator('.fig-main a[href="#around=athena"]').count() == 1)

    # a figure page opened for a myth key goes to the reader
    page.goto(url + "#f=judgment-of-paris")
    page.wait_for_timeout(600)
    check(f"{label}: #f= on a myth key opens the reader", lib(page, "l.state().view") == "myth" and "Judgement of Paris" in page.inner_text("#reader-title"))

    # --- cast web entered from a myth ---
    page.goto(url + "#cast=judgment-of-paris")
    page.wait_for_timeout(1000)
    check(f"{label}: #cast opens the web view", lib(page, "l.state().view") == "web" and debug(page, "d.mode()") == "2d", lib(page, "l.state().view"))
    fsize = debug(page, "d.focusSize()")
    flabel = debug(page, "d.focusLabel()")
    check(f"{label}: cast web is focused on the myth cast", 3 <= (fsize or 0) <= 20 and flabel == "The Judgement of Paris", [fsize, flabel])
    check(f"{label}: focus bar names the myth and offers widen", page.locator("#focusBar").is_visible() and "Judgement of Paris" in page.inner_text("#focusLabel") and page.locator("#focusWiden").is_visible())
    check(f"{label}: web stat shows the focus", "focused" in page.inner_text("#statVis"), page.inner_text("#statVis"))
    check(f"{label}: focused cast web uses the cast arrangement and hides the layout switch", debug(page, "d.arrange()") == "cast" and page.locator("#arrangeSwitch").is_hidden(), debug(page, "d.arrange()"))
    check(f"{label}: no console errors after cast web", not page_logs(tag), page_logs(tag)[:2])
    shot(page, f"cast-web-{width}.png")

    # pin trail in the focused web (choose the first visible cast entry)
    page.evaluate("() => { const d = window.__mythDebug; d.pin('paris'); d.pin('menelaus'); }")
    page.wait_for_timeout(300)
    page.click("#trailToggle")
    page.wait_for_timeout(200)
    check(f"{label}: pin trail lists pins", page.locator("#trailList .trail-item").count() == 2, page.locator("#trailList .trail-item").count())
    check(f"{label}: trail pin stored", debug(page, "d.pins().length") == 2, debug(page, "d.pins()"))
    page.click("#trailToggle")
    page.wait_for_timeout(150)

    # widen to everything, switch 3D
    page.click("#focusWiden")
    page.wait_for_timeout(500)
    check(f"{label}: widen removes the cast focus", debug(page, "d.focusSize()") is None and not page.locator("#focusBar").is_visible(), debug(page, "d.focusSize()"))
    check(f"{label}: widen shows all {NE} entries", str(NE) in page.inner_text("#statVis"), page.inner_text("#statVis"))
    check(f"{label}: widen shows the By type layout and the layout switch", debug(page, "d.arrange()") == "type" and page.locator("#arrangeSwitch").is_visible(), debug(page, "d.arrange()"))
    page.click("#mode3d")
    page.wait_for_timeout(700)
    check(f"{label}: web switches to 3D", debug(page, "d.mode()") == "3d", debug(page, "d.mode()"))
    check(f"{label}: no console errors in 3D", not page_logs(tag), page_logs(tag)[:2])
    shot(page, f"cast-web-3d-{width}.png")
    page.click("#mode2d")
    page.wait_for_timeout(500)

    # web detail panel links back to the story and figure pages
    debug(page, "d.select('zeus', false)")
    page.wait_for_timeout(500)
    check(f"{label}: web detail shows a figure page link", page.locator('#detail a[href="#f=zeus"]').count() == 1)
    check(f"{label}: web detail keeps Greek and Roman name", page.inner_text("#detail h2") == "Zeus (Jupiter)", page.inner_text("#detail h2"))
    sel_labels = debug(page, "d.labels()")
    sel_allowed = page.evaluate("() => { const nb = new Set(['zeus']); for (const n of (MYTH.NB.get('zeus') || [])) nb.add(n.key); return { allowed: Array.from(nb), extra: window.__mythDebug.labels().filter(k => !nb.has(k)) }; }")
    check(f"{label}: selected entry shows only its own connections' names", "zeus" in sel_labels and not sel_allowed["extra"], sel_allowed["extra"][:5])
    if mobile:
        page.locator("#detail [data-close]").first.tap(); page.wait_for_timeout(400)
    page.click("#notesToggle"); page.wait_for_timeout(250)
    if mobile:
        debug(page, "d.select('zeus', false)"); page.wait_for_timeout(450)
    check(f"{label}: Study notes button hides notes on the web detail", not page.locator("#detail .study-note").first.is_visible())
    if mobile:
        page.locator("#detail [data-close]").first.tap(); page.wait_for_timeout(400)
    page.click("#notesToggle"); page.wait_for_timeout(250)
    if mobile:
        debug(page, "d.select('zeus', false)"); page.wait_for_timeout(450)
    check(f"{label}: Study notes button shows notes on the web detail again", page.locator("#detail .study-note").first.is_visible())
    debug(page, "d.select('titanomachy', false)")
    page.wait_for_timeout(400)
    check(f"{label}: web detail of a myth links to the story", page.locator('#detail a[href="#m=titanomachy"]').count() == 1)

    # reload keeps pins; widen state resets through #web
    page.goto(url + "#web")
    page.wait_for_timeout(700)
    check(f"{label}: #web shows the whole web", debug(page, "d.focusSize()") is None and lib(page, "l.state().view") == "web")
    check(f"{label}: pins survive reload", debug(page, "d.pins().length") == 2, debug(page, "d.pins()"))
    debug(page, "d.select(null, false)")
    page.wait_for_timeout(300)
    page.click("#trailToggle")
    page.wait_for_timeout(200)
    page.click("#trailClear")
    page.wait_for_timeout(250)
    check(f"{label}: clear trail empties pins", debug(page, "d.pins().length") == 0)
    page.click("#trailToggle")
    page.wait_for_timeout(150)

    # legacy deep link and figure -> web
    page.goto(url + "#e=herakles")
    page.wait_for_timeout(900)
    check(f"{label}: legacy #e=herakles opens the web detail", lib(page, "l.state().view") == "web" and page.inner_text("#detail h2") == "Heracles (Hercules)",
          page.inner_text("#detail h2") if page.locator("#detail h2").count() else "none")
    page.goto(url + "#around=athena")
    page.wait_for_timeout(900)
    check(f"{label}: #around=athena focuses the figure and links", (debug(page, "d.focusSize()") or 0) > 5 and "Athena" in (debug(page, "d.focusLabel()") or ""),
          [debug(page, "d.focusSize()"), debug(page, "d.focusLabel()")])

    # timeline views live in the same page
    tl = page.locator('footer a[href="#timeline"]').count()
    check(f"{label}: timeline linked from the top nav and the footer", tl == 1 and page.locator('.top-nav a[href="#timeline"]').count() == 1)
    check(f"{label}: footer credits Morford and Lenardon", "Morford and Lenardon, Classical Mythology (7th ed.)" in page.inner_text("footer"), page.inner_text("footer")[:120])
    page.goto(url + "#lib")
    page.wait_for_timeout(800)
    page.click("#navTl")
    page.wait_for_timeout(900)
    check(f"{label}: Timeline button opens the timeline view in this page", lib(page, "l.state().view") == "timeline" and not page.evaluate("() => document.getElementById('viewTimeline').hidden") and page.evaluate("() => window.__mythTl.view() === 'axis'")
          and page.locator("#viewTimeline #axis").count() == 1, lib(page, "l.state().view"))
    page.click("#navLib")
    page.wait_for_timeout(600)
    check(f"{label}: Myths button returns to the library", lib(page, "l.state().view") == "lib")

    # mobile-only checks
    if mobile:
        small = page.evaluate("""() => {
          const out = [];
          for (const sel of ['#navLib', '#navWeb', '#navTl', '#notesToggle', '#focusWiden']) {
            const el = document.querySelector(sel);
            if (!el) continue;
            const r = el.getBoundingClientRect();
            if (r.width > 0 && r.height < 44) out.push(sel + ':' + Math.round(r.height));
          }
          const cards = document.querySelectorAll('.myth-card, .chip-link, .cast-link, .next-card');
          for (const el of cards) {
            if (el.closest('[hidden]')) continue;
            const r = el.getBoundingClientRect();
            if (r.width > 0 && r.height < 32) out.push((el.className || '') + ':' + Math.round(r.height));
          }
          return out.slice(0, 10);
        }""")
        check(f"{label}: tap targets are tall enough on the phone", not small, small)

    check(f"{label}: no console errors in the whole run", not page_logs(tag), page_logs(tag)[:3])
    b.close()


def main():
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
