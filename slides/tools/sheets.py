#!/usr/bin/env python3
"""Tile the PNGs from `make shots` into contact sheets of nine, numbered, for a quick look at a deck.

    python3 tools/sheets.py out/shots/lecture
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

d = Path(sys.argv[1])
files = sorted(d.glob("slide.*.png"))
per, cols, w, h = 9, 3, 640, 360
for s in range(0, len(files), per):
    sheet = Image.new("RGB", (cols * w + (cols + 1) * 8, 3 * h + 4 * 8), "#888888")
    for j, f in enumerate(files[s:s + per]):
        im = Image.open(f).convert("RGB").resize((w, h), Image.LANCZOS)
        x, y = 8 + (j % cols) * (w + 8), 8 + (j // cols) * (h + 8)
        sheet.paste(im, (x, y))
        ImageDraw.Draw(sheet).rectangle([x, y, x + 34, y + 22], fill="#000000")
        ImageDraw.Draw(sheet).text((x + 4, y + 5), str(s + j + 1), fill="#ffffff")
    sheet.save(d / f"sheet-{s // per + 1}.png")
    print(d / f"sheet-{s // per + 1}.png")
