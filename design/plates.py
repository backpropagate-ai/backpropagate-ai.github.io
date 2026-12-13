"""Historical plates for backpropagate.ai, from Wikimedia Commons.

Run from the repo root:  python3 -I design/plates.py   (needs Pillow)

Each plate is a public-domain drawing, engraving or printed page from the history of learning.
The script downloads the original once into .cache/plates/ (not committed), crops it, turns it
into ink on white, and writes a small greyscale PNG to assets/plates/. On the page the white
is multiplied into the paper colour, and in dark mode the plate is inverted, so a 1604
engraving and a computed figure sit on the same page in the same ink.

The credits printed in the colophon come from PLATES below; keep the two in step.
"""

import time
import urllib.request
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageOps

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / ".cache" / "plates"
OUT = ROOT / "assets" / "plates"
UA = "static-site-builder/1.0 (open-source website)"

# name: source file, crop box in original pixels (or None), output width, levels (black, white),
#       optional circular mask (cx, cy, r) in original pixels, and the credit.
PLATES = {
    "cajal": dict(
        url="https://upload.wikimedia.org/wikipedia/commons/3/3b/CajalHippocampus.jpeg",
        page="https://commons.wikimedia.org/wiki/File:CajalHippocampus.jpeg",
        crop=(6, 4, 681, 1276), width=675, levels=(40, 215), median=3,
        credit="Santiago Ramón y Cajal, the neural circuitry of the hippocampus, 1911. Public domain.",
    ),
    "plato": dict(
        url="https://upload.wikimedia.org/wikipedia/commons/8/85/Jan_Pietersz_Saenredam_after_Cornelis_Cornelisz_van_Haarlem%2C_Plato%27s_Cave%2C_1604%2C_NGA_62542.jpg",
        page="https://commons.wikimedia.org/wiki/File:Jan_Pietersz_Saenredam_after_Cornelis_Cornelisz_van_Haarlem,_Plato%27s_Cave,_1604,_NGA_62542.jpg",
        crop=(92, 150, 3930, 2500), width=1280, levels=(0, 228), gamma=0.6, fmt="jpg",
        credit="Jan Saenredam after Cornelis van Haarlem, Plato's cave, 1604. National Gallery of Art, CC0.",
    ),
    "llull": dict(
        url="https://upload.wikimedia.org/wikipedia/commons/2/20/Illuminati_sacre_pagine_p.fessoris_amplissimi_magistri_Raymundi_Lull._Ars_magna%2C_generalis_et_vltima_-_quarucunq3_artium_%28et%29_scientiarum_ipsius_Lull._assecutrix_et_clauigera_-_%28et%29_ad_eas_aditum_%2814591005828%29.jpg",
        page="https://commons.wikimedia.org/wiki/File:Illuminati_sacre_pagine_p.fessoris_amplissimi_magistri_Raymundi_Lull._Ars_magna,_generalis_et_vltima_-_quarucunq3_artium_(et)_scientiarum_ipsius_Lull._assecutrix_et_clauigera_-_(et)_ad_eas_aditum_(14591005828).jpg",
        crop=None, circle=(1218, 858, 835), width=760, levels=(25, 205),
        credit="Ramon Llull, a figure from the Ars magna, edition of 1517. Internet Archive Book Images, no known copyright restrictions.",
    ),
    "principia": dict(
        url="https://upload.wikimedia.org/wikipedia/commons/d/d7/Principia_Mathematica_54-43.png",
        page="https://commons.wikimedia.org/wiki/File:Principia_Mathematica_54-43.png",
        crop=None, width=800, levels=(0, 235),
        credit="A. N. Whitehead and B. Russell, Principia Mathematica, vol. I, 1910, ∗54·43. Public domain.",
    ),
    "darwin": dict(
        url="https://upload.wikimedia.org/wikipedia/commons/1/10/Darwin_Tree_1837.png",
        page="https://commons.wikimedia.org/wiki/File:Darwin_Tree_1837.png",
        crop=(150, 30, 1390, 1230), width=860, levels=(60, 150), median=3,
        credit="Charles Darwin, Notebook B, 1837, p. 36. Public domain.",
    ),
    "galton": dict(
        url="https://upload.wikimedia.org/wikipedia/commons/7/7f/Quincunx_%28Galton_Box%29_-_Galton_1889_diagram.png",
        page="https://commons.wikimedia.org/wiki/File:Quincunx_(Galton_Box)_-_Galton_1889_diagram.png",
        crop=(14, 30, 236, 568), width=444, levels=(40, 215),
        credit="Francis Galton, the quincunx, from Natural Inheritance, 1889. Public domain.",
    ),
}


def fetch(name, url):
    CACHE.mkdir(parents=True, exist_ok=True)
    suffix = ".png" if url.lower().endswith(".png") else ".jpg"
    path = CACHE / f"{name}{suffix}"
    if not path.exists():
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req) as r:
            path.write_bytes(r.read())
        time.sleep(2)  # be gentle with upload.wikimedia.org
    return path


def ink(im, black, white, gamma=1.0, median=0):
    """Greyscale, with everything at or below `black` set to ink and at or above `white` to paper.
    gamma < 1 lightens the mid-tones (dense hatching); median removes scan and JPEG noise."""
    if im.mode in ("LA", "RGBA", "PA"):
        bg = Image.new("RGBA", im.size, "white")
        im = Image.alpha_composite(bg, im.convert("RGBA"))
    g = im.convert("L")
    if median:
        g = g.filter(ImageFilter.MedianFilter(median))
    lut = [0 if v <= black else 255 if v >= white else round(255 * ((v - black) / (white - black)) ** gamma)
           for v in range(256)]
    return g.point(lut)


def build(name, p):
    im = Image.open(fetch(name, p["url"]))
    if p.get("circle"):
        cx, cy, r = p["circle"]
        box = (cx - r, cy - r, cx + r, cy + r)
        g = ink(im, *p["levels"], p.get("gamma", 1.0), p.get("median", 0))
        canvas = Image.new("L", (2 * r, 2 * r), 255)
        canvas.paste(g.crop(box), (0, 0))
        mask = Image.new("L", canvas.size, 0)
        ImageDraw.Draw(mask).ellipse((0, 0, 2 * r - 1, 2 * r - 1), fill=255)
        g = ImageChops.lighter(canvas, ImageOps.invert(mask))  # white outside the circle
    else:
        g = ink(im.crop(p["crop"]) if p.get("crop") else im, *p["levels"], p.get("gamma", 1.0), p.get("median", 0))
    w = p["width"]
    if g.width != w:
        g = g.resize((w, round(g.height * w / g.width)), Image.LANCZOS)
    OUT.mkdir(parents=True, exist_ok=True)
    if p.get("fmt") == "jpg":  # dense engraving: JPEG keeps the hatching smaller than a palette PNG
        out = OUT / f"{name}.jpg"
        g.save(out, "JPEG", quality=70, optimize=True, progressive=True)
    else:
        out = OUT / f"{name}.png"
        g.quantize(colors=8, dither=Image.Dither.NONE).save(out, optimize=True)
    print(f"{out.relative_to(ROOT)}  {g.width}x{g.height}  {out.stat().st_size // 1024} KB")


if __name__ == "__main__":
    for name, p in PLATES.items():
        build(name, p)
