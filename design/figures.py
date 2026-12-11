"""Computed plates for backpropagate.ai: one landscape, seen many ways.

Run from the repo root:  python3 design/figures.py   (needs numpy and contourpy)

Every line comes from a small, stated computation; nothing is placed by hand. Each plate is
written as inline-able SVG to design/figures/ and styled through CSS classes (styles.css,
"Plates"), so it follows the palette and dark mode. Plates carry no captions on the page;
each SVG has a <title>, which is its accessible name and its hover tooltip.

Views of one loss landscape L(x, y) (a bowl, a ripple and four wells):
  fig-field.svg      the gradient field -grad L as evenly spaced streamlines (full-bleed band)
  fig-flow.svg       top view: heavy-ball descent from 352 starting points
  fig-landscape.svg  perspective: a wireframe with hidden lines removed, runs on the surface
  fig-saddle.svg     close-up of the saddle between two wells: flow lines parting
  fig-basin.svg      close-up of the deepest basin: momentum runs spiralling in

And two companions:
  fig-simplex.svg    entropy on the probability simplex, with softmax(z / T) paths
  fig-sweep.svg      heavy-ball momentum on a quadratic, swept over step size and momentum

Colour marks one thing per plate: whatever reaches the deepest well (or, in the sweep,
diverges).
"""

import math
from pathlib import Path

import contourpy
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "design" / "figures"
OUT.mkdir(parents=True, exist_ok=True)


# ---------- helpers ------------------------------------------------------------------
def rdp(P, eps):
    """Ramer-Douglas-Peucker simplification of an (n, 2) polyline, tolerance in pixels."""
    if len(P) < 3:
        return P
    keep = np.zeros(len(P), bool)
    keep[[0, -1]] = True
    stack = [(0, len(P) - 1)]
    while stack:
        i, j = stack.pop()
        if j <= i + 1:
            continue
        a, d = P[i], P[j] - P[i]
        seg = P[i + 1:j]
        n = np.hypot(*d)
        dist = np.hypot(*(seg - a).T) if n == 0 else np.abs(d[0] * (seg[:, 1] - a[1]) - d[1] * (seg[:, 0] - a[0])) / n
        k = int(np.argmax(dist))
        if dist[k] > eps:
            m = i + 1 + k
            keep[m] = True
            stack += [(i, m), (m, j)]
    return P[keep]


def pts(P):
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in P)


def runs_of(mask):
    """(start, stop) index pairs of the True stretches in a boolean array."""
    d = np.diff(np.r_[0, mask.astype(int), 0])
    return list(zip(np.where(d == 1)[0], np.where(d == -1)[0]))


def open_svg(w, h, title, cls="fig-svg fig-plate", extra=""):
    return f'<svg class="{cls}" viewBox="0 0 {w} {h}" role="img"{extra}><title>{title}</title>'


def fade(mid, w, h, ex=0.06, ey=0.0):
    """A mask that fades a plate into the page: ex at the left and right, ey at top and bottom."""
    def grad_(gid, x2, y2, e):
        return (f'<linearGradient id="{gid}" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="#000"/>'
                f'<stop offset="{e}" stop-color="#fff"/><stop offset="{1 - e}" stop-color="#fff"/>'
                f'<stop offset="1" stop-color="#000"/></linearGradient>')
    defs = grad_(f"{mid}-x", 1, 0, ex)
    inner = f'<rect width="{w}" height="{h}" fill="url(#{mid}-x)"/>'
    if ey:
        defs += grad_(f"{mid}-y", 0, 1, ey)
        defs += f'<mask id="{mid}-ym"><rect width="{w}" height="{h}" fill="url(#{mid}-y)"/></mask>'
        inner = f'<g mask="url(#{mid}-ym)">{inner}</g>'
    return f'<defs>{defs}<mask id="{mid}">{inner}</mask></defs>'


def write(name, parts):
    text = "\n".join(parts)
    (OUT / f"fig-{name}.svg").write_text(text)
    print(f"fig-{name}.svg  {len(text) / 1024:.0f} KB")


def contour_lines(gen, levels, to_px, op, eps=0.4, cls=None):
    out = [f'<g class="{cls or "fig-contours"}">']
    for i, lv in enumerate(levels):
        for line in gen.lines(lv):
            if len(line) > 3:
                out.append(f'<polyline style="stroke-opacity:{op(i):.2f}" points="{pts(rdp(to_px(line), eps))}"/>')
    out.append("</g>")
    return out


# ---------- the landscape -----------------------------------------------------------
# A gentle quadratic bowl, a low ripple, and four Gaussian wells of different depth.
WELLS = [(-3.3, 0.45, 1.05, 0.75), (-0.7, -0.45, 1.35, 0.85), (1.9, 0.55, 0.95, 0.65), (3.7, -0.5, 0.8, 0.55)]
XL, YL = 4.8, 1.55


