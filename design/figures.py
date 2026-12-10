"""Computed plates for backpropagate.ai.

Run from the repo root:  python3 design/figures.py   (needs numpy and contourpy)

Every line in these figures comes from a small, stated computation; nothing is placed by
hand. Each figure is written as inline-able SVG to design/figures/ and styled through CSS
classes (styles.css, "Plates"), so it follows the palette and dark mode. Lines are drawn as
separate elements under one styled group, so where many of them overlap the ink accumulates.

  fig-flow.svg        Figure 2  Gradient descent with momentum from 352 starting points on one
                                landscape of four wells; runs that reach the deepest well in colour.
  fig-landscape.svg   Figure 3  The same landscape in perspective, as a wireframe with hidden
                                lines removed, and a sample of the runs from Figure 2 on its surface.
  fig-simplex.svg     Figure 4  Shannon entropy on the simplex of three outcomes, with 90 paths of
                                softmax(z / T) as the temperature falls from 40 to 0.04.
  fig-sweep.svg       Figure 5  Heavy-ball momentum on an ill-conditioned quadratic, swept over step
                                size and momentum; runs that diverge, eta*lambda >= 2(1 + beta), in colour.
  fig-perceptron.svg  Figure 6  Twenty-four runs of the perceptron rule on one separable sample, each
                                with its own order; every update's boundary is drawn.
"""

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


def fade_mask(mid, w, h, edge=0.06):
    """A horizontal fade, so a plate dissolves into the page at its left and right edges."""
    return (
        f'<defs><linearGradient id="{mid}-g"><stop offset="0" stop-color="#000"/>'
        f'<stop offset="{edge}" stop-color="#fff"/><stop offset="{1 - edge}" stop-color="#fff"/>'
        f'<stop offset="1" stop-color="#000"/></linearGradient>'
        f'<mask id="{mid}"><rect width="{w}" height="{h}" fill="url(#{mid}-g)"/></mask></defs>'
    )


def write(name, parts):
    text = "\n".join(parts)
    (OUT / f"fig-{name}.svg").write_text(text)
    print(f"fig-{name}.svg  {len(text) / 1024:.0f} KB")


# ---------- the landscape shared by Figures 2 and 3 ------------------------------------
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

rng = np.random.default_rng(11)
NX, NY = 32, 11
gx_, gy_ = np.meshgrid(np.linspace(-4.6, 4.6, NX), np.linspace(-1.42, 1.42, NY))
seeds = np.c_[gx_.ravel(), gy_.ravel()] + rng.uniform(-0.5, 0.5, (NX * NY, 2)) * [9.2 / (NX - 1), 2.84 / (NY - 1)]
runs = descend(seeds[:, 0], seeds[:, 1])
basin = np.argmin(np.linalg.norm(runs[:, -1, None, :] - minima[None], axis=2), axis=1)
paths = [trimmed(runs[k], minima[basin[k]]) for k in range(len(seeds))]

# ---------- Figure 2: gradient flow ----------------------------------------------------
W, H = 880, 284
sx = lambda x: (x + XL) / (2 * XL) * W
sy = lambda y: (YL - y) / (2 * YL) * H
to_px = lambda P: np.c_[sx(P[:, 0]), sy(P[:, 1])]

gxs, gys = np.linspace(-XL, XL, 340), np.linspace(-YL, YL, 110)
Z = f(*np.meshgrid(gxs, gys))
levels = Z.min() + 0.03 + (np.quantile(Z, 0.8) - Z.min()) * np.linspace(0, 1, 26) ** 1.5  # denser in the wells
gen = contourpy.contour_generator(gxs, gys, Z)

parts = [
    f'<svg class="fig-svg fig-plate" viewBox="0 0 {W} {H}" role="img" aria-label="Contour lines of a '
    f'landscape with four wells, and {len(seeds)} momentum gradient-descent runs that curve and spiral '
    'into them. Runs reaching the deepest well are drawn in colour.">',
    fade_mask("bp-fade-flow", W, H),
    '<g mask="url(#bp-fade-flow)">',
    '<g class="fig-contours">',
]
for i, lv in enumerate(levels):
    op = 0.12 + 0.38 * (1 - i / (len(levels) - 1))
    for line in gen.lines(lv):
        if len(line) > 3:
            parts.append(f'<polyline style="stroke-opacity:{op:.2f}" points="{pts(rdp(to_px(line), 0.4))}"/>')
parts.append("</g>")
for hit in (False, True):
    parts.append(f'<g class="fig-runs{" hit" if hit else ""}">')
    for k in np.where((basin == deepest) == hit)[0]:
        parts.append(f'<polyline points="{pts(rdp(to_px(paths[k]), 0.45))}"/>')
    parts.append("</g>")
