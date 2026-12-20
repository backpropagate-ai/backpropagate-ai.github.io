#!/usr/bin/env python3
"""Check a built deck against the grid: nothing past the margins, every block on the columns.

    make check            (builds each deck with Marp's bare template, then runs this on it)
    make gridshots        (the same, and a PNG of each slide with the columns drawn over it)

The grid: 120px margins on every side of a 1920 x 1080 slide, so content sits in 1680 x 840; twelve
columns of 118px with 24px gutters. A slide is flagged when
  - a box ends below 960px or right of 1800px (the source and the page number sit in the bottom margin),
  - a card, picture, table or code block starts or ends between column edges,
  - code or a table is wider than its box, or a formula failed to typeset.
"""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

MEASURE = """
() => {
  const M = 120, COL = 118, GUT = 24;
  const starts = [...Array(12).keys()].map(k => M + k * (COL + GUT));
  const ends = starts.map(x => x + COL);
  const near = (v, xs) => xs.some(x => Math.abs(v - x) < 1.6);
  return [...document.querySelectorAll('section')].map((s, i) => {
    const r0 = s.getBoundingClientRect(), k = r0.width / 1920, bad = [];
    const cover = s.classList.contains('cover');
    for (const e of s.querySelectorAll('*')) {
      if (e.closest('header, footer') || e.matches('.picture, mjx-container *, .cover *')) continue;
      const sv = e.parentElement && e.parentElement.closest('svg');          // Marp puts each slide in an <svg>;
      if (sv && !sv.hasAttribute('data-marpit-svg')) continue;              // skip only drawings inside a slide
      const r = e.getBoundingClientRect();
      if (!r.width || !r.height) continue;
      const x0 = (r.left - r0.left) / k, x1 = (r.right - r0.left) / k, b = (r.bottom - r0.top) / k;
      const name = `${e.tagName.toLowerCase()}${e.className && typeof e.className === 'string' ? '.' + e.className.split(' ')[0] : ''}`;
      if (b > 961 || x1 > 1801) bad.push(`${name} runs to ${Math.round(x1)},${Math.round(b)}: ${(e.textContent || '').trim().slice(0, 40)}`);
      // the grid: blocks with a surface or a picture, not inside another card; a figure image may be narrower than its columns
      const block = e.matches('.card, .topic, table, pre, img, .steps') && !e.parentElement.closest('.card, .topic, .plates, .steps, td');
      if (!cover && block) {
        if (!near(x0, starts)) bad.push(`${name} starts off the grid, at x ${Math.round(x0)}`);
        if (!near(x1, ends) && !e.closest('.fig')) bad.push(`${name} ends off the grid, at x ${Math.round(x1)}`);
      }
    }
    for (const e of s.querySelectorAll('pre, table, .card')) if (e.scrollWidth > e.clientWidth + 2) bad.push(`${e.tagName.toLowerCase()} is wider than its box by ${e.scrollWidth - e.clientWidth}px: ${(e.textContent || '').trim().slice(0, 30)}`);
    for (const e of s.querySelectorAll('mjx-merror, .mjx-merror, [data-mjx-error]')) bad.push('formula error: ' + (e.getAttribute('data-mjx-error') || e.textContent).slice(0, 60));
    const f = s.querySelector('footer'), fr = f && f.getBoundingClientRect();
    if (fr && fr.height && (fr.top - r0.top) / k < 990) bad.push('the source runs to more than two lines');
    return {i: i + 1, bad: [...new Set(bad)].slice(0, 5)};
  });
}
"""

OVERLAY = """
() => document.querySelectorAll('section').forEach(s => {
  const g = document.createElement('div');
  g.style.cssText = 'position:absolute;left:120px;top:120px;width:1680px;height:840px;display:grid;grid-template-columns:repeat(12,1fr);column-gap:24px;pointer-events:none;z-index:9999;outline:2px solid rgba(220,40,40,.55);margin:0';
  for (let k = 0; k < 12; k++) {
    const c = document.createElement('div');
    c.style.cssText = 'background:rgba(220,40,40,.06);border-left:1px solid rgba(220,40,40,.4);border-right:1px solid rgba(220,40,40,.4)';
    g.appendChild(c);
  }
  s.appendChild(g);
})
"""


def main(html: Path, overlay: Path | None = None):
    with sync_playwright() as p:
        b = p.chromium.launch()
        page = b.new_page(viewport={"width": 1920, "height": 1080})
        page.goto(html.resolve().as_uri())
        page.evaluate("document.fonts.ready")
        page.wait_for_timeout(400)
        res = page.evaluate(MEASURE)
        if overlay:
            overlay.mkdir(parents=True, exist_ok=True)
            page.evaluate(OVERLAY)
            for i, svg in enumerate(page.query_selector_all("svg[data-marpit-svg]"), 1):
                svg.screenshot(path=str(overlay / f"slide.{i:03}.png"), scale="css")
        b.close()
    flagged = [r for r in res if r["bad"]]
    for r in flagged:
        print(f"slide {r['i']}:", " | ".join(r["bad"]))
    print(f"{len(res)} slides, {len(flagged)} flagged")
    return 1 if flagged else 0


if __name__ == "__main__":
    args = sys.argv[1:]
    out = Path(args[args.index("--overlay") + 1]) if "--overlay" in args else None
    sys.exit(main(Path(args[0]), out))