def f(x, y):
    z = 0.03 * x**2 + 0.25 * y**2 + 0.06 * np.sin(1.3 * x + 0.4) * np.cos(2.1 * y - 0.3)
    for cx, cy, a, s in WELLS:
        z = z - a * np.exp(-((x - cx) ** 2 + (y - cy) ** 2) / (2 * s * s))
    return z


def grad(x, y, h=1e-4):
    return (f(x + h, y) - f(x - h, y)) / (2 * h), (f(x, y + h) - f(x, y - h)) / (2 * h)


def descend(x, y, lr=0.032, beta=0.86, steps=1100):
    """Heavy-ball momentum, vectorised over starting points. Returns (runs, steps + 1, 2)."""
    x, y = np.asarray(x, float).copy(), np.asarray(y, float).copy()
    vx, vy = np.zeros_like(x), np.zeros_like(y)
    out = [np.c_[x, y]]
    for _ in range(steps):
        gx, gy = grad(x, y)
        vx, vy = beta * vx - lr * gx, beta * vy - lr * gy
        x, y = x + vx, y + vy
        out.append(np.c_[x, y])
    return np.stack(out, 1)


def trimmed(run, end=None, r=0.05):
    """Stop a run where it first arrives within r of its minimum (or comes to rest)."""
    if end is not None:
        near = np.where(np.linalg.norm(run - end, axis=1) < r)[0]
        if len(near):
            return np.r_[run[: near[0] + 1], end[None]]
    speed = np.linalg.norm(np.diff(run, axis=0), axis=1)
    still = np.where(speed < 3e-4)[0]
    return run[: (still[0] + 2) if len(still) else len(run)]


# the minima: plain gradient descent from each well's centre
minima = descend([w[0] for w in WELLS], [w[1] for w in WELLS], lr=0.02, beta=0.0, steps=4000)[:, -1]
deepest = int(np.argmin(f(minima[:, 0], minima[:, 1])))


def settle(x, y, lr=0.05, steps=3000):
    """Index of the minimum that plain gradient flow from (x, y) reaches."""
    x, y = np.array(x, float), np.array(y, float)
    for _ in range(steps):
        gx, gy = grad(x, y)
        x, y = x - lr * gx, y - lr * gy
    return np.argmin(np.hypot(x[:, None] - minima[None, :, 0], y[:, None] - minima[None, :, 1]), axis=1)


