"""Benchmark a generated web page in headless Chrome (Playwright).

Usage: python bench.py <path-to-html> [label] [--3d]
Prints startup time, steady-state frame timing while zooming/panning, and JS heap use.
"""
import json
import pathlib
import statistics
import sys
import time
from playwright.sync_api import sync_playwright

FRAME_LOOP = """
async (opts) => {
  const all = [...document.querySelectorAll('#stage, #gl')];
  const canvas = all.find(el => el.offsetParent !== null) || all[0];
  const rect = canvas.getBoundingClientRect();
  const cx = rect.left + rect.width / 2, cy = rect.top + rect.height / 2;
  const deltas = [];
  let last = performance.now();
  for (let i = 0; i < opts.frames; i++) {
    const dir = (i % 40) < 20 ? 1 : -1;
    if (opts.kind === 'orbit') {
      canvas.dispatchEvent(new WheelEvent('wheel', { deltaY: dir * 24, clientX: cx, clientY: cy, bubbles: true, cancelable: true }));
    } else {
      canvas.dispatchEvent(new WheelEvent('wheel', { deltaY: dir * 60, clientX: cx, clientY: cy, bubbles: true, cancelable: true }));
    }
    await new Promise(r => requestAnimationFrame(r));
    const now = performance.now();
    deltas.push(now - last); last = now;
  }
  deltas.sort((a, b) => a - b);
  const sum = deltas.reduce((a, b) => a + b, 0);
  return {
    frames: deltas.length,
    avg: +(sum / deltas.length).toFixed(2),
    median: +deltas[Math.floor(deltas.length / 2)].toFixed(2),
    p95: +deltas[Math.floor(deltas.length * 0.95)].toFixed(2),
    max: +deltas[deltas.length - 1].toFixed(2),
    over25: deltas.filter(d => d > 25).length
  };
}
"""


def run(path, label, mode):
    result = {"label": label, "mode": mode, "file_kb": round(path.stat().st_size / 1024, 1)}
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome", args=["--enable-precise-memory-info"])
        ctx = b.new_context(viewport={"width": 1440, "height": 900})
        page = ctx.new_page()
        errs = []
        page.on("pageerror", lambda e: errs.append(str(e)))
        t0 = time.perf_counter()
        page.goto(path.resolve().as_uri())
        # ready = stats line filled and two animation frames painted
        page.wait_for_function("() => { const el = document.getElementById('statVis'); return el && /Showing/.test(el.textContent); }", timeout=30000)
        page.evaluate("() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)))")
        result["startup_ms"] = round((time.perf_counter() - t0) * 1000, 1)
        if mode == "3d":
            try:
                page.click("#mode3d")
            except Exception:
                pass
            page.wait_for_timeout(700)
        result["in_page_perf"] = page.evaluate("() => window.__mythPerf ? JSON.parse(JSON.stringify(window.__mythPerf)) : null")
        page.wait_for_timeout(300)
        # warm up
        page.evaluate(FRAME_LOOP, {"frames": 40, "kind": "zoom"})
        zoom = page.evaluate(FRAME_LOOP, {"frames": 150, "kind": "zoom"})
        result["zoom"] = zoom
        if mode == "3d":
            orbit = page.evaluate(FRAME_LOOP, {"frames": 120, "kind": "orbit"})
            result["orbit_wheel"] = orbit
        mem = page.evaluate("() => performance.memory ? {usedMB: +(performance.memory.usedJSHeapSize/1048576).toFixed(1), totalMB: +(performance.memory.totalJSHeapSize/1048576).toFixed(1)} : null")
        result["heap"] = mem
        result["errors"] = errs
        b.close()
    print(json.dumps(result, ensure_ascii=False))
    return result


if __name__ == "__main__":
    target = pathlib.Path(sys.argv[1])
    label = sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith("--") else target.name
    mode = "3d" if "--3d" in sys.argv else "2d"
    run(target, label, mode)
