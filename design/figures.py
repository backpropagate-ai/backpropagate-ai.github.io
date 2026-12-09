"""Vector figures from one real, small neural network ("reference experiment 00").

Run from the repo root:  python3 design/figures.py   (needs numpy and contourpy)

Trains a 2-16-16-1 tanh MLP on two moons with full-batch gradient descent with momentum
(seeded, so the run is reproducible) and writes inline-able SVG to design/figures/:

  fig-loss-landscape.svg     log-loss contours on the plane of the top two principal
                             directions of the weight trajectory (Li et al. 2018), with the
                             actual optimisation path
  fig-decision-boundary.svg  the data, probability contours, and the learned p = 0.5 boundary

Colours are CSS classes (see styles.css, "Figures"), so the figures follow the palette and
dark mode. Nothing is hand-placed; every line is computed from the trained network.
"""

from pathlib import Path

import contourpy
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "design" / "figures"
OUT.mkdir(parents=True, exist_ok=True)
rng = np.random.default_rng(7)

# ---------- data: two moons --------------------------------------------------------
n = 400
t = rng.uniform(0, np.pi, n // 2)
X = np.r_[np.c_[np.cos(t), np.sin(t)], np.c_[1 - np.cos(t), 0.5 - np.sin(t)]] + rng.normal(0, 0.12, (n, 2))
X = (X - X.mean(0)) / X.std(0)
y = np.r_[np.zeros(n // 2), np.ones(n // 2)]

# ---------- model: 2-16-16-1, tanh hidden units, logistic output ---------------------
sizes = [2, 16, 16, 1]
shapes = []
for i in range(3):
    shapes += [(sizes[i], sizes[i + 1]), (sizes[i + 1],)]


def unpack(theta):
    out, k = [], 0
    for s in shapes:
        m = int(np.prod(s))
        out.append(theta[k:k + m].reshape(s))
        k += m
    return out


def forward(theta, Xb):
    W1, b1, W2, b2, W3, b3 = unpack(theta)
    h1 = np.tanh(Xb @ W1 + b1)
    h2 = np.tanh(h1 @ W2 + b2)
    return h1, h2, (h2 @ W3 + b3)[:, 0]


def loss_of(theta):
    z = forward(theta, X)[2]
    return np.mean(np.logaddexp(0, z) - y * z)


def grad(theta):
    W1, b1, W2, b2, W3, b3 = unpack(theta)
    h1, h2, z = forward(theta, X)
    dz = (1 / (1 + np.exp(-z)) - y)[:, None] / n
    dh2 = (dz @ W3.T) * (1 - h2**2)
    dh1 = (dh2 @ W2.T) * (1 - h1**2)
    gs = (X.T @ dh1, dh1.sum(0), h1.T @ dh2, dh2.sum(0), h2.T @ dz, dz.sum(0))
    return np.concatenate([g.ravel() for g in gs])


theta = np.concatenate([rng.normal(0, 1 / np.sqrt(s[0]), s).ravel() if len(s) == 2 else np.zeros(s) for s in shapes])
vel = np.zeros_like(theta)
traj = [theta.copy()]
for step in range(4000):
    vel = 0.9 * vel - 0.5 * grad(theta)
    theta = theta + vel
    if step % 20 == 0:
        traj.append(theta.copy())
traj = np.array(traj)
acc = np.mean((forward(theta, X)[2] > 0) == (y == 1))
print(f"trained: final loss {loss_of(theta):.4f}, accuracy {acc:.3f}")


def pts(arr, fx, fy):
    return " ".join(f"{fx(a):.1f},{fy(b):.1f}" for a, b in arr)


# ---------- Figure: loss landscape on the PCA plane ----------------------------------
D = traj - theta
_, S, Vt = np.linalg.svd(D, full_matrices=False)
var = S**2 / (S**2).sum()
d1, d2 = Vt[0], Vt[1]
c1, c2 = D @ d1, D @ d2
p1, p2 = 0.35 * np.ptp(c1), 0.6 * np.ptp(c2)
A = np.linspace(c1.min() - p1, c1.max() + p1, 200)
B = np.linspace(c2.min() - p2, c2.max() + p2, 100)
Z = np.log(np.array([[loss_of(theta + a * d1 + b * d2) for a in A] for b in B]))
W, H, M = 600, 300, 24
fx = lambda a: M + (a - A[0]) / (A[-1] - A[0]) * (W - 2 * M)
fy = lambda b: H - M - (b - B[0]) / (B[-1] - B[0]) * (H - 2 * M)
gen = contourpy.contour_generator(A, B, Z)
levels = np.linspace(Z.min() + 0.15, Z.max() - 0.05, 18)
parts = [f'<svg class="fig-svg" viewBox="0 0 {W} {H}" role="img" aria-label="Log-loss contours of a small network on the plane of the top two principal directions of its weight trajectory, with the optimisation path descending into the basin.">']
parts.append(f'<rect class="fig-frame" x="{M}" y="{M}" width="{W - 2 * M}" height="{H - 2 * M}"/>')
for i, lv in enumerate(levels):
    for line in gen.lines(lv):
        if len(line) < 3:
            continue
        depth = 1 - i / (len(levels) - 1)
        parts.append(f'<polyline class="fig-contour" style="stroke-opacity:{0.18 + 0.5 * depth:.2f}" points="{pts(line, fx, fy)}"/>')
path = np.c_[c1, c2]
parts.append(f'<polyline class="fig-path" points="{pts(path, fx, fy)}"/>')
parts.append(f'<circle class="fig-start" cx="{fx(c1[0]):.1f}" cy="{fy(c2[0]):.1f}" r="5"/>')
parts.append(f'<circle class="fig-end" cx="{fx(c1[-1]):.1f}" cy="{fy(c2[-1]):.1f}" r="5.5"/>')
parts.append(f'<text class="fig-label" x="{fx(c1[0]) + 9:.1f}" y="{fy(c2[0]) - 8:.1f}">init</text>')
parts.append(f'<text class="fig-label" x="{fx(c1[-1]) + 9:.1f}" y="{fy(c2[-1]) + 4:.1f}">minimum</text>')
parts.append(f'<text class="fig-axis" x="{W - M}" y="{H - 6}" text-anchor="end">PC 1 ({var[0]:.0%} of trajectory variance)</text>')
parts.append(f'<text class="fig-axis" x="10" y="{M}" transform="rotate(-90 10 {M})" text-anchor="end">PC 2 ({var[1]:.0%})</text>')
parts.append("</svg>")
(OUT / "fig-loss-landscape.svg").write_text("\n".join(parts))
print(f"loss landscape: PC1 {var[0]:.2f}, PC2 {var[1]:.2f}")

# ---------- Figure: decision boundary ------------------------------------------------
lo, hi = -2.4, 2.4
g = np.linspace(lo, hi, 160)
GX, GY = np.meshgrid(g, g)
P = 1 / (1 + np.exp(-forward(theta, np.c_[GX.ravel(), GY.ravel()])[2].reshape(GX.shape)))
S2, M2 = 320, 20
sx = lambda a: M2 + (a - lo) / (hi - lo) * (S2 - 2 * M2)
sy = lambda b: S2 - M2 - (b - lo) / (hi - lo) * (S2 - 2 * M2)
gen2 = contourpy.contour_generator(g, g, P)
parts = [f'<svg class="fig-svg" viewBox="0 0 {S2} {S2}" role="img" aria-label="Two interleaved moons of training points and the learned decision boundary separating them.">']
parts.append(f'<rect class="fig-frame" x="{M2}" y="{M2}" width="{S2 - 2 * M2}" height="{S2 - 2 * M2}"/>')
for lv in (0.1, 0.25, 0.75, 0.9):
    for line in gen2.lines(lv):
        parts.append(f'<polyline class="fig-contour" style="stroke-opacity:0.35" points="{pts(line, sx, sy)}"/>')
for line in gen2.lines(0.5):
    parts.append(f'<polyline class="fig-boundary" points="{pts(line, sx, sy)}"/>')
keep = (np.abs(X) < 2.3).all(1)
for (a, b), cls in zip(X[keep], y[keep]):
    parts.append(f'<circle class="{"fig-dot" if cls == 0 else "fig-ring"}" cx="{sx(a):.1f}" cy="{sy(b):.1f}" r="2.6"/>')
parts.append(f'<text class="fig-label" x="{S2 - M2 - 6}" y="{M2 + 16}" text-anchor="end">p = 0.5</text>')
parts.append("</svg>")
(OUT / "fig-decision-boundary.svg").write_text("\n".join(parts))
print("decision boundary: written")