parts.append('<path class="fig-seeds" d="' + "".join(f"M{sx(x):.1f} {sy(y):.1f}h0" for x, y in seeds) + '"/>')
parts.append("</g>")
for i, (x, y) in enumerate(minima):
    parts.append(f'<circle class="{"fig-end" if i == deepest else "fig-min"}" cx="{sx(x):.1f}" cy="{sy(y):.1f}" r="{4.4 if i == deepest else 3.2}"/>')
parts.append("</svg>")
write("flow", parts)

# ---------- Figure 3: the same landscape in perspective --------------------------------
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
    f'<svg class="fig-svg fig-plate" viewBox="0 0 {W3} {H3}" role="img" aria-label="The landscape of '
    'Figure 2 seen in perspective as a wireframe surface with four pits, and descent paths running '
    'over its surface into them; paths that reach the deepest pit are drawn in colour.">',
    '<g class="fig-mesh">',
]
for j in np.linspace(0, NYF - 1, NROW).astype(int):            # lines of constant y
    vis = visible(PX[j], PY[j], np.full(NXF, j))
    op = 0.62 - 0.4 * j / (NYF - 1)
    for a, b in runs_of(vis):
        if b - a > 1:
            parts.append(f'<polyline style="stroke-opacity:{op:.2f}" points="{pts(rdp(np.c_[PX[j, a:b], PY[j, a:b]], 0.25))}"/>')
for i in np.linspace(0, NXF - 1, NCOL).astype(int):            # lines of constant x
    jj = np.arange(NYF)
    vis = visible(PX[:, i], PY[:, i], jj)
    for a, b in runs_of(vis):
        if b - a > 1:
            parts.append(f'<polyline style="stroke-opacity:0.3" points="{pts(rdp(np.c_[PX[a:b, i], PY[a:b, i]], 0.25))}"/>')
parts.append("</g>")
near = np.where(seeds[:, 1] < 0.9)[0]    # runs that start on the visible face, not behind the far edge
pick = np.random.default_rng(2).choice(near, 40, replace=False)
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

# ---------- Figure 4: entropy on the simplex, softmax temperature paths ----------------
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
gen4 = contourpy.contour_generator(gxs, gys, Hn)

parts = [
    f'<svg class="fig-svg" viewBox="0 0 {S} {H4}" role="img" aria-label="A triangle of probability '
    'distributions over three outcomes, with contour lines of entropy and ninety curves running from '
    'the uniform centre to the corners as the softmax temperature falls.">',
    f'<polygon class="fig-frame-tri" points="{pts(V)}"/>',
    '<g class="fig-contours">',
]
for i, lv in enumerate(np.linspace(0.1, 0.98, 12)):
    for line in gen4.lines(lv):
        if len(line) > 3:
            parts.append(f'<polyline style="stroke-opacity:{0.15 + 0.03 * i:.2f}" points="{pts(rdp(line, 0.2))}"/>')
parts.append("</g>")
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

# ---------- Figure 5: a controlled sweep of heavy-ball momentum ------------------------
# f(x, y) = (L1 x^2 + L2 y^2) / 2. Each cell changes one setting: the step size (columns,
# as eta * L1) or the momentum beta (rows). On a quadratic the method converges exactly
# when eta * L1 < 2 (1 + beta); the cells past that boundary diverge and are drawn in colour.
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
        if np.abs(p).max() > R:              # left the cell: stop at the edge
            q = out[-1]
            s = min((R - abs(q[d])) / abs(p[d] - q[d]) for d in (0, 1) if abs(p[d]) > R)
            out.append(q + s * (p - q))
            break
    return np.array(out)


# eight starts on one level set, f = 0.1
ang = np.linspace(0, 2 * np.pi, 8, endpoint=False) + 0.2
STARTS = np.c_[np.sqrt(0.2 / L1) * np.cos(ang), np.sqrt(0.2 / L2) * np.sin(ang)]

