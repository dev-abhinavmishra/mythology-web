"""Extra browser checks for the audit fixes (temp screenshots, not shipped)."""
import pathlib
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[2]
logs = []


def watch(page, tag):
    page.on("console", lambda m: logs.append((tag, "console." + m.type, m.text)) if m.type == "error" else None)
    page.on("pageerror", lambda e: logs.append((tag, "pageerror", str(e))))


with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome")
    ctx = b.new_context(viewport={"width": 1440, "height": 900})
    page = ctx.new_page(); watch(page, "web")
    page.goto((ROOT / "mythology-web.html").as_uri() + "#web"); page.wait_for_timeout(800)
    page.fill("#q", "zeus"); page.wait_for_timeout(250); page.keyboard.press("Enter"); page.wait_for_timeout(500)
    z1 = page.inner_text("#zoomLevel")
    page.click("#zoomIn"); page.wait_for_timeout(300)
    z2 = page.inner_text("#zoomLevel")
    print("zoom label after search:", z1, "| after +:", z2)
    page.fill("#q", "athena"); page.wait_for_timeout(250); page.keyboard.press("Enter"); page.wait_for_timeout(500)
    print("detail title:", page.inner_text("#detail h2"))
    page.select_option("#phaseSel", "trojan"); page.wait_for_timeout(400)
    print("after filter hides selection, detail title:", page.inner_text("#detail h2"), "| stat:", page.inner_text("#statVis"))
    page.click("#resetFilters"); page.wait_for_timeout(300)
    page.fill("#q", "aegina"); page.wait_for_timeout(250); page.keyboard.press("Enter"); page.wait_for_timeout(500)
    heads = page.evaluate("[...document.querySelectorAll('#detail .rel-group h3')].map(h => h.childNodes[0].textContent.trim())")
    print("Aegina relation headings:", [h for h in heads if h in ("Has member", "Member of")])
    # keyboard: focus canvas and press Enter -> opens nearest entry
    page.locator("#stage").focus(); page.keyboard.press("Enter"); page.wait_for_timeout(400)
    print("after canvas Enter, drawer/panel title:", page.inner_text("#detail h2"))
    page.close()

    page = ctx.new_page(); watch(page, "timeline")
    page.goto((ROOT / "mythology-web.html").as_uri() + "#timeline=genealogy"); page.wait_for_timeout(1100)
    nodes = page.evaluate("[...document.querySelectorAll('#treeWrap .tnode')].map(n => n.dataset.entry)")
    print("Gaia tree nodes:", len(nodes), "unique:", len(set(nodes)), "| note:", page.inner_text("#treeWrap .tree-note")[:95])
    house2 = page.locator("#houseList .house-btn").nth(1)
    house2.click(); page.wait_for_timeout(400)
    nodes2 = page.evaluate("[...document.querySelectorAll('#treeWrap .tnode')].map(n => n.dataset.entry)")
    print("second house nodes:", len(nodes2), "unique:", len(set(nodes2)), "| heading:", page.inner_text("#treeWrap h3"))
    page.click("#tab-connections"); page.wait_for_timeout(500)
    page.click('#relPick [data-rel="member"]'); page.wait_for_timeout(400)
    first = page.evaluate("[...document.querySelectorAll('#connRows .conn-row')].slice(0, 40).map(r => { const b = r.querySelectorAll('.mchip'); return b.length ? [b[0].dataset.entry, b[1] ? b[1].dataset.entry : null] : null; }).filter(Boolean)")
    types = page.evaluate("(pairs) => pairs.map(([a]) => FINAL.entries.find(e => e.key === a).type)", first)
    print("member rows first-40: first chip is group in", types.count("group"), "of", len(types))
    page.click("#tab-axis"); page.wait_for_timeout(500)
    page.locator("#axis").focus(); page.keyboard.press("Enter"); page.wait_for_timeout(500)
    print("axis Enter opens drawer:", "open" in page.get_attribute("#tlDrawer", "class"), "| title:", page.inner_text("#tlDrawer h2"))
    page.keyboard.press("Escape"); page.wait_for_timeout(200)
    page.close(); ctx.close()

    # mobile checks
    ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True)
    page = ctx.new_page(); watch(page, "mobile")
    page.goto((ROOT / "mythology-web.html").as_uri() + "#web"); page.wait_for_timeout(800)
    print("mobile detail starts hidden:", page.get_attribute("#detail", "aria-hidden"), "| visibility:", page.evaluate("getComputedStyle(document.getElementById('detail')).visibility"))
    page.fill("#q", "zeus"); page.wait_for_timeout(250); page.keyboard.press("Enter"); page.wait_for_timeout(500)
    print("mobile detail after select:", page.get_attribute("#detail", "aria-hidden"), "|", page.evaluate("getComputedStyle(document.getElementById('detail')).visibility"), "| title:", page.inner_text("#detail h2"))
    page.locator("#detail [data-close]").first.click(); page.wait_for_timeout(300)
    page.click("#listWrap summary"); page.wait_for_timeout(300)
    hs = page.evaluate("""() => {
      const h = el => el ? Math.round(el.getBoundingClientRect().height) : null;
      return {chip: h(document.querySelector('#typeChips .chip')), mchip: h(document.querySelector('#visList .entry-card')),
              btnSmall: h(document.querySelector('#fitBtn')), clear: h(document.getElementById('qClear'))};
    }""")
    print("mobile web target heights:", hs)
    page.close()

    page = ctx.new_page(); watch(page, "tl-mobile")
    page.goto((ROOT / "mythology-web.html").as_uri() + "#timeline=groups"); page.wait_for_timeout(1100)
    hs = page.evaluate("""() => {
      const h = el => el ? Math.round(el.getBoundingClientRect().height) : null;
      return {mchip: h(document.querySelector('#groupEntries .mchip')), chip: h(document.querySelector('#axisTypes .chip')),
              gopen: h(document.querySelector('#groupEntries .g-open')), relbtn: h(document.querySelector('#relPick .rel-btn'))};
    }""")
    print("mobile timeline target heights (groups view):", hs)
    page.click("#tab-genealogy"); page.wait_for_timeout(800)
    hs = page.evaluate("""() => { const h = el => el ? Math.round(el.getBoundingClientRect().height) : null;
      return {tnode: h(document.querySelector('#treeWrap .tnode')), houseBtn: h(document.querySelector('#houseList .house-btn')), houseQ: h(document.getElementById('houseQ'))}; }""")
    print("mobile timeline target heights (genealogy):", hs)
    print("mobile tl overflow:", page.evaluate("[document.documentElement.scrollWidth, window.innerWidth]"))
    page.close(); b.close()

print("--- errors ---")
for l in logs: print(l)
if not logs: print("none")
