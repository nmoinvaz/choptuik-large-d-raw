"""#1129, the Taylor-step route's dynamic-range test (README, "Taylor-step route for band 1").
From an `ampl.py run` npz, the band split b_j (band1_family.split, exact) gives A_1(t) = sum_j b_j t^j exactly at rational
t = s t_J. Per field f (U, V, Q, X, c, G), max over nodes:
  rel(t)    = log10 |A_1(t)| - log10 V,          V = max_theta |A_1(t_J)|
  seed(t_0) = log10 max_j |b_j| t_0^j - log10 V
  step(t_0) = max over grid t in [t_0, t_J] of rel(t)
  L         = min over t_0 of max(seed, step)      (the route's lower loss estimate)
and the convergence of each sum (its last stored term over its value; <= -70 counts as converged; unconverged t are
excluded from L).
Usage:
  a1_profile.py run AMPL.npz [--json=OUT] [--mutate=abs]
  a1_profile.py plant [--N=124] [--r=2] [--a=2] [--mutate=abs]   (b_j = (-r)^j C(N, j), A_1 = (1 - r t)^N; exit 0 iff
                                                                  values to 1e-30 and step loss to 1e-6, every t)"""
import sys
import json
import math
import time
from fractions import Fraction

import numpy as np
from flint import fmpz_poly, fmpq

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from band1_family import (FIELDS, OUTF, L2, opt, lg_int, lg_q, frac_a, fix_all, pfix_for, split)  # noqa: E402

S_GRID = [0, 1, 2, 5, 10, 15, 20, 25, 30, 40, 50, 60, 70, 80, 90, 100]  # t = (s/100) t_J
MUT = opt("mutate", "")
assert MUT in ("", "abs"), MUT


def lg_abs(q):
    return -math.inf if q == 0 else lg_q(q)


def profile(Bf, J, tJ, lscale):
    """Bf[th][j] integers; b_j = Bf 2^.. via lscale. Returns per-s dict of lA1, lT, last_rel."""
    th = len(Bf)
    polys = [fmpz_poly([abs(x) for x in Bf[t][: J + 1]] if MUT == "abs" else Bf[t][: J + 1]) for t in range(th)]
    lB = [max(lg_int(Bf[t][j]) for t in range(th)) for j in range(J + 1)]
    out = {}
    for s in S_GRID:
        ts = tJ * fmpq(s, 100)
        if s == 0:
            lA = max(lg_abs(fmpq(Bf[t][0])) for t in range(th)) + lscale
            lT, last = lB[0] + lscale, -math.inf
        else:
            lA = max(lg_abs(p(ts)) for p in polys) + lscale
            lt = lg_q(ts)
            terms = [x + j * lt for j, x in enumerate(lB)]
            lT = max(terms) + lscale
            last = terms[J] + lscale - lA
        out[s] = {"lA": lA, "lT": lT, "last_rel": last}
    return out


def summarize(prof, lV):
    rows, best = {}, None
    ss = S_GRID
    for i, s in enumerate(ss):
        conv = all(prof[x]["last_rel"] <= -70 for x in ss[i:])
        step = max(prof[x]["lA"] for x in ss[i:]) - lV
        seed = prof[s]["lT"] - lV
        rows[s] = {"rel": prof[s]["lA"] - lV, "seed": seed, "step": step, "conv": conv,
                   "last_rel": prof[s]["last_rel"]}
        if conv:
            Lc = max(seed, step)
            if best is None or Lc < best[1]:
                best = (s, Lc)
    return rows, best


def mode_run(path):
    t0 = time.time()
    r = np.load(path)
    a = float(r["a"])
    D = float(r["D"])
    N = int(round((D - 2) / 2))
    K = min(int(r["K"]) if "K" in r else r["U"].shape[0] - 1, r["U"].shape[0] - 1)
    J = K - N
    dps = int(r["dps"])
    Y = {f: r[f] for f in FIELDS}
    rows = list(range(N, N + J + 1))
    Pfix = pfix_for(Y, rows, dps)
    Yi_rows = fix_all(Y, rows, Pfix)
    Yi = {f: {N + i: Yi_rows[f][i] for i in range(J + 1)} for f in OUTF}
    fa = frac_a(a)
    tJ = fmpq((1 / (2 + fa)).numerator, (1 / (2 + fa)).denominator)
    lscale = -Pfix * L2 - N * math.log10(1 + a)
    B, _ = split(Yi, N, J)
    res = {}
    print(f"{path}: D {D}, N {N}, a {a}, {int(r['prec'])} bits, J {J}, mutate {MUT or 'none'}")
    for f in OUTF:
        prof = profile(B[f], J, tJ, lscale)
        lV = prof[100]["lA"]
        rows_f, best = summarize(prof, lV)
        res[f] = {"lV": lV, "rows": rows_f, "best": best}
        print(f"  {f}: log10 V {lV:.2f}; L {best[1]:.2f} at t_0 = {best[0] / 100:.2f} t_J" if best else
              f"  {f}: log10 V {lV:.2f}; no converged t_0")
        print("     s=t/t_J  rel     seed    step    last_rel conv")
        for s in S_GRID:
            x = rows_f[s]
            print(f"     {s / 100:5.2f}  {x['rel']:7.2f} {x['seed']:7.2f} {x['step']:7.2f} {x['last_rel']:8.1f}  "
                  f"{x['conv']}")
    worst = max((res[f]["best"][1] if res[f]["best"] else math.inf) for f in OUTF)
    print(f"  route loss estimate L (worst field) = {worst:.2f}; sec {time.time() - t0:.1f}")
    if opt("json"):
        json.dump({"src": path, "D": D, "N": N, "a": a, "J": J, "mutate": MUT, "L": worst, "fields": res},
                  open(opt("json"), "w"), indent=1, default=str)
    return 0


def mode_plant():
    N = int(opt("N", 124))
    rr = int(opt("r", 2))
    a = Fraction(opt("a", "2"))
    J = N + 20
    tJ = fmpq(1, 1) / (2 + fmpq(a.numerator, a.denominator))
    Bf = [[(-rr) ** j * math.comb(N, j) if j <= N else 0 for j in range(J + 1)]]
    prof = profile(Bf, J, tJ, 0.0)
    lV = prof[100]["lA"]
    rows_f, _ = summarize(prof, lV)
    ok = True
    poly = fmpz_poly([abs(x) for x in Bf[0]] if MUT == "abs" else Bf[0])
    for s in S_GRID:
        ts = tJ * fmpq(s, 100)
        exact = (1 - rr * ts) ** N
        val = poly(ts)
        dv = abs(val - exact) / abs(exact)  # exact rational; 0 when the sum is right
        # (1 - r t)^N decreases in t, so its max on [t_0, t_J] is at t_0
        ex_step = N * (math.log10(float(1 - rr * ts)) - math.log10(float(1 - rr * tJ)))
        ds = abs(rows_f[s]["step"] - ex_step)
        good = dv <= fmpq(1, 10 ** 30) and ds <= 1e-6
        ok &= good
        print(f"  s {s / 100:4.2f}: A_1 rel diff {'0' if dv == 0 else '1e%.1f' % lg_q(dv)}, step {rows_f[s]['step']:.6f} "
              f"exact {ex_step:.6f} (diff {ds:.1e}) {'PASS' if good else 'FAIL'}")
    print(f"plant N {N} r {rr} a {a} mutate {MUT or 'none'}: {'PASS' if ok else 'FAIL'}")
    return 0 if ok else 1


if __name__ == "__main__":
    mode = sys.argv[1]
    sys.exit(mode_run(sys.argv[2]) if mode == "run" else mode_plant())
