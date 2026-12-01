"""#1129, band 2 at the join in s form (raw README, "Band 2 in s form", written before any s-form run).
s_k = (1 - t)^(-kN) A_k, so E^k A_k = ((1 + a) t)^(kN) s_k. Since δ_k ((1 - t)^(kN) s) = (1 - t)^(kN) δ^s_k s with
δ^s_k s = (1 - t)(t s' + kN s), and every grade-k term is linear in A_k or a product of lower grades (A_i carries
(1 - t)^(iN)), the s-form equations are band2.py's with δ_k -> δ^s_k, the grade-1 forcing ((1 + a) t)^-N EQ(A_0)
(band2's without its (1 - t)^N factor), and Q_2 formed from s_1 with δ^s_1. On s̃ = t s:
(t δ^s_k s)_j = (j + kN - 1) s̃_j - (j + kN - 2) s̃_(j-1) (band2: -(j - 2)). W*'s s_1 = (1 - t)^-N W*, exact to order J.
Why: at t_J the A-form band-k series cancels by about 0.097 kN decades (binomial hump; join run 2), while
(1 - t)^-N W*'s terms at t_J do not cancel (band_reweight.py: gap -1.6 decades against W*'s 61.3 at D 1e3).
Usage (from this folder):
  band2s.py v1 AMPL.npz STATE.npz [--B=1024] [--json=OUT]
  band2s.py xa AMPL.npz STATE.npz [--B=1024] [--json=OUT]
  band2s.py join AMPL.npz STATE.npz [--B=425] [--bref=1024] [--p=16] [--L=n] [--ltail=20] [--json=OUT]
v1: s_1 from the s-form grade-1 recurrence (F alone) against (1 - t)^-N W* (exact) at orders 0..min(J, N - 2); PASS iff
  max_θ |s_1 - s_1*|_j / max_θ |s_1*|_j <= 1e-100 at every (field, j) whose propagated split error is <= 1e-110.
  Control d1 (α(j) + 1) must FAIL.
xa: A_2 two ways at orders 0..min(J, N - 2): s-form s̃_2 against (1 - t)^-2N times band2's A-form Ã_2 (V2 passed);
  PASS iff max_θ |diff|_m / max_θ |s̃_2|_m <= 1e-100 at every m whose conversion allowance (log10 of the largest
  product term over |s̃_2|_m, minus B log10 2, plus 3) is <= -110. Control be0 (the s-form forcing solved with the A-form
  subdiagonal -(j - 2)) must FAIL.
join: as band2.py join with A_2 = (1 - t)^2N s_2 (Taylor product at t_J). The bar, the controls (no2, k1) and the
  truncation rule (s summed to L - ltail against L, at bref, through to E A_2 against |Y_m|, <= 1e-70; otherwise
  INCONCLUSIVE, exit 2) are band2.py's. Also prints s̃_2's terms at t_J at checkpoints."""
import sys
import json
import math
import time

import numpy as np
from flint import arb, fmpz_poly, fmpq_poly, fmpq, ctx

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import a1_step as a1  # noqa: E402
import band2 as b2  # noqa: E402
from band1_family import FIELDS, OUTF, opt  # noqa: E402

EQS = a1.EQS
lgm, zeros = b2.lgm, b2.zeros
V1_BAR, V1_ERR, XA_BAR, Y_BAR, TRUNC_BAR = -100.0, -110.0, -100.0, -64.0, -70.0
L10_2 = math.log10(2)


def nb(p, n):
    """(1 - t)^-p to order n - 1 (exact integers)"""
    return fmpz_poly([math.comb(p + m - 1, m) for m in range(n)])


