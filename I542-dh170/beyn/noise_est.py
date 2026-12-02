#!/usr/bin/env python3
"""#542 Beyn pilot, pre-check 1: the build noise of the double-double mode matrix and the cost of a build.

Builds S(lam) at lam = -h, 0, +h (h = 2^-56, f64 spacing near 0 is finer) and reports the second difference
S(h) + S(-h) - 2 S(0) = h^2 S'' + noise; h^2 S'' < 1e-33 |S''| so the difference is the build noise (times sqrt 6).
Ruiz-scaled (S = Dr A Dc) as the instrument uses; the cache is bypassed so the builds are timed.
"""
import json, math, os, sys, time
import numpy as np
sys.path.insert(0, "/home/nathan/Source/i542_code")
import inst542dd as D  # noqa: E402
import inst542 as I  # noqa: E402

log = lambda *a: print(time.strftime("%H:%M:%S", time.gmtime()), *a, flush=True)
spec = json.load(open("/home/nathan/Source/i542_code/spec_D55_pilot.json"))
M = int(sys.argv[1]) if len(sys.argv) > 1 else 48
base = D.RealDD(spec["states"][str(M)], 23, M, "/home/nathan/Source/i542_beyn_cache", 8, log=log, fmax=1e-15)
os.makedirs("/home/nathan/Source/i542_beyn_cache", exist_ok=True)
h = 2.0 ** -56
B = {}
for lam in (-h, 0.0, h):
    t = time.time()
    B[lam] = base.build(complex(lam))
    log(f"build at lam {lam!r}: {time.time() - t:.1f} s")
sc = base.Dr[:, None] * base.Dc[None, :]
def dd(b):
    return tuple(a * sc for a in b)
# second difference in dd: (S(h) - S(0)) - (S(0) - S(-h)), elementwise exact
def sub(a, b):
    r = D.dd_add2(a[0], a[1], -b[0], -b[1]); i = D.dd_add2(a[2], a[3], -b[2], -b[3])
    return r[0], r[1], i[0], i[1]
Sp, S0, Sm = dd(B[h]), dd(B[0.0]), dd(B[-h])
d1, d2 = sub(Sp, S0), sub(S0, Sm)
dd2 = sub(d1, d2)
val = lambda t: np.hypot(t[0] + t[1], t[2] + t[3])
n2 = val(dd2); mag = val(S0)
nrm = np.linalg.norm(mag)
log(f"|S0|_F {nrm:.3e}; first difference |S(h) - S(0)|_F {np.linalg.norm(val(d1)):.3e} (h = {h:.2e})")
log(f"second difference |S(h) + S(-h) - 2 S(0)|_F {np.linalg.norm(n2):.3e}; relative {np.linalg.norm(n2) / nrm:.3e}; "
    f"per-entry rms {np.sqrt(np.mean(n2 ** 2)):.3e}; entries nonzero {np.mean(n2 > 0):.3f}")
nz = mag > 1e-3 * mag.max()
log(f"  on the {nz.sum()} entries above 1e-3 of the largest: median rel diff {np.median(n2[nz] / mag[nz]):.3e}")
log(f"  noise per matrix element estimate (second difference / sqrt 6): Frobenius {np.linalg.norm(n2) / math.sqrt(6):.3e} "
    f"= {np.linalg.norm(n2) / math.sqrt(6) / nrm:.3e} relative")
log("done")