def streamlines(x0, x1, y1, w, h, dsep, dtest, seed, minlen=10, mstop=0.02):
    """Evenly spaced streamlines of -grad L in a window (x0..x1 wide, top edge y1), in pixels.

    A simplified Jobard-Lefer: candidate seeds are tried in random order; a seed must be at
    least dsep from every accepted line, and a line stops when it comes within dtest of one.
    Each line is traced uphill and downhill from its seed and ordered downhill.
    """
    k = w / (x1 - x0)
    GXp, GYp = grad(*np.meshgrid(x0 + np.arange(w + 2) / k, y1 - np.arange(h + 2) / k))
    FU, FV = -GXp, GYp                       # downhill, in screen coordinates (y down)
    occ = {}

    def sample(px, py):
        i, j = int(px), int(py)
        if i < 0 or j < 0 or i > w or j > h:
            return 0.0, 0.0
        a, b = px - i, py - j
        u = (FU[j, i] * (1 - a) + FU[j, i + 1] * a) * (1 - b) + (FU[j + 1, i] * (1 - a) + FU[j + 1, i + 1] * a) * b
        v = (FV[j, i] * (1 - a) + FV[j, i + 1] * a) * (1 - b) + (FV[j + 1, i] * (1 - a) + FV[j + 1, i + 1] * a) * b
        return u, v

    def near(px, py, d):
        ci, cj, d2 = int(px // dsep), int(py // dsep), d * d
        for a in (ci - 1, ci, ci + 1):
            for b in (cj - 1, cj, cj + 1):
                for qx, qy in occ.get((a, b), ()):
                    if (qx - px) ** 2 + (qy - py) ** 2 < d2:
                        return True
        return False

    def trace(px, py, sign):
        out = []
        for _ in range(3000):
            if not (0 <= px <= w and 0 <= py <= h) or near(px, py, dtest):
                break
            u, v = sample(px, py)
            m = math.hypot(u, v)
            if m < mstop:
                break
            out.append((px, py))
            u2, v2 = sample(px + 0.5 * sign * u / m, py + 0.5 * sign * v / m)
            m2 = math.hypot(u2, v2)
            if m2 < 1e-9:
                break
            px, py = px + sign * u2 / m2, py + sign * v2 / m2
        return out

    rng_ = np.random.default_rng(seed)
    cand = [(x + rng_.uniform(-2, 2), y + rng_.uniform(-2, 2)) for x in np.arange(3, w, dsep) for y in np.arange(3, h, dsep)]
    lines = []
    for idx in rng_.permutation(len(cand)):
        sx0, sy0 = cand[idx]
        if near(sx0, sy0, dsep):
            continue
        back, fwd = trace(sx0, sy0, -1)[::-1], trace(sx0, sy0, +1)
        L = back[:-1] + fwd if back and fwd else (back or fwd)
        if len(L) < minlen:
            continue
        for qx, qy in L:
            occ.setdefault((int(qx // dsep), int(qy // dsep)), []).append((qx, qy))
        lines.append((np.array(L), (x0 + sx0 / k, y1 - sy0 / k)))
    return lines, k


def chevrons(L, every=90, size=3.2, phase=0.5):
    """Small arrowheads along a downhill-ordered polyline, one every `every` pixels."""
    seg = np.hypot(*np.diff(L, axis=0).T)
    s = np.r_[0, np.cumsum(seg)]
    d = []
    for at in np.arange(every * phase, s[-1] - 6, every):
        i = int(np.searchsorted(s, at))
        i = min(max(i, 1), len(L) - 2)
        t = L[i + 1] - L[i - 1]
        t /= np.hypot(*t) or 1
        n = np.array([-t[1], t[0]])
        p = L[i]
        a, b = p - size * t + 0.7 * size * n, p - size * t - 0.7 * size * n
        d.append(f"M{a[0]:.1f} {a[1]:.1f}L{p[0]:.1f} {p[1]:.1f}L{b[0]:.1f} {b[1]:.1f}")
    return "".join(d)


# heavy-ball runs from a jittered grid, shared by the top view and the perspective
rng = np.random.default_rng(11)
NX, NY = 32, 11
gx_, gy_ = np.meshgrid(np.linspace(-4.6, 4.6, NX), np.linspace(-1.42, 1.42, NY))
seeds = np.c_[gx_.ravel(), gy_.ravel()] + rng.uniform(-0.5, 0.5, (NX * NY, 2)) * [9.2 / (NX - 1), 2.84 / (NY - 1)]
runs = descend(seeds[:, 0], seeds[:, 1])
basin = np.argmin(np.linalg.norm(runs[:, -1, None, :] - minima[None], axis=2), axis=1)
paths = [trimmed(runs[k], minima[basin[k]]) for k in range(len(seeds))]

# ---------- the field: a full-bleed band of streamlines ---------------------------------
WB, HB = 1600, 200
lines, KB = streamlines(-XL, XL, HB / 2 / (WB / (2 * XL)), WB, HB, dsep=8.0, dtest=3.4, seed=4)
lb = settle([s[0] for _, s in lines], [s[1] for _, s in lines])
rng_ch = np.random.default_rng(6)        # staggers the arrowheads so they do not line up
parts = [
    open_svg(WB, HB, "The gradient field of one loss landscape, drawn as evenly spaced streamlines "
             "that run downhill into four wells; the lines that drain into the deepest well are in colour.",
             cls="fig-svg fig-band", extra=' preserveAspectRatio="xMidYMid slice"'),
    fade("bp-fade-field", WB, HB, ex=0.05, ey=0.18),
    '<g mask="url(#bp-fade-field)">',
]
for hit in (False, True):
    group, chev = [f'<g class="fig-streams{" hit" if hit else ""}">'], []
    for (L, _), b in zip(lines, lb):
        if (b == deepest) != hit:
            continue
        group.append(f'<polyline points="{pts(rdp(L, 0.35))}"/>')
        chev.append(chevrons(L, phase=rng_ch.uniform(0.15, 1.0)))
    group.append(f'<path class="fig-chev" d="{"".join(chev)}"/>')
    group.append("</g>")
    parts += group
y_top = HB / 2 / KB
for i, (x, y) in enumerate(minima):
    if abs(y) < y_top:
        parts.append(f'<circle class="{"fig-end" if i == deepest else "fig-min"}" cx="{(x + XL) * KB:.1f}" cy="{(y_top - y) * KB:.1f}" r="{4 if i == deepest else 3}"/>')
parts.append("</g></svg>")
write("field", parts)

# ---------- top view: heavy-ball descent from 352 starting points -----------------------
W, H = 880, 284
sx = lambda x: (x + XL) / (2 * XL) * W
sy = lambda y: (YL - y) / (2 * YL) * H
to_px = lambda P: np.c_[sx(P[:, 0]), sy(P[:, 1])]

gxs, gys = np.linspace(-XL, XL, 340), np.linspace(-YL, YL, 110)
Z = f(*np.meshgrid(gxs, gys))
levels = Z.min() + 0.03 + (np.quantile(Z, 0.8) - Z.min()) * np.linspace(0, 1, 26) ** 1.5  # denser in the wells
parts = [
    open_svg(W, H, f"Top view of the landscape: contour lines, and {len(seeds)} gradient-descent runs with "
             "momentum curving and spiralling into the four wells; runs that reach the deepest well are in colour."),
    fade("bp-fade-flow", W, H),
    '<g mask="url(#bp-fade-flow)">',
]
parts += contour_lines(contourpy.contour_generator(gxs, gys, Z), levels, to_px, lambda i: 0.12 + 0.38 * (1 - i / 25))
for hit in (False, True):
    parts.append(f'<g class="fig-runs{" hit" if hit else ""}">')
    for k in np.where((basin == deepest) == hit)[0]:
        parts.append(f'<polyline points="{pts(rdp(to_px(paths[k]), 0.5))}"/>')
    parts.append("</g>")
parts.append('<path class="fig-seeds" d="' + "".join(f"M{sx(x):.1f} {sy(y):.1f}h0" for x, y in seeds) + '"/>')
parts.append("</g>")
for i, (x, y) in enumerate(minima):
    parts.append(f'<circle class="{"fig-end" if i == deepest else "fig-min"}" cx="{sx(x):.1f}" cy="{sy(y):.1f}" r="{4.4 if i == deepest else 3.2}"/>')
parts.append("</svg>")
write("flow", parts)

# ---------- perspective: a wireframe with hidden lines removed --------------------------
# An oblique view from the front and above. Hidden lines are removed with a floating
# horizon: rows are swept from front to back, and a point is drawn only if it lies above
# everything in front of it on screen.
W3 = 880
NXF, NYF = 720, 300                      # fine sampling, for visibility
NROW, NCOL = 34, 84                      # lines actually drawn
xs3 = np.linspace(-XL, XL, NXF)
ys3 = np.linspace(-YL, YL, NYF)          # j = 0 is the front edge
UX, SHEAR, BASE, DEPTH, KZ = 0.88 * W3 / (2 * XL), 56, 304, 238, 60


def project(x, y):
    t = (y + YL) / (2 * YL)
    return 24 + (x + XL) * UX + t * SHEAR, BASE - t * DEPTH - KZ * f(x, y), t


PX, PY, _ = project(xs3[None, :], ys3[:, None])
H3 = int(PY.max() + 8)                   # crop to the drawing
cols = np.linspace(PX.min() - 1, PX.max() + 1, 2200)
horizon = np.empty((NYF, cols.size))
front = np.full(cols.size, np.inf)
for j in range(NYF):
    horizon[j] = front                   # the upper edge of everything in front of row j
    front = np.minimum(front, np.interp(cols, PX[j], PY[j], left=np.inf, right=np.inf))


def visible(px, py, j):
    """True where (px, py) on row j is not covered by the surface in front of it."""
    ci = np.clip(np.rint((np.asarray(px) - cols[0]) / (cols[1] - cols[0])).astype(int), 0, cols.size - 1)
    return np.asarray(py) <= horizon[np.clip(j, 0, NYF - 1), ci] + 0.6


parts = [
    open_svg(W3, H3, "The same landscape in perspective: a wireframe surface with four pits, hidden lines "
             "removed, and forty descent runs traced over it; runs that reach the deepest pit are in colour."),
    '<g class="fig-mesh">',
]
for j in np.linspace(0, NYF - 1, NROW).astype(int):            # lines of constant y
    vis = visible(PX[j], PY[j], np.full(NXF, j))
    op = 0.62 - 0.4 * j / (NYF - 1)
    for a, b in runs_of(vis):
        if b - a > 1:
            parts.append(f'<polyline style="stroke-opacity:{op:.2f}" points="{pts(rdp(np.c_[PX[j, a:b], PY[j, a:b]], 0.25))}"/>')
for i in np.linspace(0, NXF - 1, NCOL).astype(int):            # lines of constant x
    vis = visible(PX[:, i], PY[:, i], np.arange(NYF))
    for a, b in runs_of(vis):
        if b - a > 1:
            parts.append(f'<polyline style="stroke-opacity:0.3" points="{pts(rdp(np.c_[PX[a:b, i], PY[a:b, i]], 0.25))}"/>')
parts.append("</g>")
near_face = np.where(seeds[:, 1] < 0.9)[0]  # runs that start on the visible face, not behind the far edge
pick = np.random.default_rng(2).choice(near_face, 40, replace=False)
for hit in (False, True):
    parts.append(f'<g class="fig-surface-runs{" hit" if hit else ""}">')
    for k in pick[(basin[pick] == deepest) == hit]:
        P = paths[k]
        P = P[(np.abs(P[:, 0]) <= XL) & (np.abs(P[:, 1]) <= YL)]
        px, py, t = project(P[:, 0], P[:, 1])
        vis = visible(px, py, (t * (NYF - 1)).astype(int))
        for a, b in runs_of(vis):
            if b - a > 1:
                parts.append(f'<polyline points="{pts(rdp(np.c_[px[a:b], py[a:b]], 0.3))}"/>')
    parts.append("</g>")
for i, (x, y) in enumerate(minima):
    px, py, t = project(x, y)
    if visible(np.array([px]), np.array([py]), int(t * (NYF - 1)))[0]:
        parts.append(f'<circle class="{"fig-end" if i == deepest else "fig-min"}" cx="{px:.1f}" cy="{py:.1f}" r="{4.4 if i == deepest else 3.2}"/>')
parts.append("</svg>")
write("landscape", parts)

# ---------- close-up: the saddle between the two left wells -----------------------------
sgx, sgy = np.meshgrid(np.linspace(-2.9, -1.0, 381), np.linspace(-0.7, 0.9, 321))
i0 = np.unravel_index(np.argmin(np.hypot(*grad(sgx, sgy))), sgx.shape)
sad = np.array([sgx[i0], sgy[i0]])
for _ in range(30):                      # Newton on grad L = 0
    h = 1e-4
    Hm = np.array([[(grad(sad[0] + h, sad[1])[a] - grad(sad[0] - h, sad[1])[a]) / (2 * h),
                    (grad(sad[0], sad[1] + h)[a] - grad(sad[0], sad[1] - h)[a]) / (2 * h)] for a in (0, 1)])
    sad = sad - np.linalg.solve(Hm, np.array(grad(*sad)))
assert np.linalg.det(Hm) < 0, "not a saddle"
WS, HS = 260, 330
hxS = 0.95
kS = WS / (2 * hxS)
x0S, y1S = sad[0] - hxS, sad[1] + HS / 2 / kS
lines, _ = streamlines(x0S, sad[0] + hxS, y1S, WS, HS, dsep=6.0, dtest=2.6, seed=9, minlen=8, mstop=0.004)
lb = settle([s[0] for _, s in lines], [s[1] for _, s in lines])
gxs, gys = np.linspace(x0S, x0S + WS / kS, 200), np.linspace(y1S - HS / kS, y1S, 250)
Zs = f(*np.meshgrid(gxs, gys))
toS = lambda P: np.c_[(P[:, 0] - x0S) * kS, (y1S - P[:, 1]) * kS]
fs = float(f(*sad))
parts = [
    open_svg(WS, HS, "Close-up of the saddle between two wells: contour lines cross at the saddle point, and "
             "the flow lines part on either side of it; lines that drain into the deepest well are in colour.",
             cls="fig-svg"),
    fade("bp-fade-saddle", WS, HS, ex=0.1, ey=0.1),
    '<g mask="url(#bp-fade-saddle)">',
]
lv = np.quantile(Zs, np.linspace(0.03, 0.97, 18))
genS = contourpy.contour_generator(gxs, gys, Zs)
parts += contour_lines(genS, lv, toS, lambda i: 0.22, eps=0.3)
parts += contour_lines(genS, [fs], toS, lambda i: 0.6, eps=0.3, cls="fig-contours critical")
for hit in (False, True):
    parts.append(f'<g class="fig-streams{" hit" if hit else ""}">')
    for (L, _), b in zip(lines, lb):
        if (b == deepest) == hit:
            parts.append(f'<polyline points="{pts(rdp(L, 0.3))}"/>')
    parts.append("</g>")
parts.append("</g>")
parts.append(f'<circle class="fig-start" cx="{WS / 2:.1f}" cy="{(y1S - sad[1]) * kS:.1f}" r="3.6"/>')
parts.append("</svg>")
write("saddle", parts)

# ---------- close-up: the deepest basin -------------------------------------------------
mx, my = minima[deepest]
WC, HC = 880, 300
hxC = 1.75
kC = WC / (2 * hxC)
hyC = HC / 2 / kC
rngc = np.random.default_rng(8)
cgx, cgy = np.meshgrid(np.linspace(mx - 0.97 * hxC, mx + 0.97 * hxC, 28), np.linspace(my - 0.94 * hyC, my + 0.94 * hyC, 9))
cs = np.c_[cgx.ravel(), cgy.ravel()] + rngc.uniform(-0.5, 0.5, (252, 2)) * [2 * hxC / 27, 2 * hyC / 8]
cr = descend(cs[:, 0], cs[:, 1])
cb = np.argmin(np.linalg.norm(cr[:, -1, None, :] - minima[None], axis=2), axis=1)
toC = lambda P: np.c_[(P[:, 0] - mx + hxC) * kC, (my + hyC - P[:, 1]) * kC]
gxs, gys = np.linspace(mx - hxC, mx + hxC, 360), np.linspace(my - hyC, my + hyC, 130)
Zc = f(*np.meshgrid(gxs, gys))
lv = Zc.min() + 0.004 + (np.quantile(Zc, 0.97) - Zc.min()) * np.linspace(0, 1, 34) ** 1.8
parts = [
    open_svg(WC, HC, f"Close-up of the deepest well: dense contour rings, and {len(cs)} momentum runs "
             "spiralling into its minimum; the last turns of every run that arrives are in colour, so they build up like a long exposure."),
    fade("bp-fade-basin", WC, HC),
    '<g mask="url(#bp-fade-basin)">',
]
parts += contour_lines(contourpy.contour_generator(gxs, gys, Zc), lv, toC, lambda i: 0.1 + 0.3 * (1 - i / 33), eps=0.4)
approach, core = [], []
for k in range(len(cs)):
    P = trimmed(cr[k], minima[cb[k]], r=0.03)
    inwin = (np.abs(P[:, 0] - mx) < 1.08 * hxC) & (np.abs(P[:, 1] - my) < 1.15 * hyC)
    if cb[k] == deepest:
        cut = np.where(np.linalg.norm(P - minima[deepest], axis=1) < 0.22)[0]
        c0 = cut[0] if len(cut) else len(P)
        for a, b in runs_of(inwin[: c0 + 1]):
            if b - a > 1:
                approach.append(rdp(toC(P[a:b]), 0.7))
        if c0 < len(P) - 1:
            core.append(rdp(toC(P[c0:c0 + 140]), 0.6))
    else:
        for a, b in runs_of(inwin):
            if b - a > 1:
                approach.append(rdp(toC(P[a:b]), 0.7))
parts.append('<g class="fig-runs">' + "".join(f'<polyline points="{pts(P)}"/>' for P in approach) + "</g>")
parts.append('<g class="fig-runs hit core">' + "".join(f'<polyline points="{pts(P)}"/>' for P in core) + "</g>")
parts.append('<path class="fig-seeds" d="' + "".join(f"M{p[0]:.1f} {p[1]:.1f}h0" for p in toC(cs)) + '"/>')
parts.append("</g>")
parts.append(f'<circle class="fig-end" cx="{WC / 2:.1f}" cy="{HC / 2:.1f}" r="4.4"/>')
parts.append("</svg>")
write("basin", parts)

# ---------- companion: entropy on the simplex, softmax temperature paths ----------------
S = 300
V = np.array([[S / 2, 12], [12, 12 + (S - 24) * np.sqrt(3) / 2], [S - 12, 12 + (S - 24) * np.sqrt(3) / 2]])
H4 = int(round(V[1, 1] + 12))
gxs, gys = np.linspace(0, S, 420), np.linspace(0, H4, 380)
GX, GY = np.meshgrid(gxs, gys)
T = np.array([[V[0, 0] - V[2, 0], V[1, 0] - V[2, 0]], [V[0, 1] - V[2, 1], V[1, 1] - V[2, 1]]])
l12 = np.linalg.solve(T, np.stack([GX.ravel() - V[2, 0], GY.ravel() - V[2, 1]]))
bary = np.stack([l12[0], l12[1], 1 - l12[0] - l12[1]])
inside = (bary > -1e-9).all(0)
pb = np.clip(bary, 1e-12, 1)
Hn = (-(pb * np.log(pb)).sum(0) / np.log(3)).reshape(GX.shape)
Hn = np.ma.masked_where(~inside.reshape(GX.shape), Hn)
parts = [
    open_svg(S, H4, "The probability simplex of three outcomes, with contour lines of entropy and ninety "
             "softmax paths running from the uniform centre to the corners as the temperature falls from 40 to 0.04.",
             cls="fig-svg"),
    f'<polygon class="fig-frame-tri" points="{pts(V)}"/>',
]
parts += contour_lines(contourpy.contour_generator(gxs, gys, Hn), np.linspace(0.1, 0.98, 12), lambda P: P,
                       lambda i: 0.15 + 0.03 * i, eps=0.2)
rng4 = np.random.default_rng(5)
temps = np.geomspace(40, 0.04, 260)
tpaths = []
for k in range(90):
    z = rng4.normal(0, 1.0, 3)
    a = z[None] / temps[:, None]
    p = np.exp(a - a.max(1, keepdims=True))
    tpaths.append(rdp((p / p.sum(1, keepdims=True)) @ V, 0.2))
parts.append('<g class="fig-runs">' + "".join(f'<polyline points="{pts(P)}"/>' for P in tpaths[1:]) + "</g>")
parts.append(f'<polyline class="fig-path thin" points="{pts(tpaths[0])}"/>')
c = V.mean(0)
parts.append(f'<circle class="fig-start" cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="3.4"/>')
for v in V:
    parts.append(f'<circle class="fig-min" cx="{v[0]:.1f}" cy="{v[1]:.1f}" r="2.6"/>')
parts.append("</svg>")
write("simplex", parts)

# ---------- companion: a controlled sweep of heavy-ball momentum ------------------------
# L(x, y) = (L1 x^2 + L2 y^2) / 2. Each panel changes one setting: the step size (columns,
# as eta * L1) or the momentum beta (rows). On a quadratic the method converges exactly
# when eta * L1 < 2 (1 + beta); the panels past that boundary diverge and are in colour.
L1, L2 = 1.0, 0.3
ETAS = [0.25, 0.55, 0.85, 1.15, 1.45, 1.75, 2.05, 2.35, 2.65, 2.95, 3.25, 3.55, 3.85]
BETAS = [0.0, 0.3, 0.6, 0.85]
CELL, GAP, LEFT, TOPM, R = 58, 6, 52, 24, 1.25
W5 = LEFT + len(ETAS) * CELL + (len(ETAS) - 1) * GAP + 6
H5 = TOPM + len(BETAS) * CELL + (len(BETAS) - 1) * GAP + 4


def heavy_ball(p0, eta, beta, steps=45):
    p, v, out = np.array(p0, float), np.zeros(2), []
    for _ in range(steps):
        out.append(p.copy())
        v = beta * v - eta * np.array([L1, L2]) * p
        p = p + v
        if np.abs(p).max() > R:              # left the panel: stop at the edge
            q = out[-1]
            s = min((R - abs(q[d])) / abs(p[d] - q[d]) for d in (0, 1) if abs(p[d]) > R)
            out.append(q + s * (p - q))
            break
    return np.array(out)


ang = np.linspace(0, 2 * np.pi, 7, endpoint=False) + 0.2        # seven starts on one level set
STARTS = np.c_[np.sqrt(0.2 / L1) * np.cos(ang), np.sqrt(0.2 / L2) * np.sin(ang)]
parts = [
    open_svg(W5, H5, f"A sweep of {len(ETAS) * len(BETAS)} panels: gradient descent with momentum on an elongated "
             "bowl, step size increasing to the right and momentum downward, seven runs per panel; the panels past "
             "the stability boundary, where the runs fly apart, are in colour."),
    f'<text class="fig-axis" x="{LEFT - 8}" y="{TOPM - 9}" text-anchor="end">ηλ</text>',
]
for c_, eta in enumerate(ETAS):
    parts.append(f'<text class="fig-axis" x="{LEFT + c_ * (CELL + GAP) + CELL / 2:.1f}" y="{TOPM - 9}" text-anchor="middle">{eta:g}</text>')
for r_, beta in enumerate(BETAS):
    y0 = TOPM + r_ * (CELL + GAP)
    parts.append(f'<text class="fig-axis" x="{LEFT - 8}" y="{y0 + CELL / 2 + 3:.1f}" text-anchor="end">β {beta:g}</text>')
    for c_, eta in enumerate(ETAS):
        x0 = LEFT + c_ * (CELL + GAP)
        cx, cy, k = x0 + CELL / 2, y0 + CELL / 2, CELL / (2 * R)
        cell = [f'<rect class="fig-cell" x="{x0}" y="{y0}" width="{CELL}" height="{CELL}"/>']
        for lv_ in (0.04, 0.1, 0.2):
            cell.append(f'<ellipse class="fig-cell-contour" cx="{cx:.1f}" cy="{cy:.1f}" rx="{np.sqrt(2 * lv_ / L1) * k:.1f}" ry="{np.sqrt(2 * lv_ / L2) * k:.1f}"/>')
        cell.append(f'<g class="fig-cell-run{" hit" if eta * L1 >= 2 * (1 + beta) else ""}">')
        for p0 in STARTS:
            P = heavy_ball(p0, eta, beta)
            cell.append(f'<polyline points="{pts(rdp(np.c_[cx + P[:, 0] * k, cy - P[:, 1] * k], 0.4))}"/>')
        cell.append("</g>")
        parts.append("".join(cell))
parts.append("</svg>")
write("sweep", parts)

# ---------- the wheel: the group's loop, one step a month -------------------------------
# Five stations on a ring, read clockwise from the top. Thirty ticks are the days of a month.
# The five chords join each step to the steps two away, after the combinatorial wheels of
# Ramon Llull's Ars magna; the arcs carry the order. At the centre, the update itself:
# momentum descent on an elongated bowl, spiralling into its minimum.
WW, WH, WCX, WCY, WR = 660, 520, 330, 262, 196
STEPS = [("1", "forward", "ŷ = f(x; w)"), ("2", "loss", "L(ŷ, y)"), ("3", "backward", "∂L/∂w"),
         ("4", "update", "w ← w − η ∂L/∂w"), ("5", "step", "t ← t + 1")]
HIT = 2                                                    # backward: where the gradients come in


def on_ring(deg, r=WR):
    a = math.radians(deg)
    return WCX + r * math.cos(a), WCY + r * math.sin(a)


angles = [-90 + 72 * k for k in range(5)]
parts = [open_svg(WW, WH, "The loop the group runs, drawn as a wheel: forward, loss, backward, update and step, "
                  "one turn a month, with a descent spiralling into a minimum at the centre.",
                  cls="fig-svg fig-wheel")]
ticks = []
for d in range(30):
    a = -90 + 12 * d
    x1, y1 = on_ring(a, WR - 6)
    x2, y2 = on_ring(a, WR - (13 if d % 6 == 0 else 10))
    ticks.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}"/>')
parts.append(f'<g class="wh-tick">{"".join(ticks)}</g>')
chords = []
for k in range(5):
    (x1, y1), (x2, y2) = on_ring(angles[k]), on_ring(angles[(k + 2) % 5])
    chords.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}"/>')
parts.append(f'<g class="wh-chord">{"".join(chords)}</g>')
GAP_DEG = 8
for k in range(5):
    a0, a1 = angles[k] + GAP_DEG, angles[k] + 72 - GAP_DEG
    (x0, y0), (x1, y1) = on_ring(a0), on_ring(a1)
    # an open chevron at the end of the arc, pointing along the direction of travel
    t = math.radians(a1 + 90)
    n = math.radians(a1)
    tip = np.array([x1, y1])
    back = tip - 9 * np.array([math.cos(t), math.sin(t)])
    side = 4.2 * np.array([math.cos(n), math.sin(n)])
    head = f'M{back[0] + side[0]:.1f},{back[1] + side[1]:.1f} L{tip[0]:.1f},{tip[1]:.1f} L{back[0] - side[0]:.1f},{back[1] - side[1]:.1f}'
    hit = " hit" if k == HIT else ""
    parts.append(f'<path class="wh-arc{hit}" d="M{x0:.1f},{y0:.1f} A{WR},{WR} 0 0 1 {x1:.1f},{y1:.1f} {head}"/>')
for k, (num, name, mth) in enumerate(STEPS):
    x, y = on_ring(angles[k])
    parts.append(f'<circle class="wh-dot{" hit" if k == HIT else ""}" cx="{x:.1f}" cy="{y:.1f}" r="5.5"/>')
    c = math.cos(math.radians(angles[k]))
    lx, ly = on_ring(angles[k], WR + 20)
    if abs(c) < 0.2:                                       # the top station: label above
        anchor, ly = "middle", ly - 30
    else:
        anchor = "start" if c > 0 else "end"
        ly = ly - 8 if math.sin(math.radians(angles[k])) < 0 else ly + 6
    parts.append(f'<text class="wh-label" x="{lx:.1f}" y="{ly:.1f}" text-anchor="{anchor}">'
                 f'<tspan class="wh-num">{num}</tspan> <tspan class="wh-name">{name}</tspan>'
                 f'<tspan class="wh-math" x="{lx:.1f}" dy="22">{mth}</tspan></text>')
# the centre: L = (x'^2 + 4 y'^2) / 2 in a frame turned by 25 degrees, five level sets
rot = math.radians(-25)
Rm = np.array([[math.cos(rot), -math.sin(rot)], [math.sin(rot), math.cos(rot)]])
core = ['<g class="wh-core">']
for s_ in (0.25, 0.45, 0.65, 0.85, 1.0):
    core.append(f'<ellipse cx="{WCX}" cy="{WCY}" rx="{50 * s_:.1f}" ry="{25 * s_:.1f}" '
                f'transform="rotate({math.degrees(rot):.0f} {WCX} {WCY})"/>')
core.append("</g>")
parts += core
A = np.array([1.0, 4.0]) / 2500
p, v, P = np.array([-46.0, 8.0]), np.zeros(2), []
for _ in range(60):
    P.append(p.copy())
    v = 0.55 * v - 330 * A * p
    p = p + v
P = np.array(P) @ Rm.T + [WCX, WCY]
parts.append(f'<polyline class="wh-path" points="{pts(P)}"/>')
parts.append(f'<circle class="wh-min" cx="{WCX}" cy="{WCY}" r="2.6"/>')
parts.append("</svg>")
write("wheel", parts)

print(f"saddle at ({sad[0]:.2f}, {sad[1]:.2f}), L = {fs:.3f}; "
      f"{int((basin == deepest).sum())} of {len(seeds)} top-view runs reach the deepest well")