class OpsS(b2.Ops):
    sform = True

    def __init__(self, pr, Rq, Lc, B):
        super().__init__(pr, Rq, Lc, B)
        N, M, a = pr.N, pr.M, pr.a
        self.F1 = {}
        for e in EQS:
            sc = fmpq(1, (1 << pr.T[e]) * (1 + a) ** N)
            ps = []
            for i in range(M):
                f = fmpq_poly(fmpz_poly(Rq[e][i][:Lc])) * sc
                ps.append(f if e in ("X", "G") else self.ml(self.t, f))
            self.F1[e] = b2.to_arb(ps, Lc, B)
        print("s form: F = ((1 + a) t)^-N EQ(A_0)", flush=True)

    def q2(self, A1, drop_q=False):
        """band2.Ops.q2 with δ^s_1 f = t (1 - t) f' + N (1 - t) f and A1 = s_1"""
        N, o1, ml = self.pr.N, self.o1, self.ml
        d0 = self.d0
        saved = self.d0
        # band2's q2 forms d1 = d0(f) + N f; give it d0(f) + N (1 - t) f - N f so that the sum is δ^s_1 f
        self.d0 = lambda f: d0(f) + N * ml(o1, f) - N * f  # noqa: E731
        try:
            return super().q2(A1, drop_q)
        finally:
            self.d0 = saved


def s1_polys(pr, nx, extra=None):
    """s_1 = (1 - t)^-N W* per field and node: exact orders < nx, then extra[f] (arrays, orders nx..)"""
    out = {}
    nbp = fmpq_poly(nb(pr.N, nx))
    for f in FIELDS:
        out[f] = []
        for i in range(pr.M):
            w = fmpq_poly([fmpq(pr.B[f][i][j]) / pr.den for j in range(nx)]).mul_low(nbp, nx)
            wc = w.coeffs()
            cf = [wc[j] if j < len(wc) else fmpq(0) for j in range(nx)]
            if extra is not None:
                cf += [b2.q_of(y) for y in extra[f][:, i]]
            out[f].append(fmpq_poly(cf))
    return out


def s1_err(pr, n):
    """per (field, j < n): log10 of the propagated split error of s_1*_j over max_θ |s_1*_j| (floats in log space);
    also s_1*'s coefficient lists"""
    ls = b2.lost(pr)
    S = s1_polys(pr, n)
    S = {f: [S[f][i].coeffs() for i in range(pr.M)] for f in FIELDS}  # coefficient lists, formed once
    lnb = [math.lgamma(pr.N + m) / math.log(10) - math.lgamma(m + 1) / math.log(10) - math.lgamma(pr.N) / math.log(10)
           for m in range(n)]
    out = {}
    ctx.prec = 1024
    for f in FIELDS:
        lw = [max(a1.lg(arb(fmpq(pr.B[f][i][j]) / pr.den)) for i in range(pr.M)) for j in range(n)]
        e = [ls[f][j] - pr.dps + lw[j] for j in range(n)]
        out[f] = []
        for j in range(n):
            s = max(a1.lg(arb(S[f][i][j])) if j < len(S[f][i]) else -math.inf for i in range(pr.M))
            xs = [lnb[j - i] + e[i] for i in range(j + 1)]
            mx = max(xs)
            err = mx + math.log10(sum(10 ** (x - mx) for x in xs))  # Σ_i C(N + i - 1, i) err_W(j - i)
            out[f].append(err - s)
    return out, S


def mode_v1(pr, Rq, out):
    B = int(opt("B", "1024"))
    n = min(pr.J, pr.N - 2) + 1
    ops = OpsS(pr, Rq, n + 3, B)
    errs, S = s1_err(pr, n)
    ctx.prec = B
    Sa = {f: [np.array([arb(S[f][i][j]) if j < len(S[f][i]) else arb(0) for i in range(pr.M)],
                       dtype=object) for j in range(n)] for f in FIELDS}
    res = {}
    for lab, d1 in (("main", False), ("d1", True)):
        At, info = b2.solve(ops, ops.F1, 1, n, d1=d1, lab=lab)
        rows = {f: [(lgm(At[f][j + 1] - Sa[f][j]) - lgm(Sa[f][j]), errs[f][j]) for j in range(n)] for f in FIELDS}
        judged = [r for f in FIELDS for r in rows[f] if r[1] <= V1_ERR]
        worst = max(r[0] for r in judged)
        res[lab] = {"worst_rel": worst, "n_judged": len(judged), "n": n * len(FIELDS), **info, "pass": worst <= V1_BAR,
                    "per_order": {f: [round(r[0], 2) for r in rows[f]] for f in FIELDS}}
        print(f"V1s {lab}: worst max_θ|s_1 - s_1*|/max_θ|s_1*| over {len(judged)} of {n * len(FIELDS)} (field, order) "
              f"pairs with propagated split error <= 1e{V1_ERR:.0f}: 1e{worst:.1f} (bar 1e{V1_BAR:.0f}): "
              f"{'PASS' if worst <= V1_BAR else 'FAIL'}", flush=True)
    out["V1s"] = res
    out["split_err_worst"] = max(max(v) for v in errs.values())
    ok = res["main"]["pass"] and not res["d1"]["pass"]
    print(f"V1s: {'PASS' if res['main']['pass'] else 'FAIL'}; control d1 "
          f"{'fired' if not res['d1']['pass'] else 'DID NOT FIRE'}", flush=True)
    return 0 if ok else 1


