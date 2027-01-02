"""The pictures of backpropagate.ai.

One rule: take a function that machine learning uses, and cut it into flat bands of colour.
Landscapes, manifolds and distributions, seen from above. Nothing is drawn by hand.

    python3 design/art.py              makes every picture
    python3 design/art.py manifold     makes one

Needs numpy, contourpy and Pillow. Writes to assets/art/. The colours are CSS variables, so the
pictures follow the theme; the values here are only the fallback when a file is opened on its own.

A new session can have its own picture: write a function that returns (values, levels, first colour)
on the plane G, add it to PICTURES, run this file, and describe it on the back of its card in index.html.
"""
import sys
from pathlib import Path

import contourpy
import numpy as np

OUT = Path(__file__).resolve().parent.parent / "assets" / "art"
COLOURS = dict(powder="#C6E3F7", pistachio="#DDEFB4", celadon="#A0DCBB", butter="#FBE48A", ivory="#FFF9E0")
COLOURS.update(cover="#0D3B38", accent="#2B9A72")
ORDER = ["powder", "pistachio", "celadon", "butter", "ivory"]   # neighbours differ, and it never runs as a ramp


# ---------- a small network, trained from scratch ------------------------------------------------
class Net:
    """Fully connected, tanh inside, one linear output."""

    def __init__(self, sizes, seed):
        r = np.random.default_rng(seed)
        self.W = [r.normal(0, 1 / np.sqrt(a), (b, a)) for a, b in zip(sizes, sizes[1:])]
        self.b = [r.uniform(-1, 1, b) * (i < len(sizes) - 2) for i, b in enumerate(sizes[1:])]

    def layers(self, X):
        H = [X]
        for i, (W, b) in enumerate(zip(self.W, self.b)):
            Z = H[-1] @ W.T + b
            H.append(np.tanh(Z) if i < len(self.W) - 1 else Z)
        return H

    def __call__(self, X):
        return self.layers(X)[-1][:, 0]

    def fit(self, X, y, steps, lr, decay):
        """Adam on the squared error; the step size drops to a quarter after 60% of the steps."""
        m = [[np.zeros_like(a) for a in p] for p in (self.W, self.b)]
        v = [[np.zeros_like(a) for a in p] for p in (self.W, self.b)]
        for t in range(1, steps + 1):
            H = self.layers(X)
            g = (H[-1][:, 0] - y)[:, None] / len(X)
            G = []
            for i in reversed(range(len(self.W))):
                G.append((g.T @ H[i] + decay * self.W[i], g.sum(0)))
                g = (g @ self.W[i]) * (1 - H[i] ** 2) if i else g
            rate = lr * (1 if t < steps * .6 else .25)
            for i, grads in enumerate(G[::-1]):
                for k, params in enumerate((self.W, self.b)):
                    m[k][i] = .9 * m[k][i] + .1 * grads[k]
                    v[k][i] = .999 * v[k][i] + .001 * grads[k] ** 2
                    params[i] = params[i] - rate * m[k][i] / (1 - .9 ** t) / (np.sqrt(v[k][i] / (1 - .999 ** t)) + 1e-8)
        return self

    def flat(self):
        return np.concatenate([np.r_[W.ravel(), b] for W, b in zip(self.W, self.b)])


# ---------- bands ----------------------------------------------------------------------------------
def equal_area(Z, n=9):
    """Levels that give every wide band about the same area."""
    return np.quantile(Z, np.linspace(.03, .985, n + 1)[1:-1])


def fine_bands(levels, first=0, width=.17):
    """Wide bands in palette order; after every second edge, a fine band in a colour neither neighbour has."""
    L, C, step = [], [ORDER[first % 5]], np.diff(levels)
    for i, level in enumerate(levels):
        before, after = C[-1], ORDER[(i + 1 + first) % 5]
        if i % 2 == 1 and i < len(levels) - 1:
            other = [c for c in ("ivory", "celadon", "butter", "powder", "pistachio") if c not in (before, after)][i % 3]
            L += [level, level + width * min(step[i - 1], step[i])]
            C += [other, after]
        else:
            L.append(level)
            C.append(after)
    return L, C


