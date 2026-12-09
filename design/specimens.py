"""Specimens from one real, small neural network, rendered as plates.

Run from the repo root:  python3 design/specimens.py   (needs numpy and Pillow)

Trains a 2-16-16-1 tanh MLP on two moons with full-batch gradient descent (seeded, so the
result is reproducible) and writes three plates to assets/plates/ as 1-bit masks:

  mlp-loss-landscape   the loss on the plane spanned by the top two PCA directions of the
                       weight trajectory (as in Li et al. 2018, "Visualizing the Loss Landscape
                       of Neural Nets"), with the actual training path in the accent ink
  mlp-activation-fields  what each of the 16 second-layer neurons responds to, over the
                       input plane (ink where the neuron is positive)
  mlp-wiring           the trained weights as a wiring diagram: line weight follows |w|;
                       the strongest path from input to output is in the accent ink

Everything drawn is computed from the trained network; nothing is hand-placed.
"""

from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "plates"
rng = np.random.default_rng(7)

# ---------- data: two moons ---------------------------------------------------
n = 400
t = rng.uniform(0, np.pi, n // 2)
a = np.c_[np.cos(t), np.sin(t)]
b = np.c_[1 - np.cos(t), 0.5 - np.sin(t)]
X = np.r_[a, b] + rng.normal(0, 0.12, (n, 2))
X = (X - X.mean(0)) / X.std(0)
y = np.r_[np.zeros(n // 2), np.ones(n // 2)]

# ---------- model: 2-16-16-1, tanh, sigmoid output ---------------------------
sizes = [2, 16, 16, 1]
shapes = []
for i in range(3):
    shapes += [(sizes[i], sizes[i + 1]), (sizes[i + 1],)]
P = sum(int(np.prod(s)) for s in shapes)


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
    z = (h2 @ W3 + b3)[:, 0]
    return h1, h2, z


def loss_of(theta):
    _, _, z = forward(theta, X)
    return np.mean(np.logaddexp(0, z) - y * z)


def grad(theta):
    W1, b1, W2, b2, W3, b3 = unpack(theta)
    h1, h2, z = forward(theta, X)
    p = 1 / (1 + np.exp(-z))
    dz = (p - y)[:, None] / n
    gW3, gb3 = h2.T @ dz, dz.sum(0)
    dh2 = (dz @ W3.T) * (1 - h2**2)
    gW2, gb2 = h1.T @ dh2, dh2.sum(0)
    dh1 = (dh2 @ W2.T) * (1 - h1**2)
    gW1, gb1 = X.T @ dh1, dh1.sum(0)
    return np.concatenate([g.ravel() for g in (gW1, gb1, gW2, gb2, gW3, gb3)])


theta = np.concatenate([rng.normal(0, 1 / np.sqrt(s[0]), s).ravel() if len(s) == 2 else np.zeros(s)
                        for s in shapes])
vel = np.zeros(P)
traj = [theta.copy()]
for step in range(4000):
    vel = 0.9 * vel - 0.5 * grad(theta)
    theta = theta + vel
    if step % 20 == 0:
        traj.append(theta.copy())
traj = np.array(traj)
final_loss = loss_of(theta)
acc = np.mean((forward(theta, X)[2] > 0) == (y == 1))
print(f"trained: loss {final_loss:.4f}, accuracy {acc:.3f}, {len(traj)} trajectory snapshots")


def fs(amount):
    img = Image.fromarray((255 - np.clip(amount, 0, 1) * 255).astype(np.uint8))
    return np.array(img.convert("1", dither=Image.FLOYDSTEINBERG)) == 0


def save_mask(mask, name):
    p = Image.fromarray(np.where(mask, 0, 1).astype(np.uint8), "P")
    p.putpalette([0, 0, 0, 255, 255, 255])
    p.save(OUT / name, transparency=1, optimize=True)


# ---------- 1) loss landscape on the PCA plane of the trajectory ---------------
D = traj - theta
U, S, Vt = np.linalg.svd(D, full_matrices=False)
d1, d2 = Vt[0], Vt[1]
c1, c2 = D @ d1, D @ d2
pad1, pad2 = 0.35 * np.ptp(c1), 0.6 * np.ptp(c2)
W, H = 600, 300
A = np.linspace(c1.min() - pad1, c1.max() + pad1, 240)
B = np.linspace(c2.min() - pad2, c2.max() + pad2, 120)
Z = np.array([[loss_of(theta + a_ * d1 + b_ * d2) for a_ in A] for b_ in B[::-1]])
Zl = np.log(Z)
Zl = (Zl - Zl.min()) / (Zl.max() - Zl.min())
big = np.array(Image.fromarray((Zl * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), dtype=np.float32) / 255
grain = fs(np.array(Image.fromarray(((1 - big) * 0.0 + big * 0.16 * 255).astype(np.uint8)).resize((W // 2, H // 2)), dtype=np.float32) / 255)
ink = np.kron(grain, np.ones((2, 2), bool))[:H, :W]
band = np.digitize(big, np.linspace(0.02, 0.98, 20))
ink |= (band != np.roll(band, 1, 0)) | (band != np.roll(band, 1, 1))
acc_img = Image.new("1", (W, H), 0)
d = ImageDraw.Draw(acc_img)


def to_px(u, v):
    return ((u - A[0]) / (A[-1] - A[0]) * (W - 1), (1 - (v - B[0]) / (B[-1] - B[0])) * (H - 1))


pts = [to_px(u, v) for u, v in zip(c1, c2)]
d.line(pts, fill=1, width=4, joint="curve")
x0, y0 = pts[0]
d.ellipse([x0 - 7, y0 - 7, x0 + 7, y0 + 7], outline=1, width=3)
xe, ye = pts[-1]
d.ellipse([xe - 8, ye - 8, xe + 8, ye + 8], fill=1)
accent = np.array(acc_img, bool)
save_mask(ink & ~accent, "mlp-loss-landscape-ink.png")
save_mask(accent, "mlp-loss-landscape-accent.png")
print(f"loss landscape: PCA variance captured {S[0]**2 / (S**2).sum():.2f} + {S[1]**2 / (S**2).sum():.2f}")

# ---------- 2) activation fields of the 16 second-layer neurons ----------------
g = 72
gx, gy = np.meshgrid(np.linspace(-2.4, 2.4, g), np.linspace(2.4, -2.4, g))
G = np.c_[gx.ravel(), gy.ravel()]
_, h2, _ = forward(theta, G)
cols, rows, gap = 8, 2, 8
tileW = g
sheet = np.zeros((rows * g + (rows - 1) * gap, cols * g + (cols - 1) * gap), bool)
for k in range(16):
    act = h2[:, k].reshape(g, g)
    m = fs((act + 1) / 2 * 0.95)
    r, c = divmod(k, cols)
    sheet[r * (g + gap): r * (g + gap) + g, c * (g + gap): c * (g + gap) + g] = m
img = Image.fromarray(sheet.astype(np.uint8) * 255).resize((sheet.shape[1] * 2, sheet.shape[0] * 2), Image.NEAREST)
save_mask(np.array(img) > 0, "mlp-activation-fields-ink.png")
print(f"activation fields: {img.size}")

# ---------- 3) wiring diagram of the trained weights ---------------------------
W1, b1, W2, b2, W3, b3 = unpack(theta)
WW, HH = 960, 480
xs = [90, 360, 630, 880]
def ys(k):
    return [HH / 2 + (i - (k - 1) / 2) * (HH - 90) / max(k - 1, 1) for i in range(k)] if k > 1 else [HH / 2]
layers = [ys(2), ys(16), ys(16), ys(1)]
mats = [W1, W2, W3]
wmax = max(np.abs(m).max() for m in mats)
ink_img = Image.new("1", (WW, HH), 0)
di = ImageDraw.Draw(ink_img)
# strongest path by greedy |w| products from the output backwards
path = [0]
for li in (2, 1, 0):
    j = path[-1]
    i = int(np.argmax(np.abs(mats[li][:, j])))
    path.append(i)
path = path[::-1]  # input -> h1 -> h2 -> output indices
acc2 = Image.new("1", (WW, HH), 0)
da = ImageDraw.Draw(acc2)
for li, m in enumerate(mats):
    for i in range(m.shape[0]):
        for j in range(m.shape[1]):
            w = abs(m[i, j]) / wmax
            if w < 0.12:
                continue
            p0 = (xs[li], layers[li][i]); p1 = (xs[li + 1], layers[li + 1][j])
            on_path = path[li] == i and path[li + 1] == j
            (da if on_path else di).line([p0, p1], fill=1, width=4 if on_path else (1 if w < 0.45 else 2))
for li, ys_ in enumerate(layers):
    for k, yy in enumerate(ys_):
        r = 9 if li in (0, 3) else 6
        on_path = path[li] == k
        (da if on_path else di).ellipse([xs[li] - r, yy - r, xs[li] + r, yy + r], fill=1)
ink3 = np.array(ink_img, bool)
acc3 = np.array(acc2, bool)
save_mask(ink3 & ~acc3, "mlp-wiring-ink.png")
save_mask(acc3, "mlp-wiring-accent.png")
print("wiring: strongest path", path)