def mode_xa(pr, Rq, out):
    B = int(opt("B", "1024"))
    N, M = pr.N, pr.M
    L = min(pr.J, N - 2)
    opsA = b2.Ops(pr, Rq, L + 3, B)
    AtA, infoA = b2.solve(opsA, opsA.q2(b2.a1_polys(pr, pr.J + 1)), 2, L, lab="A form")
    del opsA
    opsS = OpsS(pr, Rq, L + 3, B)
    frc = opsS.q2(s1_polys(pr, pr.J + 1))
    AtS, infoS = b2.solve(opsS, frc, 2, L, lab="s form")
    OpsS.sform = False
    try:
        At0, info0 = b2.solve(opsS, frc, 2, L, lab="be0 (A-form subdiagonal)")
    finally:
        OpsS.sform = True
    ctx.prec = B
    nbv = [arb(math.comb(2 * N + m - 1, m)) for m in range(L + 1)]
    conv = {f: [sum((nbv[i] * AtA[f][m - i] for i in range(m + 1)), zeros(M)) for m in range(L + 1)] for f in FIELDS}
    big = {f: [max(lgm(nbv[i] * AtA[f][m - i]) for i in range(m + 1)) for m in range(L + 1)] for f in FIELDS}
    res = {}
    for lab, At in (("main", AtS), ("be0", At0)):
        rows = []
        for f in FIELDS:
            for m in range(L + 1):
                s = lgm(At[f][m])
                if s == -math.inf:
                    continue
                allow = big[f][m] - s - B * L10_2 + 3
                rows.append((lgm(At[f][m] - conv[f][m]) - s, allow, f, m))
        judged = [r for r in rows if r[1] <= -110]
        worst = max(judged)
        res[lab] = {"worst": worst[0], "at": [worst[2], worst[3]], "n_judged": len(judged), "n": len(rows),
                    "allow_worst": max(r[1] for r in rows), "pass": worst[0] <= XA_BAR}
        print(f"xa {lab}: worst max_θ|s̃_2 - (1 - t)^-2N Ã_2|/max_θ|s̃_2| over {len(judged)} of {len(rows)} (field, "
              f"order) pairs with allowance <= 1e-110: 1e{worst[0]:.1f} at {worst[2]} order {worst[3]} (bar "
              f"1e{XA_BAR:.0f}): {'PASS' if worst[0] <= XA_BAR else 'FAIL'}; worst allowance "
              f"1e{res[lab]['allow_worst']:.1f}", flush=True)
    out["xa"] = res
    out["solves"] = {"A": infoA, "s": infoS, "be0": info0}
    ok = res["main"]["pass"] and not res["be0"]["pass"]
    print(f"xa: {'PASS' if res['main']['pass'] else 'FAIL'}; control be0 "
          f"{'fired' if not res['be0']['pass'] else 'DID NOT FIRE'}", flush=True)
    return 0 if ok else 1


def a2_from_s(pr, At, tq, B, k=2, Lt=None):
    """A_2's Taylor coefficients at tq (orders 0..11) from s̃: s's Taylor (b2.a2_at) times (1 - t)^(kN)'s"""
    sT, last, hump = b2.a2_at(pr, At, tq, B, Lt=Lt)
    ctx.prec = B
    n, tc = 12, arb(tq)
    om = 1 - tc
    bt = [arb(math.comb(k * pr.N, i)) * (-1) ** i * om ** (k * pr.N - i) for i in range(n)]
    A2T = {f: np.array([sum((bt[i] * sT[f][m - i] for i in range(m + 1)), zeros(pr.M)) for m in range(n)],
                       dtype=object) for f in FIELDS}
    return A2T, last, hump


