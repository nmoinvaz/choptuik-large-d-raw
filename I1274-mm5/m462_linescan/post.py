#!/usr/bin/env python3
# m462 post-hoc analysis (written after report.out was read; not part of the registered protocol). Reads the stored vectors only.
#   1. the flagged steps of the jump rule and a permutation null for the ratio >= 100 clause
#   2. per-entry noise sigma_i from d6 at stride 1 over every centre, against the entry's slope dF/dD and its size
#   3. the noise level against j (centre), for n6.a
import sys, os, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import lscan, dscan
vd = os.path.expanduser("~/Source/i1274-scratch/m462_vectors")
V = {j: lscan.to_int(*lscan.load_pair(vd, dscan.vname("f", j))) for j in lscan.J}
ix = lscan.IDX["n6.a"]
M6 = np.array([V[j][ix] for j in lscan.J], dtype=object)
F = np.array([[x / lscan.SCI for x in row] for row in M6], dtype=float)           # (41, 320)
Dd = np.diff(F, axis=0)
fl = lscan.flag_jumps(Dd)
print("1. flagged steps (entry, a = j of the left end, |D|, ratio to the larger neighbour, left neighbour |D|, right neighbour |D|):")
for e, t, v, r in sorted(fl, key=lambda x: -x[3]):
    l = abs(Dd[t - 1, e]) if t > 0 else float("nan"); rr = abs(Dd[t + 1, e]) if t < 39 else float("nan")
    print(f"   n6.a {e:3d}  a={t - 20:+3d}  |D|={v:.3e}  ratio {r:6.1f}  neighbours {l:.3e} {rr:.3e}")
rng = np.random.default_rng(7)
cnt, cnt100 = [], []
for k in range(200):
    P = np.array([Dd[rng.permutation(40), e] for e in range(Dd.shape[1])]).T
    f = lscan.flag_jumps(P); cnt.append(len(f)); cnt100.append(sum(1 for x in f if x[3] >= lscan.BIGSTEP))
print(f"   null: the same 320 columns of first differences, each permuted over t (200 permutations): flagged mean {np.mean(cnt):.1f} (max {max(cnt)}), with ratio >= 100: mean {np.mean(cnt100):.2f} (max {max(cnt100)}); observed {len(fl)} and {sum(1 for x in fl if x[3] >= 100)}")
print("   n6.a 25, F over j = -20..20 (x1e-6, minus the value at j = -20):", " ".join(f"{(F[i, 25] - F[0, 25]) * 1e6:+.1f}" for i in range(41)))

# 2. per-entry noise from d6 at stride 1 over all centres
cs = range(-17, 18)
D6 = np.array([lscan.d6_int(V, c, 1)[ix] for c in cs])                         # (35, 320)
sig = np.sqrt(np.mean(D6 ** 2, axis=0)) / math.sqrt(924)
slope = (F[-1] - F[0]) / (40 * 2.0 ** -20)
Fm = np.abs(F).mean(axis=0)
def rank(a): return np.argsort(np.argsort(a)).astype(float)
def spear(a, b): return float(np.corrcoef(rank(a), rank(b))[0, 1])
q = lambda a: " ".join(f"{np.quantile(a, p):.2e}" for p in (0, .1, .5, .9, 1))
print(f"\n2. per-entry noise sigma_i = rms over centres of d6 / sqrt(924), n6.a: quantiles 0 10 50 90 100% = {q(sig)}")
print(f"   |slope dF/dD|: {q(np.abs(slope))};   mean |F|: {q(Fm)}")
print(f"   Spearman rank correlation sigma_i with |slope|: {spear(sig, np.abs(slope)):+.3f}; with mean |F|: {spear(sig, Fm):+.3f}; |slope| with mean |F|: {spear(np.abs(slope), Fm):+.3f}")
big = np.argsort(-np.abs(slope))[:5]
print("   five steepest entries (entry, |slope|, sigma_i, sigma_i/|slope| = equivalent D jitter):", "; ".join(f"({e}, {abs(slope[e]):.2e}, {sig[e]:.2e}, {sig[e] / abs(slope[e]):.2e})" for e in big))
for e in (29, 169, 25):
    print(f"   entry {e}: |slope| {abs(slope[e]):.3e}, sigma_i {sig[e]:.3e}, mean|F| {Fm[e]:.3e}")