def svg(Z, w, h, levels, colours):
    """Stacked layers: each is everything above one level, so every edge is drawn once and nothing gaps."""
    ny, nx = Z.shape
    X, Y = np.linspace(-.004 * w, 1.004 * w, nx), np.linspace(-.004 * h, 1.004 * h, ny)
    gen = contourpy.contour_generator(X, Y, Z, fill_type="OuterCode", name="serial")
    fill = lambda c: f'fill="var(--{c},{COLOURS[c]})"'
    parts = [f'<rect width="{w}" height="{h}" {fill(colours[0])}/>']
    for level, colour in zip(levels, colours[1:]):
        d = ""
        for P, code in zip(*gen.filled(level, 1e9)):
            starts = np.where(code == 1)[0].tolist() + [len(P)]
            for a, b in zip(starts, starts[1:]):
                Q = P[a:b - 1]
                if len(Q) < 8 or np.ptp(Q[:, 0]) + np.ptp(Q[:, 1]) < 46:
                    continue                                          # specks
                keep = [0]
                for i in range(1, len(Q) - 1):                        # drop points that add nothing to the curve
                    u, v = Q[i + 1] - Q[i], Q[i] - Q[keep[-1]]
                    if abs(v[0] * u[1] - v[1] * u[0]) / (np.hypot(*u) + 1e-9) > .10 or np.hypot(*v) > 30:
                        keep.append(i)
                d += "M" + "L".join(f"{x:.1f} {y:.1f}".replace(".0", "") for x, y in Q[keep]) + "Z"
        if d:
            parts.append(f'<path {fill(colour)} fill-rule="evenodd" d="{d}"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}"><g id="art">' + "".join(parts) + "</g></svg>\n"


# ---------- the still pictures, on one square of the plane -------------------------------------------
N = 300
AXIS = np.linspace(-1.25, 1.25, N)
G = np.stack(np.meshgrid(AXIS, AXIS), -1).reshape(-1, 2)


def manifold():
    """Points on a rolled-up curve; a network learns each point's position along it, from -1 to 1."""
    r = np.random.default_rng(1)
    t = r.uniform(0, 1, 500)
    a = 1.5 * np.pi * (1 + 2 * t)
    q = a / a.max()
    X = np.c_[q * np.cos(a) * 1.75, q * np.sin(a) * .86] + r.normal(0, .02, (500, 2))
    y = t * 2 - 1
    net = Net((2, 21, 21, 21, 1), 1).fit(X, y, 2600, .01, 2e-5)
    print("  average error along the curve:", round(float(np.abs(net(X) - y).mean()), 3))
    return net(G * [1.22, 1.0] + [.22, -.02]), np.linspace(-.86, .86, 10), 0


def gaussian_process():
    """One draw from a Gaussian process with a squared exponential kernel."""
    r = np.random.default_rng(3)
    W = r.normal(0, 1.9, (400, 2))
    return np.sqrt(2 / 400) * np.cos(G @ W.T + r.uniform(0, 2 * np.pi, 400)) @ r.normal(size=400), None, 0


def residual_network():
    """An untrained residual network: 14 blocks, 12 wide, each adding a little to its input."""
    r = np.random.default_rng(11)
    H = np.c_[G * 1.35, np.zeros((len(G), 10))] @ np.linalg.qr(r.normal(size=(12, 12)))[0]
    for _ in range(14):
        H = H + .34 * np.tanh(H @ r.normal(0, .62, (12, 12)) + r.normal(0, .3, 12))
    return H @ r.normal(size=12), None, 1


def density():
    """Log density of four correlated Gaussians."""
    Z = 0
    for m, (sx, sy), rho, w in (((-.50, -.42), (.46, .26), .62, 1.0), ((.42, .10), (.30, .52), -.55, 1.1),
                                ((-.35, .66), (.50, .20), -.30, .75), ((.82, -.74), (.26, .24), .20, .45)):
        C = np.array([[sx ** 2, rho * sx * sy], [rho * sx * sy, sy ** 2]])
        d = G - m
        Z = Z + w * np.exp(-.5 * ((d @ np.linalg.inv(C)) * d).sum(1)) / np.sqrt(np.linalg.det(C))
    return np.log(Z + .02), None, 0


def flow():
    """One wide Gaussian carried by a smooth flow that keeps area."""
    r = np.random.default_rng(2)
    W, phase, c = r.normal(0, 1.35, (30, 2)), r.uniform(0, 6.28, 30), r.normal(size=30) / 30 ** .5
    Q = G.copy()
    for _ in range(40):
        s = np.cos(Q @ W.T + phase) * c
        Q = Q - .030 * np.stack([(s * W[:, 1]).sum(1), -(s * W[:, 0]).sum(1)], 1)
    along, across = Q @ [.8, .6], Q @ [-.6, .8]
    return -.5 * (along / 1.5) ** 2 - .5 * (across / .42) ** 2, None, 2


def community():
    """A kernel density estimate from three groups of points along the lower edge of the cover."""
    r = np.random.default_rng(2027)
    points = np.vstack([r.normal(m, (.18, .10), (12, 2)) for m in [(-1.1, .51), (.05, .97), (1.06, .37)]])
    z = sum(np.exp(-np.sum((G - p) ** 2, axis=1) / (2 * .36 ** 2)) for p in points)
    return z, np.linspace(.4, 8.6, 9), 2


PICTURES = {"manifold": manifold, "gaussian-process": gaussian_process, "residual-network": residual_network, "density": density, "flow": flow, "community": community}


# ---------- the header: a loss landscape that keeps moving ---------------------------------------------
SLICES, NX, NY, START = 48, 64, 32, 24


def landscape():
    """The loss of a small network on a flat slice of its weight space. The slice moves through six trained
    solutions and back to the first. Saved as one image, NX x NY values a slice; landscape.js draws it.
    Each value has 12 bits: the upper 8 in red, the lower 4 in green. With only 8, flat places show steps."""
    from PIL import Image
    r = np.random.default_rng(2)
    X = r.uniform(-1, 1, (72, 2)) * [1.6, 1]
    y = np.sin(2.1 * X[:, 0] + .6) * np.cos(1.9 * X[:, 1]) + .35 * X[:, 0] * X[:, 1]
    sizes = (2, 21, 21, 21, 1)                      # 1,009 weights; a deeper network keeps the valleys joined, a wider one separates them
    S = np.array([Net(sizes, 20 + s).fit(X, y, 900, .015, 1e-4).flat() for s in range(6)])

    def loss(T):
        i, H = 0, np.broadcast_to(X.T, (len(T), 2, len(X)))
        for k, (a, b) in enumerate(zip(sizes, sizes[1:])):
            W, i = T[:, i:i + a * b].reshape(-1, b, a), i + a * b
            c, i = T[:, i:i + b][:, :, None], i + b
            H = W @ H + c
            H = np.tanh(H) if k < len(sizes) - 2 else H
        return np.log(((H[:, 0] - y) ** 2).mean(1) + 2e-3)

    def path(t):                                                      # a closed smooth curve through the six solutions
        i = int(np.floor(t))
        u, p = t - i, [S[(i + j) % 6] for j in (-1, 0, 1, 2)]
        return .5 * (2 * p[1] + (p[2] - p[0]) * u + (2 * p[0] - 5 * p[1] + 4 * p[2] - p[3]) * u ** 2 + (3 * p[1] - p[0] - 3 * p[2] + p[3]) * u ** 3)

    unit = lambda v: v / np.linalg.norm(v)
    gx, gy, V = (np.arange(NX) + .5) / NX * 2 - 1, (np.arange(NY) + .5) / NY * 2 - 1, []
    for f in range(SLICES):
        w, t = 2 * np.pi * f / SLICES, f / SLICES * 6
        A, B, C = path(t), path(t + 1), path(t + 2)
        u = unit(B - A)
        v = unit((C - A) - (C - A) @ u * u)
        # around 44 degrees, two valleys never sit level above a third, which looks like a face
        zoom, turn = np.linalg.norm(B - A) * (.70 + .10 * np.sin(2 * w)), np.radians(44 + 12 * np.sin(w))
        p, q = (u * np.cos(turn) + v * np.sin(turn)) * zoom, (-u * np.sin(turn) + v * np.cos(turn)) * zoom
        V.append(loss(((A + B + C) / 3 + gx[None, :, None] * 1.8 * p + gy[:, None, None] * .9 * q).reshape(-1, S.shape[1])).reshape(NY, NX))
    V = np.array(V)
    lo, hi = np.quantile(V, [.004, .996])
    V = np.round(np.clip((V - lo) / (hi - lo), 0, 1) * 4095).astype(np.uint16)
    flat = V.reshape(SLICES * NY, NX)
    Image.fromarray(np.stack([flat >> 4, flat & 15, flat * 0], -1).astype(np.uint8)).save(OUT / "landscape.png", optimize=True)
    V = V / 4095
    levels, colours = fine_bands(np.quantile(V, np.linspace(.035, .965, 10)), width=.20)

    def smooth(Z, n, axis):                                            # the same cubic B-spline as the shader
        s = (np.arange(n) + .5) / n * Z.shape[axis] - .5
        i = np.floor(s).astype(int)
        u = s - i
        w = np.stack([(1 - u) ** 3, 4 - 6 * u ** 2 + 3 * u ** 3, 1 + 3 * u + 3 * u ** 2 - 3 * u ** 3, u ** 3]) / 6
        return sum(np.take(Z, np.clip(i + j - 1, 0, Z.shape[axis] - 1), axis) * (w[j][:, None] if axis == 0 else w[j]) for j in range(4))

    first = (V[START - 1] + 4 * V[START] + V[START + 1]) / 6
    (OUT / "landscape.svg").write_text(svg(smooth(smooth(first, 204, 0), 420, 1), 1240, 602, levels, colours))
    print("  for landscape.js:  LEVELS =", [round(float(x), 4) for x in levels])
    print("                     COLOURS =", colours)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    wanted = sys.argv[1:] or [*PICTURES, "landscape"]
    for name in wanted:
        print(name)
        if name == "landscape":
            landscape()
            continue
        Z, levels, first = PICTURES[name]()
        levels, colours = fine_bands(levels if levels is not None else equal_area(Z), first)
        if name == "community":
            colours[:2] = ["cover", "accent"]
        (OUT / f"{name}.svg").write_text(svg(Z.reshape(N, N), 600, 600, levels, colours))
