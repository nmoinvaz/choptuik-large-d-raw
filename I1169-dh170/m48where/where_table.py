"""Which quantity M 48 jet entries 1792-2463 are, and whether their qd error is the equations' conditioning (#1169, order d).

    python3 -I where_table.py <jets_o48.npz> <jets_new.npz> <jets_old.npz> <jets_o48_pert.npz> [<pert_delta.npz> <pert_nodes.npz> [<more draws>.npz ...]]

Entry i of a jet order is residual row i of the 4M-row blocks (M = 48), block b = i // 192 and, inside it, field
q = (i % 192) // 48 in the order p, m, a, c and grid point j = i % 48 on the half grid theta_j = pi j / M. Block b (1..12)
is the Taylor integration from node b-1 to node b minus node b, the nodes x = 0.005, 0.01, 0.02, 0.05, 0.1, 0.16, 0.23,
0.3, 0.4, 0.5, 0.6, 0.7, 0.8 of the stored plan. Errors are exact |qd - octo| / (2^-212 s_k), s_k the largest entry of
octo order k. The response is |octo(z0 + d) - octo(z0)| / (2^-212 s_k) for d half a qd ulp per entry of z0.
"""
import math
import sys
import types

import numpy as np

HERE = __file__.rsplit("/", 1)[0]
src = open(f"{HERE}/../bump/jetsize/jet_size.py").read().split("def main():")[0]
J = types.ModuleType("J")
exec(src, J.__dict__)
M, NB = 48, 192
NODES = [0.005, 0.01, 0.02, 0.05, 0.1, 0.16, 0.23, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8]
FIELDS = "pmac"
LO, HI = 1792, 2463
KS = range(1, 8)

od = np.load(sys.argv[1])["od_48_8"]
new = np.load(sys.argv[2])["qd_48_8"]
old = np.load(sys.argv[3])["qd_48_8"]
pert = [np.load(sys.argv[4])[k] for k in sorted(np.load(sys.argv[4]).files) if k.startswith("od_48_8_d")] if len(sys.argv) > 4 else []
o, a, b = J.exact(od), J.exact(new), J.exact(old)
dd = J.exact(np.load(sys.argv[2])["dd_48_8"])  # the dd jet of the same build: error about 2^-104, the control that must read above any response
P = [J.exact(p) for p in pert]
X = [J.exact(np.load(f)["od_48_8_d0"]) for f in sys.argv[5:7]]  # Delta alone, every entry but Delta
PX = [J.exact(np.load(f)[k]) for f in sys.argv[7:] for k in sorted(np.load(f).files) if k.startswith("od_48_8_d")]  # more draws
s = J.scale(o)
N = len(o[0])


def units(x, y, k):
    return abs(x - y) / s[k] / J.U


E = {k: ([units(x, y, k) for x, y in zip(a[k], o[k])], [units(x, y, k) for x, y in zip(b[k], o[k])],
         [[units(x, y, k) for x, y in zip(p[k], o[k])] for p in P],
         [abs(x) / s[k] for x in o[k]]) for k in KS}
print("units: u s_k = 2^-212 s_k; bar = 4096; sizes s_k:", [f"{s[k] / 2**1200:.2e}" for k in KS])
print(f"entries {LO}-{HI}: {HI - LO + 1} of {N}; above 1e4 u s_k in {len(P)} responses, new, old (orders 1-7):")
for k in KS:
    en, eo, rp, mag = E[k]
    big = [i for i in range(N) if en[i] > 1e4]
    print(f" k {k}: new>1e4 at {len(big)} entries, in {LO}-{HI}: {sum(LO <= i <= HI for i in big)}; max new {max(en):.3g} old {max(eo):.3g}"
          + "".join(f" resp{d} {max(r):.3g}" for d, r in enumerate(rp)))
print()
def sgn(u, v, k, i):
    return float((u[k][i] - v[k][i]) / s[k]) / J.U