parts = [
    f'<svg class="fig-svg fig-plate" viewBox="0 0 {W5} {H5}" role="img" aria-label="A grid of '
    f'{len(ETAS) * len(BETAS)} small panels, step size increasing to the right and momentum '
    'downward, each showing one optimisation run on an elongated bowl; the runs past the stability '
    'boundary fly out of their panels and are drawn in colour.">',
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
        for lv in (0.04, 0.1, 0.2):
            cell.append(f'<ellipse class="fig-cell-contour" cx="{cx:.1f}" cy="{cy:.1f}" rx="{np.sqrt(2 * lv / L1) * k:.1f}" ry="{np.sqrt(2 * lv / L2) * k:.1f}"/>')
        diverged = eta * L1 >= 2 * (1 + beta)
        cell.append(f'<g class="fig-cell-run{" hit" if diverged else ""}">')
        for p0 in STARTS:
            P = heavy_ball(p0, eta, beta)
            cell.append(f'<polyline points="{pts(rdp(np.c_[cx + P[:, 0] * k, cy - P[:, 1] * k], 0.35))}"/>')
        cell.append("</g>")
        parts.append("".join(cell))
parts.append("</svg>")
write("sweep", parts)

# ---------- Figure 6: the perceptron rule, twenty-four presentation orders -------------
W6, H6 = 880, 220
XR, YR = 4.4, 1.1
rng6 = np.random.default_rng(3)
Xd = rng6.uniform([-XR + 0.1, -YR + 0.08], [XR - 0.1, YR - 0.08], (900, 2))
w_true = np.array([0.15, 0.55, 2.4])             # bias, x, y
m = (Xd @ w_true[1:] + w_true[0]) / np.linalg.norm(w_true[1:])
keep = np.abs(m) > 0.16                          # an empty corridor, so the rule has work to do
Xd, lab = Xd[keep][:260], np.sign(m[keep][:260])
A = np.c_[np.ones(len(Xd)), Xd]
s6x = lambda x: (x + XR) / (2 * XR) * W6
s6y = lambda y: (YR - y) / (2 * YR) * H6


def clip_line(w):
    """Endpoints of {w0 + w1 x + w2 y = 0} inside the plotting rectangle."""
    b, a1, a2 = w
    cand = []
    for x in (-XR, XR):
        if abs(a2) > 1e-9 and -YR <= -(b + a1 * x) / a2 <= YR:
            cand.append((x, -(b + a1 * x) / a2))
    for y in (-YR, YR):
        if abs(a1) > 1e-9 and -XR <= -(b + a2 * y) / a1 <= XR:
            cand.append((-(b + a2 * y) / a1, y))
    return cand[:2] if len(cand) >= 2 else None


def line_el(w, op=None):
    seg = clip_line(w)
    if not seg:
        return ""
    (x1, y1), (x2, y2) = seg
    style = f' style="stroke-opacity:{op:.2f}"' if op is not None else ""
    return f'<line{style} x1="{s6x(x1):.1f}" y1="{s6y(y1):.1f}" x2="{s6x(x2):.1f}" y2="{s6y(y2):.1f}"/>'


updates, finals = [], []
for r in range(24):
    w = rng6.normal(0, 0.3, 3)
    hist = []
    for epoch in range(400):
        errors = 0
        for i in rng6.permutation(len(A)):
            if lab[i] * (A[i] @ w) <= 0:
                w = w + 0.2 * lab[i] * A[i]
                hist.append(w.copy())
                errors += 1
        if errors == 0:
            break
    updates += [(i / max(1, len(hist) - 1), h) for i, h in enumerate(hist[:-1])]
    finals.append(w)

parts = [
    f'<svg class="fig-svg fig-plate" viewBox="0 0 {W6} {H6}" role="img" aria-label="A field of two '
    f'classes of points split by an empty corridor; {len(updates)} faint lines from twenty-four '
    'perceptron runs sweep across it, and the twenty-four final lines, each a valid separator, lie '
    'inside the corridor in colour.">',
    fade_mask("bp-fade-perceptron", W6, H6),
    '<g mask="url(#bp-fade-perceptron)">',
]
dots = "".join(f"M{s6x(x):.1f} {s6y(y):.1f}h0" for (x, y), l in zip(Xd, lab) if l > 0)
rings = "".join(f'<circle cx="{s6x(x):.1f}" cy="{s6y(y):.1f}" r="2.1"/>' for (x, y), l in zip(Xd, lab) if l < 0)
parts.append(f'<path class="fig-dots" d="{dots}"/>')
parts.append(f'<g class="fig-rings">{rings}</g>')
parts.append('<g class="fig-planes">' + "".join(line_el(h, op=0.05 + 0.2 * t) for t, h in updates) + "</g>")
parts.append('<g class="fig-planes hit">' + "".join(line_el(w) for w in finals) + "</g>")
parts.append("</g>")
parts.append("</svg>")
write("perceptron", parts)

print(f"flow: {int((basin == deepest).sum())} of {len(seeds)} runs reach the deepest well; "
      f"sweep: {sum(e >= 2 * (1 + b) for e in ETAS for b in BETAS)} cells past the boundary; "
      f"perceptron: {len(updates) + len(finals)} updates over 24 runs")
