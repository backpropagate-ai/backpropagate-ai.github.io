"""The mark of backpropagate.ai: a small network, three dots, two dots, one dot, with every link present
and every arrow pointing back.

    python3 design/logo.py [Unbounded.ttf]     writes assets/logo/*.svg and favicon.svg

Needs numpy. The name is drawn as outlines when the font file is given (needs fontTools);
Unbounded is free: https://fonts.google.com/specimen/Unbounded. design/render.py makes the PNGs.
"""
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "logo"
INK, GREEN, MINT, IVORY = "#0D3B38", "#2B9A72", "#7FD0A8", "#FFF9E0"
CELADON, PISTACHIO, BUTTER = "#A0DCBB", "#DDEFB4", "#FBE48A"
LEFT, MIDDLE, RIGHT = [(15, 17), (15, 66), (15, 115)], [(80, 38), (80, 94)], (138, 66)
LINKS = [(0, 0, .12), (0, 1, .10), (0, 2, .12), (1, 2, -.12), (1, 1, -.10), (1, 0, -.12)]   # from, to, bow


def dot(p, r, c):
    return f'<circle cx="{p[0]}" cy="{p[1]}" r="{r}" fill="{c}"/>'


def arrow(a, b, ra, rb, bow, width, head, c, gap=3.0):
    """A gently bowed arrow from the edge of dot a to the edge of dot b, with a rounded head."""
    a, b = np.array(a, float), np.array(b, float)
    v = b - a
    n = np.array([-v[1], v[0]]) * bow
    p1, p2 = a + v * .33 + n, a + v * .67 + n
    p0 = a + (p1 - a) / np.hypot(*(p1 - a)) * (ra + gap)
    p3 = b + (p2 - b) / np.hypot(*(p2 - b)) * (rb + gap)
    at = lambda t: (1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * p1 + 3 * (1 - t) * t ** 2 * p2 + t ** 3 * p3
    P = [at(t) for t in np.linspace(0, 1, 41)]
    angle = math.atan2(*(P[-1] - at(.93))[::-1])
    u = np.array([math.cos(angle), math.sin(angle)])
    side = np.array([-u[1], u[0]]) * head * .56
    line = [p for p in P if np.hypot(*(p - P[-1])) > head * .62]
    xy = lambda Q: "L".join(f"{x:.1f} {y:.1f}" for x, y in Q)
    tip = [P[-1], P[-1] - u * head + side, P[-1] - u * head - side]
    return (f'<path d="M{xy(line)}" fill="none" stroke="{c}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M{xy(tip)}Z" fill="{c}" stroke="{c}" stroke-width="{width * .62:.1f}" stroke-linejoin="round"/>')


def network(dots, arrows, weight=1.0):
    r3, r2, r1 = 9.5 * weight ** .4, 12 * weight ** .4, 15.5 * weight ** .4
    s = "".join(arrow(MIDDLE[m], LEFT[i], r2, r3, k, 4.3 * weight, 10.5 * weight ** .7, arrows) for m, i, k in LINKS)
    s += arrow(RIGHT, MIDDLE[0], r1, r2, .16, 6 * weight, 14 * weight ** .7, dots) + arrow(RIGHT, MIDDLE[1], r1, r2, -.16, 6 * weight, 14 * weight ** .7, dots)
    return s + "".join(dot(p, f"{r3:.1f}", dots) for p in LEFT) + "".join(dot(p, f"{r2:.1f}", dots) for p in MIDDLE) + dot(RIGHT, f"{r1:.1f}", dots)


def contour(scale, c):
    t = np.linspace(0, 2 * np.pi, 72, endpoint=False)
    r = 60 * scale * (1 + .13 * np.cos(2 * t - .5) + .075 * np.cos(3 * t + 1.1) * scale ** .5)
    P = np.c_[76 + r * np.cos(t) * 1.12, 68 + r * np.sin(t) * .94]
    M = (P + np.roll(P, -1, 0)) / 2
    return f'<path fill="{c}" d="M{M[-1][0]:.1f} {M[-1][1]:.1f}' + "".join(f"Q{p[0]:.1f} {p[1]:.1f} {m[0]:.1f} {m[1]:.1f}" for p, m in zip(P, M)) + 'Z"/>'


def svg(body, box):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}" fill="none">{body}</svg>\n'


MARK = "1 1 156 130"
ON_LANDSCAPE = (contour(1.16, CELADON) + contour(.98, PISTACHIO) + contour(.90, BUTTER) + contour(.66, IVORY)
                + f'<g transform="translate(20 22) scale(.70)">{network(INK, GREEN, 1.1)}</g>')
badge = lambda ground, dots, arrows, weight=1.2, size=.68: svg(f'<rect width="128" height="128" rx="30" fill="{ground}"/><g transform="translate({64 - 79 * size:.1f} {64 - 66 * size:.1f}) scale({size})">{network(dots, arrows, weight)}</g>', "0 0 128 128")


def name(font):
    """'backpropagate.ai' as outlines, 60 units tall letters on a baseline at y = 88, starting at x = 178."""
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    from fontTools.ttLib import TTFont
    from fontTools.varLib.instancer import instantiateVariableFont
    f = instantiateVariableFont(TTFont(font), {"wght": 700})
    glyphs, cmap, k = f.getGlyphSet(), f.getBestCmap(), 74 / f["head"].unitsPerEm
    x, parts = 178.0, {"a": "", "b": ""}
    for i, ch in enumerate("backpropagate.ai"):
        pen = SVGPathPen(glyphs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
        glyphs[cmap[ord(ch)]].draw(TransformPen(pen, (k, 0, 0, -k, x, 88)))
        parts["a" if i < 13 else "b"] += pen.getCommands()
        x += glyphs[cmap[ord(ch)]].width * k - .045 * 74
    return parts, x


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    files = {"logo-mark.svg": svg(network(INK, GREEN), MARK), "logo-mark-dark.svg": svg(network("#F3F1DC", MINT), MARK), "logo-landscape.svg": svg(ON_LANDSCAPE, "-14 0 182 138"),
             "logo-badge.svg": badge(INK, IVORY, MINT), "logo-badge-light.svg": badge(IVORY, INK, GREEN)}
    if len(sys.argv) > 1:
        (word, end) = name(sys.argv[1])
        for file, ink, green in (("logo-wordmark.svg", INK, GREEN), ("logo-wordmark-dark.svg", "#F3F1DC", MINT)):
            files[file] = svg(network(ink, green) + f'<path fill="{ink}" d="{word["a"]}"/><path fill="{green}" d="{word["b"]}"/>', f"1 1 {end + 4:.0f} 130")
    for file, text in files.items():
        (OUT / file).write_text(text)
    (ROOT / "favicon.svg").write_text(badge(INK, IVORY, MINT, 1.4, .75))
    print("wrote", ", ".join(files), "and favicon.svg")
