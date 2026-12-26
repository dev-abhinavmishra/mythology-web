"""Headless browser smoke check for the two generated pages (temp screenshots, not shipped)."""
import pathlib
import sys
import tempfile
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = pathlib.Path(tempfile.gettempdir()) / "myth_smoke"
OUT.mkdir(exist_ok=True)
problems = []


def watch(page, tag, logs):
    page.on("console", lambda m: logs.append((tag, "console." + m.type, m.text)) if m.type == "error" else None)
    page.on("pageerror", lambda e: logs.append((tag, "pageerror", str(e))))


def run_desktop(p):
    logs = []
    b = p.chromium.launch(channel="chrome")
    ctx = b.new_context(viewport={"width": 1440, "height": 900})
    page = ctx.new_page(); watch(page, "web", logs)
    page.goto((ROOT / "mythology-web.html").as_uri() + "#web"); page.wait_for_timeout(900)
    page.screenshot(path=str(OUT / "web-1-overview.png"))
    print("web initial stat:", page.inner_text("#statVis"))
    page.fill("#q", "zeus"); page.wait_for_timeout(300)
    print("suggest count for 'zeus':", page.locator("#suggest button").count())
    page.keyboard.press("Enter"); page.wait_for_timeout(700)
    print("web detail title:", page.inner_text("#detail h2"))
    print("web detail link groups:", page.locator("#detail .rel-group").count(), "sources chips:", page.locator("#detail .src-chip").count())
    page.screenshot(path=str(OUT / "web-2-zeus.png"))
    n_title = page.inner_text("#detail h2")
    page.locator("#detail .link-row").first.click(); page.wait_for_timeout(500)
    print("web after link click:", page.inner_text("#detail h2"), "(was", n_title + ")")
    page.click('#typeChips [data-type="monster"]'); page.wait_for_timeout(300)
    print("web stat after type toggle:", page.inner_text("#statVis"))
    page.select_option("#phaseSel", "trojan"); page.wait_for_timeout(300)
    print("web stat after phase=trojan:", page.inner_text("#statVis"))
    page.click("#resetFilters"); page.wait_for_timeout(400)
    print("web stat after reset:", page.inner_text("#statVis"))
    page.click("#listWrap summary"); page.wait_for_timeout(300)
    print("web list chips:", page.locator("#visList .entry-card").count(), "|", page.inner_text("#listNote")[:70])
    page.locator("#visList .entry-card").nth(3).click(); page.wait_for_timeout(500)
    print("web detail after list pick:", page.inner_text("#detail h2"))
    page.screenshot(path=str(OUT / "web-3-selected.png"))
    page.close()

    page = ctx.new_page(); watch(page, "timeline", logs)
    page.goto((ROOT / "mythology-web.html").as_uri() + "#timeline"); page.wait_for_timeout(1100)
    page.screenshot(path=str(OUT / "tl-1-axis.png"))
    print("tl axis stat:", page.inner_text("#axisStat"), "| rail buttons:", page.locator("#axisRail button").count())
    page.locator("#axisRail button").nth(2).click(); page.wait_for_timeout(400)
    page.screenshot(path=str(OUT / "tl-2-axis-heroes.png"))

    page.click("#tab-list"); page.wait_for_timeout(500)
    print("tl list cards:", page.locator("#entryList .entry-card").count(), "|", page.inner_text("#listStat"))
    page.fill("#listQ", "trojan"); page.wait_for_timeout(450)
    print("tl list filter 'trojan':", page.inner_text("#listStat"))
    page.locator("#entryList .entry-card").first.click(); page.wait_for_timeout(500)
    print("tl drawer open:", "open" in page.get_attribute("#tlDrawer", "class"), "| title:", page.inner_text("#tlDrawer h2"))
    page.screenshot(path=str(OUT / "tl-3-list-drawer.png"))
    page.keyboard.press("Escape"); page.wait_for_timeout(300)

    page.click("#tab-phases"); page.wait_for_timeout(400)
    print("tl phase cards:", page.locator("#phaseGrid .phase-card").count())
    page.screenshot(path=str(OUT / "tl-4-phases.png"))

    page.click("#tab-genealogy"); page.wait_for_timeout(600)
    print("tl houses:", page.locator("#houseList .house-btn").count(), "| tree nodes:", page.locator("#treeWrap .tnode").count())
    page.screenshot(path=str(OUT / "tl-5-genealogy.png"))
    page.locator("#houseList .house-btn").nth(1).click(); page.wait_for_timeout(400)
    print("tl second house tree nodes:", page.locator("#treeWrap .tnode").count(), "| heading:", page.inner_text("#treeWrap h3"))

    page.click("#tab-groups"); page.wait_for_timeout(600)
    print("tl group cards:", page.locator("#groupEntries .gcard").count(), "| tag cards:", page.locator("#groupTags .gcard").count())
    page.screenshot(path=str(OUT / "tl-6-groups.png"))

    page.click("#tab-types"); page.wait_for_timeout(400)
    print("tl type cards:", page.locator("#typeGrid .type-card").count())
    page.screenshot(path=str(OUT / "tl-7-types.png"))

    page.click("#tab-connections"); page.wait_for_timeout(500)
    print("tl rel buttons:", page.locator("#relPick .rel-btn").count(), "| rows:", page.locator("#connRows .conn-row").count(), "|", page.inner_text("#connStat"))
    page.locator("#connRows .conn-row .mchip").first.click(); page.wait_for_timeout(500)
    print("tl conn focus row text:", page.locator("#connRows .conn-row").first.inner_text()[:100].replace("\n", " "))
    page.screenshot(path=str(OUT / "tl-8-connections.png"))
    page.close(); b.close()
    return logs


