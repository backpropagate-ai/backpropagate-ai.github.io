#!/usr/bin/env python3
"""Make an SVG that is drawn with live text self-contained: its glyphs become outlines.

    python3 tools/outline.py figures/src/a.svg figures/a.svg

A browser shows an SVG in an <img> without the page's fonts, so text in figures/src/ would fall back
to a system face. This prints the SVG to PDF with the fonts in fonts/, at its own size, and turns the
PDF back into SVG with pdftocairo, the same last step as the LaTeX figures.
"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent.parent
FONTS = HERE / "fonts"


def page_for(svg: str) -> tuple[str, float, float]:
    m = re.search(r'viewBox="([\d.\-]+)[ ,]+([\d.\-]+)[ ,]+([\d.]+)[ ,]+([\d.]+)"', svg)
    w, h = (float(m.group(3)), float(m.group(4))) if m else (float(re.search(r'width="([\d.]+)', svg).group(1)), float(re.search(r'height="([\d.]+)', svg).group(1)))
    faces = "".join(
        f'@font-face{{font-family:"{fam}";src:url("{(FONTS / f).as_uri()}");font-weight:100 900;}}'
        for fam, f in (("Unbounded", "Unbounded.ttf"), ("Mona Sans", "MonaSans.ttf"), ("JetBrains Mono", "JetBrainsMono.ttf")))
    svg = re.sub(r'(<svg\b[^>]*?)\s(width|height)="[^"]*"', r"\1", svg, count=2)
    svg = svg.replace("<svg", f'<svg width="{w}" height="{h}"', 1)
    doc = (f"<!doctype html><html><head><style>{faces}html,body{{margin:0;padding:0}}svg{{display:block}}"
           f"</style></head><body>{svg}</body></html>")
    return doc, w, h


def main(src: Path, out: Path, browser=None):
    doc, w, h = page_for(src.read_text())
    with tempfile.TemporaryDirectory() as tmp:
        html, pdf = Path(tmp) / "f.html", Path(tmp) / "f.pdf"
        html.write_text(doc)
        with sync_playwright() as p:
            b = p.chromium.launch()
            page = b.new_page()
            page.goto(html.as_uri())
            page.evaluate("document.fonts.ready")
            page.pdf(path=str(pdf), width=f"{w}px", height=f"{h}px", print_background=True, page_ranges="1",
                     margin={"top": "0", "right": "0", "bottom": "0", "left": "0"})
            b.close()
        subprocess.run(["pdftocairo", "-svg", str(pdf), str(out)], check=True)


if __name__ == "__main__":
    args = [Path(a) for a in sys.argv[1:]]
    for i in range(0, len(args), 2):
        main(args[i], args[i + 1])