def mode_join(pr, Rq, out):
    B, Bref, p = int(opt("B", "425")), int(opt("bref", "1024")), int(opt("p", "16"))
    N, J, M = pr.N, pr.J, pr.M
    assert J <= N - 2, (J, N)
    L = int(opt("L", str(J)))
    LT = int(opt("ltail", "20"))
    tJ = fmpq(1, 2 + pr.a)
    lt = math.log10(1 / (2 + pr.a))
    ext = None
    if L + 2 > J:
        ops1 = OpsS(pr, Rq, L + 6, Bref)
        At1, info1 = b2.solve(ops1, ops1.F1, 1, L + 3, lab="s_1 extension")
        S0 = s1_polys(pr, J + 1)
        S0 = {f: [S0[f][i].coeffs() for i in range(M)] for f in FIELDS}
        ctx.prec = Bref
        dS = max(lgm(At1[f][j + 1] - np.array([arb(S0[f][i][j]) if j < len(S0[f][i]) else arb(0)
                                                for i in range(M)], dtype=object))
                 - max(a1.lg(arb(S0[f][i][j])) if j < len(S0[f][i]) else -math.inf for i in range(M))
                 for f in FIELDS for j in range(J + 1))
        print(f"s_1 extension: orders {J + 1}..{L + 2} from the s-form grade-1 recurrence at {Bref} bits; against "
              f"(1 - t)^-N W* on orders 0..{J}: worst max_θ|diff|_j/max_θ|s_1*|_j 1e{dS:.1f}", flush=True)
        r1 = [max(lgm(At1[f][j + 1]) for f in FIELDS) for j in range(L + 3)]
        c1 = {j: round(r1[j] + j * lt, 1) for j in sorted(set(list(range(0, L + 3, 50)) + [J, L + 2]))
              if r1[j] > -math.inf}
        print("  s_1 (diagnostic): log10 max|s_1,j| t_J^j: " + " ".join(f"{j}:{v}" for j, v in c1.items()),
              flush=True)
        out["s1_cps"] = c1
        ext = {f: At1[f][J + 2: L + 4] for f in FIELDS}
        out["s1_ext"] = {"orders": [J + 1, L + 2], "bits": Bref, "vs_exact": dS, "solve": info1, "cps": c1}
        del ops1, At1
    S1 = s1_polys(pr, J + 1, ext)
    runs = {}
    for BB, labs in ((B, (("main", 2), ("k1", 1))), (Bref, (("ref", 2),))):
        ops = OpsS(pr, Rq, L + 3, BB)
        frc = ops.q2(S1)
        for lab, k in labs:
            At, info = b2.solve(ops, frc, k, L, lab=lab)
            rows = [max(lgm(At[f][m]) for f in FIELDS) for m in range(L + 1)]
            cps = {m: round(rows[m] + m * lt, 1) for m in sorted(set(list(range(0, L + 1, 50)) + [L]))
                   if rows[m] > -math.inf}
            print(f"  {lab}: log10 max|s̃_m| t_J^m: " + " ".join(f"{m}:{v}" for m, v in cps.items()), flush=True)
            runs[lab] = (At, {**info, "bits": BB, "cps": cps})
        del ops, frc
    a1.build_mats(pr, Rq, B)
    C = a1.center(pr, tJ, p, B, cancel=True, wstar=True)
    d = a1.round_cd(pr, C, B, a1.OmMats(pr))
    print(f"center at t_J, {B} bits: radius 2^{C.rad:.0f} (bar 2^{a1.RAD_BAR})", flush=True)
    A2 = {}
    for lab in ("main", "k1", "ref"):
        A2[lab], last, hump = a2_from_s(pr, runs[lab][0], tJ, B)
        runs[lab][1]["last_term_rel"], runs[lab][1]["hump"] = last, hump
    ctx.prec = B
    dA = max(lgm(A2["main"][f][m] - A2["ref"][f][m]) - lgm(A2["ref"][f][m]) for f in FIELDS for m in range(12))
    A2t, _, _ = a2_from_s(pr, runs["ref"][0], tJ, B, Lt=L - LT)
    ctx.prec = B
    Wd = {f: np.array(C.WT[f], dtype=object) for f in FIELDS}
    trunc = []
    for m in range(11):
        y = max(lgm(np.array(C.A0[f][m], dtype=object) + b2.sconv(C.E, Wd[f], m, M)) for f in FIELDS)
        dt = max(lgm(b2.sconv(C.E, A2["ref"][f] - A2t[f], m, M)) for f in FIELDS)
        trunc.append(dt - y)
    tr = max(trunc)
    print(f"truncation of s_2 at t_J (ref): max_m |E (A_2,L - A_2,L-{LT})|_m / |Y_m| 1e{tr:.1f} (orders 0..10; bar "
          f"1e{TRUNC_BAR:.0f}): {'OK' if tr <= TRUNC_BAR else 'NOT CONVERGED'}", flush=True)
    print("  per order: " + " ".join(f"{m}:{v:.1f}" for m, v in enumerate(trunc)), flush=True)
    res = {}
    for lab, a2 in (("main", A2["main"]), ("no2", None), ("k1", A2["k1"]), ("ref", A2["ref"])):
        r = b2.e1_join(pr, C, d, a2)
        r["pass"] = r["Y"] <= Y_BAR and C.rad <= a1.RAD_BAR
        if lab in runs:
            r["solve"] = runs[lab][1]
        res[lab] = r
        print(f"E1 at t_J, {lab}: W-scale worst " + ", ".join(f"{e} 1e{r['W_worst'][e]:.1f}" for e in EQS)
              + "; Y-scale worst " + ", ".join(f"{e} 1e{r['Y_worst'][e]:.1f}" for e in EQS)
              + f": Y 1e{r['Y']:.1f} against 1e{Y_BAR:.0f}: {'PASS' if r['pass'] else 'FAIL'}", flush=True)
        print(f"  {lab} Y-scale per order: " + " ".join(f"{m}:{max(r['Y_per_order'][e][m] for e in EQS):.1f}"
                                                       for m in range(11)), flush=True)
    for lab in ("main", "k1", "ref"):
        h, hm = runs[lab][1]["hump"]
        print(f"{lab}: s̃'s last term at t_J against its sum 1e{runs[lab][1]['last_term_rel']:.1f}; largest term at "
              f"t_J 1e{h:.1f} (order {hm})", flush=True)
    print(f"A_2 at t_J, {B} bits against {Bref} bits (orders 0..11, relative to A_2): 1e{dA:.1f}", flush=True)
    out.update({"join": res, "A2_B_vs_ref": dA, "center_rad_log2": C.rad, "L": L, "p": p, "B": B, "bref": Bref,
                "trunc": trunc, "trunc_ltail": LT})
    conv = tr <= TRUNC_BAR
    ok = res["main"]["pass"] and not res["no2"]["pass"] and not res["k1"]["pass"] and conv
    verdict = ("PASS" if res["main"]["pass"] else "FAIL") if conv else "INCONCLUSIVE (s_2 not converged)"
    print(f"join (s form): {verdict}; controls no2 {'fired' if not res['no2']['pass'] else 'DID NOT FIRE'}, k1 "
          f"{'fired' if not res['k1']['pass'] else 'DID NOT FIRE'}", flush=True)
    return 0 if ok else (2 if not conv else 1)


def main():
    mode, path, statep = sys.argv[1], sys.argv[2], sys.argv[3]
    T0 = time.time()
    print(f"band2s {mode} start {b2.utc()}; {' '.join(sys.argv[4:])}", flush=True)
    pr = a1.load(path, statep, opt("mob", a1.MOBDEF))
    Rq = a1.residuals(pr)
    out = {"mode": mode, "src": path, "D": pr.D, "N": pr.N, "M": pr.M, "a": pr.a, "J": pr.J, "argv": sys.argv[1:]}
    rc = {"v1": mode_v1, "xa": mode_xa, "join": mode_join}[mode](pr, Rq, out)
    out["rc"], out["sec"] = rc, time.time() - T0
    if opt("json"):
        json.dump(out, open(opt("json"), "w"), indent=1, default=str)
    print(f"band2s {mode}: rc {rc}; {time.time() - T0:.0f} s; end {b2.utc()}", flush=True)
    return rc


if __name__ == "__main__":
    sys.exit(main())
