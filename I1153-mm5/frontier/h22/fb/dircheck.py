"""read-only check on the files of fb/: the direction and size of W1's call-1 move and of R1's move, both from F's state.
usage (from h22/): python -I fb/dircheck.py"""
import re
import numpy as np


def parse(p):
    rows = {}
    for l in open(p):
        m = re.match(r"\s+(centre|node \d+ x [\d.e+-]+|horizon)\s+([\d.e+-]+)\s+(f\d)\s+(.*)", l)
        if m:
            k = m.group(1)
            rows[k.split(" x")[0] if k.startswith("node") else k] = (float(m.group(2)), m.group(1))
    return rows


w, r = parse("fb/diff_w1.out"), parse("fb/diff_r1.out")
print("block | W1 max|dz| | R1 max|dz| | W1/R1")
rat = []
for k in w:
    rat.append(w[k][0] / r[k][0])
    if k in ("centre", "node 0", "node 3", "node 6", "node 7", "node 8", "node 12", "node 19", "node 20", "node 21", "horizon"):
        print(f"{w[k][1]:28s} {w[k][0]:.3e} {r[k][0]:.3e} {w[k][0] / r[k][0]:.4f}")
print("ratio min/max over all %d blocks: %.4f %.4f" % (len(rat), min(rat), max(rat)))


def load(p):
    z = np.load(p, allow_pickle=True)
    return z["zh"].astype(float), z["zl"].astype(float)


Fh, Fl = load("F/nh31090625h22_D3.010906_M320.npz")
Wh, Wl = load("fb/W1_after_call1_ckpt.npz")
Rh, Rl = load("R1/nh3109375h22_D3.010937_M320_fail.npz")
dW = ((Wh - Fh) + (Wl - Fl))[:-1]
dR = ((Rh - Fh) + (Rl - Fl))[:-1]
M, K = 320, 22


def blk(n):
    if n == "centre":
        return slice(0, 2 * M)
    return slice(2 * M + 4 * M * K, len(dW)) if n == "hor" else slice(2 * M + 4 * M * n, 2 * M + 4 * M * (n + 1))


for n in ["centre", 0, 3, 6, 7, 10, 20, 21, "hor"]:
    a, b = dW[blk(n)], dR[blk(n)]
    print(f"{str(n):7s} cos {a @ b / np.linalg.norm(a) / np.linalg.norm(b):+.4f}  |W|/|R| {np.linalg.norm(a) / np.linalg.norm(b):.4f}"
          f"  |W+R|/|W| {np.linalg.norm(a + b) / np.linalg.norm(a):.4f}")
print(f"all     cos {dW @ dR / np.linalg.norm(dW) / np.linalg.norm(dR):+.4f}  |W+R|/|W| {np.linalg.norm(dW + dR) / np.linalg.norm(dW):.4f}")
tot = (dW ** 2).sum()
print("W1 share of |dz|_2^2: centre %.6f, nodes 20+21 %.2e, horizon %.2e" % (
    (dW[blk("centre")] ** 2).sum() / tot, (dW[blk(20)] ** 2).sum() / tot + (dW[blk(21)] ** 2).sum() / tot, (dW[blk("hor")] ** 2).sum() / tot))