ctl = []
rowsyA = []
print("| block | node x range | field | grid | qd 6.8.0 max (k, grid, abs o / s_k) | qd 6.4.0 max | response, draw 0 / 1 | Delta only | all but Delta | dd jet (control) | R2 on 2 / all draws (not evidence, see the control) |")
print("|---|---|---|---|---|---|---|---|---|---|---|")
for blk in range(LO // NB, HI // NB + 1):
    for q in range(4):
        idx = [i for i in range(blk * NB + q * M, blk * NB + (q + 1) * M) if LO <= i <= HI]
        if not idx:
            continue
        j = [i % M for i in idx]
        e, k, i0 = max(((E[k][0][i], k, i) for k in KS for i in idx))
        bo = max(E[k][1][i] for k in KS for i in idx)
        resp = [max(E[k][2][d][i] for k in KS for i in idx) for d in range(len(P))]
        ex = [max(abs(float((x[k][i] - o[k][i]) / s[k])) / J.U for k in KS for i in idx) for x in X]
        ddm = max(abs(float((dd[k][i] - o[k][i]) / s[k])) / J.U for k in KS for i in idx)
        y = np.array([sgn(a, o, k, i) for i in idx])
        A = np.array([[sgn(p, o, k, i) for i in idx] for p in P]).T
        c, *_ = np.linalg.lstsq(A, y, rcond=None)
        r2 = 1 - float(np.sum((y - A @ c) ** 2) / np.sum(y ** 2))
        A6 = np.array([[sgn(p, o, k, i) for i in idx] for p in P + PX]).T
        c6, *_ = np.linalg.lstsq(A6, y, rcond=None)
        r26 = 1 - float(np.sum((y - A6 @ c6) ** 2) / np.sum(y ** 2))
        yc = y[np.random.default_rng(0).permutation(len(y))]  # control: the error's grid points shuffled
        cc, *_ = np.linalg.lstsq(A6, yc, rcond=None)
        ctl.append(1 - float(np.sum((yc - A6 @ cc) ** 2) / np.sum(yc ** 2)))
        rowsyA.append((f"{blk}{FIELDS[q]}", y, A6))
        print(f"| {blk} | {NODES[blk - 1]}-{NODES[blk]} | {FIELDS[q]} | {j[0]}-{j[-1]} | {e:.3g} ({k}, {i0 % M}, {E[k][3][i0]:.3f}) | {bo:.3g} | "
              + " / ".join(f"{r:.3g}" for r in resp) + " | " + " | ".join(f"{t:.3g}" for t in ex) + f" | {ddm:.3g} | {r2:.2f} / {r26:.2f} ({A6.shape[1]} draws, {len(idx)} entries) |")
print(f"\ncontrol (R2 with the error's grid points shuffled, same regressors): max {max(ctl):.2f}, median {float(np.median(ctl)):.2f} over {len(ctl)} rows")
oth = []
for r, (nm, y, A6) in enumerate(rowsyA):
    for r2 in range(len(rowsyA)):
        nm2, y2, B = rowsyA[r2]
        if r2 != r and len(y2) == len(y):  # control: the same error on another row's responses
            cc, *_ = np.linalg.lstsq(B, y, rcond=None)
            oth.append((1 - float(np.sum((y - B @ cc) ** 2) / np.sum(y ** 2)), nm, nm2))
oth.sort(reverse=True)
print(f"control (R2 of a row's error on the responses of another row of the same length): median {float(np.median([t[0] for t in oth])):.2f}, "
      f"max {oth[0][0]:.2f} ({oth[0][1]} on {oth[0][2]}), 95th percentile {float(np.percentile([t[0] for t in oth], 95)):.2f} over {len(oth)} pairs")
if P:
    print("\nper entry over orders 1-7 and entries LO-HI: log10(new err) against log10(response draw 0), and old against new")
    xs = [(max(E[k][0][i] for k in KS), max(E[k][2][0][i] for k in KS), max(E[k][1][i] for k in KS)) for i in range(LO, HI + 1)]
    big = [t for t in xs if t[0] > 100]
    lr = [math.log10(t[0] / t[1]) for t in big if t[1] > 0]
    print(f" entries with new err > 100 u s_k: {len(big)}; log10(err/response) quartiles:", np.percentile(lr, [0, 25, 50, 75, 100]).round(2))
    lo = [math.log10(t[2] / t[0]) for t in big]
    print(f" log10(old/new) quartiles:", np.percentile(lo, [0, 25, 50, 75, 100]).round(2))
    ex = [t for t in xs if t[0] > 100]
    print(" corr(log10 err new, log10 response):", round(float(np.corrcoef([math.log10(t[0]) for t in ex], [math.log10(max(t[1], 1e-30)) for t in ex])[0, 1]), 3))
