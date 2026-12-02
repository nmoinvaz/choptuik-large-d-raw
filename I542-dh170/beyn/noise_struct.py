#!/usr/bin/env python3
"""#542: where the build noise sits. Second difference of the three cached builds, Ruiz-scaled; per block and per harmonic."""
import json, math, os, sys
import numpy as np
sys.path.insert(0, "/home/nathan/Source/i542_code")
import inst542dd as D  # noqa: E402
import inst542 as I  # noqa: E402
spec = json.load(open("/home/nathan/Source/i542_code/spec_D55_pilot.json"))
M = 48
base = D.RealDD(spec["states"]["48"], 23, M, os.path.expanduser("~/Source/i542_cache"), 2, log=lambda *a: None, fmax=1e-15)
n = base.N
h = 2.0 ** -56
cdir = "/home/nathan/Source/i542_beyn_cache"
Bs = [np.load(os.path.join(cdir, f"D55.035148_M48_kf23_{l!r}_0.0_dd.npy")) for l in (h, 0.0, -h)]
# unscaled and scaled second differences (real part, imaginary part separately), f64 of the exact dd difference
def d2(B):
    a = D.cdd_sub(tuple(B[0]), tuple(B[1])); b = D.cdd_sub(tuple(B[1]), tuple(B[2]))
    c = D.cdd_sub(a, b)
    return np.hypot(c[0] + c[1], c[2] + c[3]) / math.sqrt(6)
N0 = d2(Bs)
S0 = np.hypot(Bs[1][0] + Bs[1][1], Bs[1][2] + Bs[1][3])
sc = base.Dr[:, None] * base.Dc[None, :]
Ns = N0 * sc
print(f"unscaled: |A|_F {np.linalg.norm(S0):.3e}, noise {np.linalg.norm(N0):.3e} ({np.linalg.norm(N0)/np.linalg.norm(S0):.1e} rel); scaled: noise {np.linalg.norm(Ns):.3e}")
print(f"Dr range {base.Dr.min():.2e}..{base.Dr.max():.2e}, Dc range {base.Dc.min():.2e}..{base.Dc.max():.2e}")
r = np.linalg.norm(Ns, axis=1); c = np.linalg.norm(Ns, axis=0)
print("per block (24 blocks of 48): scaled noise row norm | col norm | unscaled row | unscaled col")
for b in range(24):
    sl = slice(b * M, (b + 1) * M)
    print(f"  block {b:2d} {I.PAR[b]:4s} {np.linalg.norm(r[sl]):.2e} {np.linalg.norm(c[sl]):.2e} | {np.linalg.norm(np.linalg.norm(N0, axis=1)[sl]):.2e} {np.linalg.norm(np.linalg.norm(N0, axis=0)[sl]):.2e}")
# what fraction of the scaled noise Frobenius norm^2 sits in the largest 1, 10, 100 entries
f = np.sort((Ns ** 2).ravel())[::-1]; tot = f.sum()
print("share of noise^2 in the largest 1, 10, 100, 1000, 10000 entries:", " ".join(f"{f[:k].sum()/tot:.3f}" for k in (1, 10, 100, 1000, 10000)))
i, j = np.unravel_index(np.argmax(Ns), Ns.shape)
print(f"largest scaled noise entry {Ns[i, j]:.2e} at row {i} (block {i // M}, point {i % M}), col {j} (block {j // M}, point {j % M}); |A| there {S0[i, j]:.2e}, Dr {base.Dr[i]:.2e} Dc {base.Dc[j]:.2e}")
