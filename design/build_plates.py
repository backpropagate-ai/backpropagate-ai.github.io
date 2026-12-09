"""Build rasterized plates from design/plates.json.

Run from the repo root:  python3 design/build_plates.py
Needs Pillow and numpy. Sources are read from design/.plate-cache/ (gitignored);
download the Commons files listed in plates.json there if the cache is empty.

Each plate becomes one or two 1-bit masks in assets/plates/:
  <id>-ink.png      the main ink, coloured by --forward in CSS
  <id>-accent.png   optional second ink, coloured by --gradient in CSS
Masks are transparent PNGs at dither resolution; CSS scales them with
image-rendering: pixelated, so every plate follows the palette and dark mode.

Treatments:
  mono               Floyd-Steinberg dither of the image, one ink
  riso               shadows in ink, midtones in accent (risograph-style)
  duotone            line work in ink, the source's own red marks in accent
  generated-contour  computed loss landscape: contours in ink, descent paths in accent
  generated-hachure  computed loss landscape: strokes along -grad in ink, paths in accent
  external           masks written by design/specimens.py (a real trained network); skipped here
"""

import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageOps

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
CACHE = HERE / ".plate-cache"
OUT = ROOT / "assets" / "plates"

SIZES = {"2:1": (480, 240), "3:1": (600, 200), "5:1": (750, 150), "1:1": (360, 360)}


# ---------- dithering -------------------------------------------------------

def fs(amount):
    """Floyd-Steinberg on an 'amount of ink' map in [0, 1]; True = ink."""
    img = Image.fromarray((255 - np.clip(amount, 0, 1) * 255).astype(np.uint8))
    return np.array(img.convert("1", dither=Image.FLOYDSTEINBERG)) == 0


def save_mask(mask, path):
    p = Image.fromarray(np.where(mask, 0, 1).astype(np.uint8), "P")
    p.putpalette([0, 0, 0, 255, 255, 255])
    p.save(path, transparency=1, optimize=True)


def load_rgb(spec, size):
    im = Image.open(CACHE / spec["source"]).convert("RGB")
    w, h = im.size
    l, t, r, b = spec.get("crop", [0, 0, 1, 1])
    im = im.crop((int(l * w), int(t * h), int(r * w), int(b * h)))
    return ImageOps.fit(im, size, Image.LANCZOS, centering=tuple(spec.get("centering", [0.5, 0.5])))


def lum(rgb, spec):
    g = rgb.convert("L")
    if spec.get("invert"):
        g = ImageOps.invert(g)
    g = ImageOps.autocontrast(g, cutoff=tuple(spec.get("cutoff", [1, 8])))
    return np.asarray(g, dtype=np.float32) / 255


def mono(spec, size):
    return fs(1 - lum(load_rgb(spec, size), spec)), None


def riso(spec, size):
    L = lum(load_rgb(spec, size), spec)
    ink = fs(np.clip((0.55 - L) / 0.55, 0, 1) ** 0.9)
    accent = fs(np.clip(1 - np.abs(L - 0.62) / 0.28, 0, 1) * 0.75) & ~ink
    return ink, accent


def duotone(spec, size):
    rgb = load_rgb(spec, size)
    a = np.asarray(rgb, dtype=np.float32)
    redness = np.clip((a[..., 0] - (a[..., 1] + a[..., 2]) / 2) / 120.0, 0, 1)
    accent = fs(redness)
    L = lum(rgb, spec)
    L = np.where(redness > 0.15, 1.0, L)
    ink = fs(1 - L) & ~accent
    return ink, accent


# ---------- generated loss landscape (Himmelblau) ----------------------------

LX0, LX1, LY0, LY1, YS = -6.0, 6.0, -3.0, 3.0, 5.0 / 3.0
STARTS = [(-5.6, 4.6), (-0.4, 4.8), (5.6, 4.4), (5.5, -4.7), (0.3, -4.9), (-5.7, -4.6), (0.2, 0.6)]


def f(x, y):
    return (x**2 + y - 11) ** 2 + (x + y**2 - 7) ** 2


def grad(x, y):
    a, b = x**2 + y - 11, x + y**2 - 7
    return 4 * a * x + 2 * b, 2 * a + 4 * b * y