def run_mobile(p):
    logs = []
    b = p.chromium.launch(channel="chrome")
    ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True)
    page = ctx.new_page(); watch(page, "web-mobile", logs)
    page.goto((ROOT / "mythology-web.html").as_uri() + "#web"); page.wait_for_timeout(900)
    page.screenshot(path=str(OUT / "m-1-web.png"))
    page.fill("#q", "athena"); page.wait_for_timeout(300); page.keyboard.press("Enter"); page.wait_for_timeout(700)
    print("mobile web drawer open:", "open" in page.get_attribute("#detail", "class"), "| title:", page.inner_text("#detail h2"))
    page.screenshot(path=str(OUT / "m-2-web-detail.png"))
    page.locator("#detail [data-close]").first.click(); page.wait_for_timeout(400)
    print("mobile web drawer closed:", "open" not in page.get_attribute("#detail", "class"))
    print("mobile body scroll width vs inner:", page.evaluate("[document.documentElement.scrollWidth, window.innerWidth]"))
    page.close()

    page = ctx.new_page(); watch(page, "tl-mobile", logs)
    page.goto((ROOT / "mythology-web.html").as_uri() + "#timeline"); page.wait_for_timeout(1100)
    page.screenshot(path=str(OUT / "m-3-tl-axis.png"))
    print("mobile tl overflow:", page.evaluate("[document.documentElement.scrollWidth, window.innerWidth]"))
    page.click("#tab-list"); page.wait_for_timeout(400)
    page.locator("#entryList .entry-card").first.click(); page.wait_for_timeout(500)
    print("mobile tl drawer open:", "open" in page.get_attribute("#tlDrawer", "class"), "| title:", page.inner_text("#tlDrawer h2"))
    page.screenshot(path=str(OUT / "m-4-tl-drawer.png"))
    page.close(); b.close()
    return logs


if __name__ == "__main__":
    with sync_playwright() as p:
        logs = run_desktop(p)
        logs += run_mobile(p)
    print("--- errors/warnings ---")
    for l in logs:
        print(l)
    if not logs:
        print("none")
    print("screenshots in", OUT)