ratio_dd = sig / np.maximum(np.abs(slope), 1e-300)
print(f"   sigma_i/|slope| over entries: {q(ratio_dd)}")

# 3. noise against j: rms over n6.a of d6/sqrt(924 * 320 ... ) per centre
print("\n3. n6.a noise level by centre (rms over the 320 entries of d6 at stride 1, divided by sqrt(924)); centre c covers j = c-3..c+3:")
print("   " + " ".join(f"{c:+d}:{math.sqrt(np.mean(D6[i] ** 2) / 924):.1e}" for i, c in enumerate(cs)))

# 4. noise by entry index (the entries of a block are in order of harmonic)
print("\n4. n6.a noise sigma_i by entry index, median and max over bins of 20 entries:")
print("   " + " ".join(f"{b}-{b + 19}:{np.median(sig[b:b + 20]):.1e}/{sig[b:b + 20].max():.1e}" for b in range(0, 320, 20)))

# 5. rank of the noise: is the jitter one scalar per evaluation times a fixed direction? Gram matrix of the d6 rows (centres), scaled to max 1,
#    eigenvalues by la.eigh (double-double Jacobi); energy fractions, not a fit
sys.path.insert(0, os.path.expanduser("~/Source/choptuik-1274m/solver/proof"))
try:
    import la
    G = D6 @ D6.T; G = G / np.abs(G).max()
    w = np.sort(la.eigh(G, rtol=float("inf")).w)[::-1]
    how = "la.eigh"
except Exception as e:
    G = D6 @ D6.T; G = G / np.abs(G).max(); w = np.sort(np.linalg.eigvalsh(G))[::-1]; how = f"numpy eigvalsh (la.eigh unavailable: {type(e).__name__})"
tot = w.sum()
print(f"\n5. energy fractions of the Gram matrix of the 35 d6 rows of n6.a ({how}): first 8 = " + " ".join(f"{x / tot:.3f}" for x in w[:8]) + f"; number of eigenvalues for 90% / 99%: {int(np.searchsorted(np.cumsum(w) / tot, 0.9)) + 1} / {int(np.searchsorted(np.cumsum(w) / tot, 0.99)) + 1}")
# the same on a planted independent-noise block with the entry sigmas, for the contrast
rr = np.random.default_rng(3)
Fn = rr.standard_normal((41, 320)) * sig
Dn = np.array([sum(c_ * Fn[c + 20 + t_] for c_, t_ in zip(lscan.C6, range(-3, 4))) for c in cs])
Gn = Dn @ Dn.T; Gn = Gn / np.abs(Gn).max(); wn = np.sort(np.linalg.eigvalsh(Gn))[::-1]; tn = wn.sum()
print("   planted independent noise with the same sigma_i: first 8 = " + " ".join(f"{x / tn:.3f}" for x in wn[:8]) + f"; 90% / 99%: {int(np.searchsorted(np.cumsum(wn) / tn, 0.9)) + 1} / {int(np.searchsorted(np.cumsum(wn) / tn, 0.99)) + 1}")
# one scalar per evaluation times a fixed direction, for the contrast
eps = rr.standard_normal(41); wdir = sig * rr.standard_normal(320)
Fr = np.outer(eps, wdir)
Dr = np.array([sum(c_ * Fr[c + 20 + t_] for c_, t_ in zip(lscan.C6, range(-3, 4))) for c in cs])
Gr = Dr @ Dr.T; Gr = Gr / np.abs(Gr).max(); wr = np.sort(np.linalg.eigvalsh(Gr))[::-1]; tr = wr.sum()
print("   planted rank 1 (one scalar per evaluation): first 8 = " + " ".join(f"{x / tr:.3f}" for x in wr[:8]))