def descent(x, y, lr=0.004, steps=400):
    pts = [(x, y)]
    for _ in range(steps):
        gx, gy = grad(x, y)
        n = np.hypot(gx, gy)
        if n < 1e-3:
            break
        s = min(1.0, 2.0 / (lr * n))
        x, y = x - lr * gx * s, y - lr * gy * s
        pts.append((x, y))
    return pts


def landscape(kind, W=960, H=480):
    def px(x, y):
        return ((x - LX0) / (LX1 - LX0) * W, (1 - (y / YS - LY0) / (LY1 - LY0)) * H)

    X, Y = np.meshgrid(np.linspace(LX0, LX1, W), np.linspace(LY1, LY0, H) * YS)
    Z = np.log1p(f(X, Y))
    ink = np.zeros((H, W), bool)
    # light hillshade grain from the surface gradient, dithered at half resolution
    gy, gx = np.gradient(Z[::2, ::2])
    slope = np.pi / 2 - np.arctan(np.hypot(gx, gy) * 6)
    aspect = np.arctan2(-gx, gy)
    az, alt = np.radians(315), np.radians(40)
    shade = np.clip(np.sin(alt) * np.sin(slope) + np.cos(alt) * np.cos(slope) * np.cos(az - aspect), 0, 1)
    grain = fs((1 - shade) * (0.22 if kind == "hachure" else 0.28))
    ink |= np.kron(grain, np.ones((2, 2), bool))[:H, :W]
    img = Image.new("1", (W, H), 0)
    d = ImageDraw.Draw(img)
    if kind == "contour":
        band = np.digitize(Z, np.linspace(0.5, Z.max(), 22))
        ink |= (band != np.roll(band, 1, 0)) | (band != np.roll(band, 1, 1))
    else:
        rng = np.random.default_rng(7)
        step = 0.30
        for x in np.arange(LX0 + step / 2, LX1, step):
            for yp in np.arange(LY0 + step * 0.3, LY1, step * 0.6):
                xj, y = x + rng.uniform(-0.08, 0.08), (yp + rng.uniform(-0.05, 0.05)) * YS
                gx_, gy_ = grad(xj, y)
                g = np.hypot(gx_, gy_)
                n = g / (1 + f(xj, y))
                if n < 0.35 or g == 0:
                    continue
                L = 0.10 + 0.22 * min(1.0, (n - 0.35) / 1.6)
                d.line([px(xj, y), px(xj - gx_ / g * L, y - gy_ / g * L)], fill=1, width=2 if n > 1.2 else 1)
        ink |= np.array(img, bool)
    acc_img = Image.new("1", (W, H), 0)
    da = ImageDraw.Draw(acc_img)
    for sx, sy in STARTS:
        pts = [px(x, y) for x, y in descent(sx, sy)]
        da.line(pts, fill=1, width=3, joint="curve")
        x0, y0 = pts[0]
        da.ellipse([x0 - 5, y0 - 5, x0 + 5, y0 + 5], outline=1, width=2)
        xe, ye = pts[-1]
        da.ellipse([xe - 6, ye - 6, xe + 6, ye + 6], fill=1)
    accent = np.array(acc_img, bool)
    return ink & ~accent, accent


TREATMENTS = {"mono": mono, "riso": riso, "duotone": duotone}


def build(spec):
    t = spec["treatment"]
    if t == "external":  # written by design/specimens.py from a real trained network
        return (OUT / f"{spec['id']}-accent.png").exists()
    if t.startswith("generated-"):
        ink, accent = landscape(t.split("-", 1)[1])
    else:
        ink, accent = TREATMENTS[t](spec, SIZES[spec["aspect"]])
    save_mask(ink, OUT / f"{spec['id']}-ink.png")
    acc_path = OUT / f"{spec['id']}-accent.png"
    if accent is not None:
        save_mask(accent, acc_path)
    elif acc_path.exists():
        acc_path.unlink()
    return accent is not None


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    specs = json.loads((HERE / "plates.json").read_text())
    total = 0
    for spec in specs:
        two = build(spec)
        size = sum((OUT / f"{spec['id']}-{k}.png").stat().st_size for k in (["ink", "accent"] if two else ["ink"]))
        total += size
        print(f"  {spec['id']:34s} {spec['treatment']:18s} {'2 inks' if two else '1 ink '}  {size / 1024:5.1f} KB")
    print(f"built {len(specs)} plates, {total / 1024:.0f} KB total")


if __name__ == "__main__":
    main()
