"""#1129, band 2 at the join (raw README, "Band 2 at the join", written 2026-12-01 20:25 UTC, before any band-2 run).
Y = A_0 + E A_1 + E^2 A_2 + ..., E = ((1 + a) t/(1 - t))^N, A_0 = the series' orders < N. Since
t (1 - t) d/dt (E^k w) = E^k δ_k w, δ_k w = t (1 - t) w' + k N w, grade k of the five equations is L_k A_k + Q_k = 0:
L_k is the linearization at A_0 with δ_k for t (1 - t) d/dt, Q_1 = E^-1 EQ(A_0) (a1_step's exact residual
coefficients), Q_2 the part of grade 2 quadratic in A_1 (exact, python-flint fmpq_poly from A_0 and W*). The equations
are a1_step's with C, A and A+B times t (every derivative appears as δ):
  X  = ξ (ωD_e X - (n - 1) X) - (X + 1) S,  S = (ξ U^2 + (1 - t) V^2)/2 - ξ c U V,  ξ = 1 + a t
  G  = G (1 + X) + (n - 1) c X
  tC = ξ δc + t (1 + a) G/2
  tA = -2 ξ (δU - c δV) + t (1 + a)(ωD_o U - G V)
  tAB = 2 ξ^2 [(c - 1) δU + c δV] - 2 ξ (1 - t) δV + t (1 + a)[ωD_o (ξ U + (1 - t) V) - ξ G (U + V) + (1 - t) V
        - (n - 1) ξ c U]
c_0 = 1 at t = 0, so tAB at order j fixes P = U + V at order j - 1, and A_k is solved as Ã = t A_k (δ_k on A_k is
δ_k - (1 - t) on Ã: (δ̃ Ã)_j = (j + kN - 1) Ã_j - (j - 2) Ã_(j-1)). Per step j: P_(j-1) from tAB_j, then c_j (tC_j),
Q_j (tA_j), X_j (one M x M solve), G_j; the residuals of order j - 1 (X, G, C, A) and j (AB) are formed again once
P_(j-1) is set (self-check). Arithmetic: arb midpoints at B bits; A_0, W*, Q_1 and Q_2 exact, rounded to B once.

Usage (from this folder):
  band2.py v1 AMPL.npz STATE.npz [--B=1024] [--json=OUT]
  band2.py v2 AMPL.npz STATE.npz [--B=1024] [--json=OUT]
  band2.py join AMPL.npz STATE.npz [--B=425] [--bref=1024] [--p=16] [--json=OUT]
v1: grade 1 from Q_1 alone against W*'s exact orders 0..min(J, N - 2) (A_1 = Ã_(j+1)); PASS iff max_θ |A_1 - W*|_j
  / max_θ |W*|_j <= 1e-100 at every (field, j) whose split error 10^(lost - dps) is <= 1e-110. The control (in the same
  run) is d1: α(j) = j + kN in place of j + kN - 1; it must FAIL. Exit 0 iff V1 passes and d1 fires.
v2 (J >= 2N - 2): W* - A_1 at orders N - 1..2N - 2 against E A_2; PASS iff max_θ |W* - A_1 - E A_2|_j / max_θ
  |(E A_2)_j| <= 1e-60 at every such j. Controls in the same run, each must FAIL: no2 (no A_2), k1 (A_2 solved with
  δ_1), q (Q_2's tAB term 2 ξ^2 c_1 δ_1 P_1 dropped). Exit 0 iff V2 passes and all three fire.
join (J <= N - 2, so W*'s orders 0..J are A_1's): A_2 from Q_2 at B bits (and at bref bits, and the k1 control at B);
  a1_step's E1 at t_J (center data and arithmetic at B bits) with W = W* + E A_2. W-scale: a1_step's per-order defect;
  Y-scale: W-scale + log10(max |(E W)_m| / max |Y_m|), Y = A_0 + E W, max over fields and θ. PASS iff the Y-scale worst
  over orders 0..10 and the five equations is <= -64 and the center radius check holds. Controls, each must FAIL: no2
  (W = W*) and k1. Exit 0 iff the main run passes and both controls fire.
--L=n: Ã's order (default J). Past J, A_1's orders J+1..L+2 come from the grade-1 recurrence at bref bits (checked
  against W* on orders 0..J, reported). Truncation (README amendment of 2026-12-01, before join run 2): E (A_2 summed to
  L - ltail) against E (A_2 summed to L), at bref, per Taylor order 0..10 against |Y_m|, must be <= 1e-70; otherwise the
  verdict is INCONCLUSIVE (exit 2). --ltail=n (default 20)."""
import sys
import json
import math
import time

import numpy as np
from flint import arb, arb_mat, fmpz_poly, fmpq_poly, fmpq, ctx

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import a1_step as a1  # noqa: E402
from band1_family import FIELDS, OUTF, opt, lg_int, fix_all, split  # noqa: E402

EQS = a1.EQS
L10_2 = math.log10(2)
V1_BAR, V1_ERR, V2_BAR, Y_BAR, TRUNC_BAR = -100.0, -110.0, -60.0, -64.0, -70.0
lg, lgmax, zeros, mids, matvec = a1.lg, a1.lgmax, a1.zeros, a1.mids, a1.matvec


def utc():
    return time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime())


def lgm(v):
    return max((lg(x) for x in v), default=-math.inf) if not np.isscalar(v) else -math.inf


def q_of(x):
    """an arb's midpoint as an exact fmpq"""
    m, e = x.mid().man_exp()
    m, e = int(m), int(e)
    return fmpq(m << e) if e >= 0 else fmpq(m, 1 << -e)


def to_arb(polys, Lc, B):
    """per-node fmpq_poly list -> (Lc, M) array of B-bit midpoints"""
    ctx.prec = B
    M = len(polys)
    out = zeros((Lc, M))
    for i, p in enumerate(polys):
        cf = p.coeffs()
        for j in range(min(Lc, len(cf))):
            if cf[j] != 0:
                out[j, i] = arb(cf[j]).mid()
    return out


class Ops:
    """L_k's coefficient series at A_0 (exact, then B-bit midpoints), and Q_1 in Ã form"""

    def __init__(self, pr, Rq, Lc, B):
        t0 = time.time()
        N, M, a, n1 = pr.N, pr.M, pr.a, pr.n1
        self.pr, self.Lc, self.B = pr, Lc, B
        ml = lambda p, q: p.mul_low(q, Lc)  # noqa: E731
        t, xi, o1, tt1 = fmpq_poly([0, 1]), fmpq_poly([1, a]), fmpq_poly([1, -1]), fmpq_poly([0, 1, -1])
        self.ml, self.t, self.xi, self.o1 = ml, t, xi, o1
        self.xi2 = xi2 = ml(xi, xi)
        d0 = lambda f: ml(tt1, f.derivative())  # noqa: E731
        self.d0 = d0
        sA = fmpq(1, 1 << pr.Pa)
        self.A0 = A0 = {f: [fmpq_poly([pr.A0[f][k][i] for k in range(N)]) * sA for i in range(M)] for f in FIELDS}
        ser = {k: [] for k in ("cXx", "cXu", "cXv", "cXc", "cGg", "cGx", "cGc", "cAdv", "cAc", "cAv", "cAg", "cBdu",
                               "cBdv", "cBc", "cBu", "cBv", "cBg", "S0")}
        ap1 = 1 + a
        for i in range(M):
            U0, V0, X0, c0, G0 = (A0[f][i] for f in FIELDS)
            assert c0.coeffs()[0] == 1, (i, "c_0 at t = 0 is not 1")
            S0 = (ml(xi, ml(U0, U0)) + ml(o1, ml(V0, V0))) * fmpq(1, 2) - ml(xi, ml(c0, ml(U0, V0)))
            X1p = X0 + 1
            ser["S0"].append(S0)
            ser["cXx"].append(-(n1 * xi + S0))
            ser["cXu"].append(-ml(X1p, ml(xi, U0 - ml(c0, V0))))
            ser["cXv"].append(-ml(X1p, ml(o1, V0) - ml(xi, ml(c0, U0))))
            ser["cXc"].append(ml(X1p, ml(xi, ml(U0, V0))))
            ser["cGg"].append(X1p)
            ser["cGx"].append(G0 + n1 * c0)
            ser["cGc"].append(n1 * X0)
            ser["cAdv"].append(2 * ml(xi, c0))
            ser["cAc"].append(2 * ml(xi, d0(V0)))
            ser["cAv"].append(-ap1 * ml(t, G0))
            ser["cAg"].append(-ap1 * ml(t, V0))
            ser["cBdu"].append(2 * ml(xi2, c0 - 1))
            ser["cBdv"].append(2 * ml(xi2, c0) - 2 * ml(xi, o1))
            ser["cBc"].append(2 * ml(xi2, d0(U0) + d0(V0)) - ap1 * n1 * ml(t, ml(xi, U0)))
            ser["cBu"].append(ap1 * ml(t, -ml(xi, G0) - n1 * ml(xi, c0)))
            ser["cBv"].append(ap1 * ml(t, -ml(xi, G0) + o1))
            ser["cBg"].append(-ap1 * ml(t, ml(xi, U0 + V0)))
        # order-0 coefficients that the solve takes to be zero exactly (c_0(0) = 1, or a factor t)
        for k in ("cAc", "cAv", "cAg", "cBdu", "cBdv", "cBc", "cBu", "cBv", "cBg"):
            assert all(len(p.coeffs()) == 0 or p.coeffs()[0] == 0 for p in ser[k]), k
        self.exact = ser
        self.K = {k: to_arb(v, Lc, B) for k, v in ser.items()}
        # Q_1 in Ã form: X, G: (1 + a)^-N (1 - t)^N sum_j R[N-1+j] t^j 2^-T; C, A, AB: the same times t (T_C = Pa + 1
        # absorbs eC = 2 EQ_C)
        binN = fmpz_poly([(-1) ** j * math.comb(N, j) for j in range(min(N, Lc) + 1)])
        self.F1 = {}
        self.F1_0 = {}
        for e in EQS:
            sc = fmpq(1, (1 << pr.T[e]) * (1 + a) ** N)
            ps = []
            for i in range(M):
                f = fmpq_poly(fmpz_poly(Rq[e][i][:Lc]).mul_low(binN, Lc)) * sc
                ps.append(f if e in ("X", "G") else ml(t, f))
            self.F1[e] = to_arb(ps, Lc, B)
        ctx.prec = B
        omDe, omDo = a1.OmMats(pr).get(B)
        self.omDe, self.omDo = omDe, omDo
        K = self.K
        self.JX = arb_mat(M, M, [omDe[i, j] + (K["cXx"][0, i] if i == j else 0) for i in range(M) for j in range(M)])
        eye = arb_mat(M, M, [1 if i == j else 0 for i in range(M) for j in range(M)])
        self.JXinv = self.JX.solve(eye, algorithm="approx")
        print(f"L_k's series and Q_1 to order {Lc - 1} at {B} bits in {time.time() - t0:.0f} s", flush=True)

    def mp(self, al1):
        """M_P for P_(j-1) in tAB_j, from the rounded series: (coef_u + coef_v)/2 + (1 + a) ωD_o, coef_u =
        cBdu_1 α(j-1) + cBu_1"""
        M, K, a = self.pr.M, self.K, self.pr.a
        dg = [(K["cBdu"][1, i] * al1 + K["cBu"][1, i] + K["cBdv"][1, i] * al1 + K["cBv"][1, i]) / 2 for i in range(M)]
        return arb_mat(M, M, [(1 + a) * self.omDo[i, j] + (dg[i] if i == j else 0) for i in range(M) for j in range(M)])

    def q2(self, A1, drop_q=False):
        """Q_2 in Ã form (t Q_2), exact from A_0 and A_1 (per field, per node fmpq_poly), rounded to B"""
        t0 = time.time()
        pr, ml, t, xi, o1, xi2 = self.pr, self.ml, self.t, self.xi, self.o1, self.xi2
        N, M, a, n1 = pr.N, pr.M, pr.a, pr.n1
        ap1 = 1 + a
        d1 = lambda f: self.d0(f) + N * f  # noqa: E731
        out = {e: [] for e in EQS}
        for i in range(M):
            U0, V0, X0, c0, G0 = (self.A0[f][i] for f in FIELDS)
            U1, V1, X1, c1, G1 = (A1[f][i] for f in FIELDS)
            S1 = (ml(xi, ml(U0, U1)) + ml(o1, ml(V0, V1))
                  - ml(xi, ml(c1, ml(U0, V0)) + ml(c0, ml(U0, V1) + ml(U1, V0))))
            S2 = ((ml(xi, ml(U1, U1)) + ml(o1, ml(V1, V1))) * fmpq(1, 2)
                  - ml(xi, ml(c0, ml(U1, V1)) + ml(c1, ml(U0, V1) + ml(U1, V0))))
            qX = -ml(X0 + 1, S2) - ml(X1, S1)
            qG = ml(G1, X1) + n1 * ml(c1, X1)
            qC = fmpq_poly([])
            qA = 2 * ml(xi, ml(c1, d1(V1))) - ap1 * ml(t, ml(G1, V1))
            qAB = ap1 * ml(t, -ml(xi, ml(G1, U1 + V1)) - n1 * ml(xi, ml(c1, U1)))
            if not drop_q:
                qAB = qAB + 2 * ml(xi2, ml(c1, d1(U1) + d1(V1)))
            for e, q in zip(EQS, (qX, qG, qC, qA, qAB)):
                out[e].append(ml(t, q))
        res = {e: to_arb(out[e], self.Lc, self.B) for e in EQS}
        print(f"Q_2{' (tAB term c_1 δ_1 P_1 dropped)' if drop_q else ''} formed in {time.time() - t0:.0f} s",
              flush=True)
        return res


def solve(ops, frc, k, L, d1=False, lab=""):
    """Ã = t A_k to order L (every field), from the Ã-form forcing frc[e] ((>= L+2, M) arrays). Returns the arrays
    (L+1, M) of u, v, c, x, g and the self-check: per equation, the worst over orders of log10 |residual| over the
    largest of its terms."""
    t0 = time.time()
    pr, K = ops.pr, ops.K
    N, M, a = pr.N, pr.M, pr.a
    ctx.prec = ops.B
    assert ops.Lc >= L + 2, (ops.Lc, L)
    ap1, hap1 = arb(1 + a), arb(1 + a) / 2
    Z = lambda: zeros((L + 2, M))  # noqa: E731
    u, v, c, x, g, du, dv, dc, Ou, Ov, Dex = (Z() for _ in range(11))
    al = lambda m: m + k * N - 1 + (1 if d1 else 0)  # noqa: E731
    be = lambda m: -(m - 2 + (k * N if getattr(ops, "sform", False) else 0))  # noqa: E731  (s form: band2s.py)
    X1p0 = K["cGg"][0]

    def upd(w, dw, m):
        dw[m] = al(m) * w[m] + (be(m) * w[m - 1] if m else 0)

    def cvK(Kn, w, m, lo=0):
        if m < lo:
            return zeros(M)
        i = np.arange(lo, m + 1)
        return (K[Kn][i] * w[m - i]).sum(axis=0)

    def rX(m):
        return [Dex[m] + (a * Dex[m - 1] if m else 0), cvK("cXx", x, m), cvK("cXu", u, m), cvK("cXv", v, m),
                cvK("cXc", c, m), frc["X"][m]]

    def rG(m):
        return [cvK("cGg", g, m), cvK("cGx", x, m), cvK("cGc", c, m), frc["G"][m]]

    def rC(m):
        p = [dc[m] + (a * dc[m - 1] if m else 0), frc["C"][m]]
        return p + ([hap1 * g[m - 1]] if m else [])

    def rA(m):
        p = [-2 * (du[m] + (a * du[m - 1] if m else 0)), cvK("cAdv", dv, m), frc["A"][m]]
        if m:
            p += [cvK("cAc", c, m, 1), ap1 * Ou[m - 1], cvK("cAv", v, m, 1), cvK("cAg", g, m, 1)]
        return p

    def rAB(m):
        p = [cvK("cBdu", du, m, 1), cvK("cBdv", dv, m, 1), cvK("cBc", c, m, 1), cvK("cBu", u, m, 1),
             cvK("cBv", v, m, 1), cvK("cBg", g, m, 1), ap1 * (Ou[m - 1] + Ov[m - 1]), frc["AB"][m]]
        if m >= 2:
            p.append(ap1 * (a * Ou[m - 2] - Ov[m - 2]))
        return p

    def tot(parts):
        s = parts[0]
        for q in parts[1:]:
            s = s + q
        return s

    chk = {e: -math.inf for e in EQS}
    chk_at = {e: None for e in EQS}

    def check(e, parts, m):
        sc = max(lgm(q) for q in parts)
        if sc == -math.inf:
            return
        r = lgm(tot(parts)) - sc
        if r > chk[e]:
            chk[e], chk_at[e] = r, m

    for m in range(L + 2):
        if m >= 1:
            r = tot(rAB(m))
            Pm = ops.mp(al(m - 1)).solve(arb_mat(M, 1, list(-r)), algorithm="approx")
            Pm = mids(np.array(Pm.entries(), dtype=object))
            u[m - 1] = mids(u[m - 1] + Pm / 2)
            v[m - 1] = mids(v[m - 1] + Pm / 2)
            upd(u, du, m - 1)
            upd(v, dv, m - 1)
            Ou[m - 1] = matvec(ops.omDo, u[m - 1])
            Ov[m - 1] = matvec(ops.omDo, v[m - 1])
            check("AB", rAB(m), m)
            for e, fn in (("X", rX), ("G", rG), ("C", rC), ("A", rA)):
                check(e, fn(m - 1), m - 1)
        if m == L + 1:
            break
        upd(c, dc, m)
        c[m] = mids(-tot(rC(m)) / al(m))
        upd(c, dc, m)
        upd(u, du, m)
        upd(v, dv, m)
        Qm = mids(tot(rA(m)) / (2 * al(m)))
        u[m], v[m] = mids(Qm / 2), mids(-Qm / 2)
        upd(u, du, m)
        upd(v, dv, m)
        Ou[m] = matvec(ops.omDo, u[m])
        Ov[m] = matvec(ops.omDo, v[m])
        x[m] = mids(-matvec(ops.JXinv, tot(rX(m))))
        Dex[m] = matvec(ops.omDe, x[m])
        g[m] = mids(-tot(rG(m)) / X1p0)
    out = {"U": u[: L + 1], "V": v[: L + 1], "X": x[: L + 1], "c": c[: L + 1], "G": g[: L + 1]}
    out["Q"] = out["U"] - out["V"]
    sec = time.time() - t0
    print(f"solve {lab}: grade {k}{', d1' if d1 else ''}, Ã to order {L}, {ops.B} bits, {sec:.0f} s; self-check "
          "(worst log10 |residual|/max term): " + ", ".join(f"{e} {chk[e]:.1f} (order {chk_at[e]})" for e in EQS),
          flush=True)
    return out, {"check": chk, "check_at": chk_at, "sec": sec}


def wstar_arr(pr, B, nord):
    ctx.prec = B
    return {f: np.array([[arb(fmpq(pr.B[f][i][j]) / pr.den).mid() for i in range(pr.M)] for j in range(nord)],
                        dtype=object) for f in OUTF}


def lost(pr):
    """lost[f][j] = log10 max_θ sum_l C(N,l)|y_(N+j-l)| - log10 max_θ |b_j| (the split's cancellation)"""
    r = np.load(pr.path)
    N, J = pr.N, pr.J
    Y = {f: r[f] for f in FIELDS}
    rows = list(range(N, N + J + 1))
    Yi = fix_all(Y, rows, pr.Pfix)
    B, A = split({f: {N + i: Yi[f][i] for i in range(J + 1)} for f in OUTF}, N, J)
    return {f: [max(lg_int(A[f][i][j]) for i in range(pr.M)) - max(lg_int(B[f][i][j]) for i in range(pr.M))
                for j in range(J + 1)] for f in OUTF}


def cmp_v1(pr, At, W, ls, n):
    """per (field, j < n): log10 max_θ |Ã_(j+1) - W*_j| / max_θ |W*_j|, and whether j is judged"""
    rows = {}
    for f in OUTF:
        rows[f] = []
        for j in range(n):
            rel = lgm(At[f][j + 1] - W[f][j]) - lgm(W[f][j])
            err = ls[f][j] - pr.dps
            rows[f].append((rel, err, err <= V1_ERR))
    return rows


def a1_polys(pr, nx, extra=None):
    """A_1 per field and node as fmpq_poly: W*'s exact orders < nx, then extra[f] (arrays, orders nx..)"""
    out = {}
    for f in FIELDS:
        out[f] = []
        for i in range(pr.M):
            cf = [fmpq(pr.B[f][i][j]) / pr.den for j in range(nx)]
            if extra is not None:
                cf += [q_of(y) for y in extra[f][:, i]]
            out[f].append(fmpq_poly(cf))
    return out


def ea2(pr, At, n):
    """(E A_2) at W-orders N-1+j, j < n: (1 + a)^N sum_i C(N+i-1, i) Ã_(j-i)"""
    N = pr.N
    cb = [arb(math.comb(N + i - 1, i)) for i in range(n)]
    s = arb(1 + pr.a) ** N
    return {f: np.array([sum((cb[i] * At[f][j - i] for i in range(j + 1)), zeros(pr.M)) * s for j in range(n)],
                        dtype=object) for f in OUTF}


def mode_v1(pr, Rq, out):
    B = int(opt("B", "1024"))
    n = min(pr.J, pr.N - 2) + 1
    L = n
    ops = Ops(pr, Rq, L + 3, B)
    ls = lost(pr)
    W = wstar_arr(pr, B, n)
    res = {}
    for lab, d1 in (("main", False), ("d1", True)):
        At, info = solve(ops, ops.F1, 1, L, d1=d1, lab=lab)
        rows = cmp_v1(pr, At, W, ls, n)
        judged = [r for f in OUTF for r in rows[f] if r[2]]
        worst = max(r[0] for r in judged)
        P1 = lgm(At["U"][0] + At["V"][0]) - lgm(At["U"][1] + At["V"][1])
        res[lab] = {"worst_rel": worst, "n_judged": len(judged), "n": n * len(OUTF), "P_m1_rel": P1,
                    "per_order": {f: [round(r[0], 2) for r in rows[f]] for f in OUTF}, **info,
                    "pass": worst <= V1_BAR}
        print(f"V1 {lab}: worst max_θ|A_1 - W*|/max_θ|W*| over {len(judged)} of {n * len(OUTF)} (field, order) "
              f"pairs with split error <= 1e{V1_ERR:.0f}: 1e{worst:.1f} (bar 1e{V1_BAR:.0f}): "
              f"{'PASS' if worst <= V1_BAR else 'FAIL'}; P_(-1)/P_0 at grade 1: 1e{P1:.1f}", flush=True)
    out["V1"] = res
    out["lost_max"] = max(max(ls[f][:n]) for f in OUTF)
    out["forcing_order0_XG"] = {e: lgm(ops.F1[e][0]) - lgm(ops.F1[e][1]) for e in ("X", "G")}
    print(f"Q_1's order 0 in X and G (A_1's t^-1 term; must vanish), against its order 1: "
          + ", ".join(f"{e} 1e{v:.1f}" for e, v in out["forcing_order0_XG"].items()), flush=True)
    ok = res["main"]["pass"] and not res["d1"]["pass"]
    print(f"V1: {'PASS' if res['main']['pass'] else 'FAIL'}; control d1 {'fired' if not res['d1']['pass'] else 'DID NOT FIRE'}",
          flush=True)
    return 0 if ok else 1


def mode_v2(pr, Rq, out):
    B = int(opt("B", "1024"))
    N = pr.N
    assert pr.J >= 2 * N - 2, (pr.J, N)
    L1 = 2 * N - 1
    ops = Ops(pr, Rq, L1 + 3, B)
    A1t, info1 = solve(ops, ops.F1, 1, L1, lab="grade 1")
    ls = lost(pr)
    W = wstar_arr(pr, B, 2 * N - 1)
    rows = cmp_v1(pr, A1t, W, ls, N - 1)
    judged = [r for f in OUTF for r in rows[f] if r[2]]
    out["V1_part"] = {"worst_rel": max(r[0] for r in judged), "n_judged": len(judged), **info1}
    print(f"V1 part (orders 0..N-2): 1e{out['V1_part']['worst_rel']:.1f}", flush=True)
    # A_1: W*'s exact orders 0..N-2, order N-1 from the recurrence (Q_2 to order N-1 needs it)
    ext = {f: A1t[f][N: N + 1] for f in FIELDS}
    A1 = a1_polys(pr, N - 1, ext)
    L2 = N - 1
    res = {}
    frcs = {dq: ops.q2(A1, drop_q=dq) for dq in (False, True)}
    for lab, k, dq in (("main", 2, False), ("k1", 1, False), ("q", 2, True)):
        frc = frcs[dq]
        At, info = solve(ops, frc, k, L2, lab=lab)
        e2 = ea2(pr, At, N)
        per = []
        per_no2 = []
        for j in range(N):
            jj = N - 1 + j
            sz = max(lgm(e2[f][j]) for f in OUTF)
            per.append(max(lgm(W[f][jj] - A1t[f][jj + 1] - e2[f][j]) for f in OUTF) - sz)
            per_no2.append(max(lgm(W[f][jj] - A1t[f][jj + 1]) for f in OUTF) - sz)
        allow = [max(ls[f][N - 1 + j] - pr.dps + lgm(W[f][N - 1 + j]) for f in OUTF)
                 - max(lgm(e2[f][j]) for f in OUTF) for j in range(N)]
        P1 = lgm(At["U"][0] + At["V"][0]) - lgm(At["U"][1] + At["V"][1])
        # order 2N-2, per field (reported): grade 3's E^2 A_3 starts there iff A_3 has a double pole, which is P only
        jl, szl = N - 1, max(lgm(e2[f][N - 1]) for f in OUTF)
        last = {f: round(lgm(W[f][2 * N - 2] - A1t[f][2 * N - 1] - e2[f][jl]) - szl, 2) for f in OUTF}
        print(f"V2 {lab}, order 2N-2 per field, against max|E A_2|: " + ", ".join(f"{f} 1e{v}" for f, v in last.items()),
              flush=True)
        res[lab] = {"worst": max(per), "per_order": [round(p, 2) for p in per], "P_m1_rel": P1, "last_per_field": last,
                    "allow_worst": max(allow), **info, "pass": max(per) <= V2_BAR}
        if lab == "main":
            res["no2"] = {"worst": max(per_no2), "per_order": [round(p, 2) for p in per_no2],
                          "pass": max(per_no2) <= V2_BAR}
            print(f"V2 no2: worst 1e{max(per_no2):.1f}", flush=True)
        print(f"V2 {lab}: worst max_θ|W* - A_1 - E A_2|/max_θ|E A_2| over orders N-1..2N-2: 1e{max(per):.1f} (bar "
              f"1e{V2_BAR:.0f}; the series' split error allows 1e{max(allow):.1f}); P_(-1)/P_0 1e{P1:.1f}", flush=True)
    out["V2"] = res
    ok = res["main"]["pass"] and not any(res[c]["pass"] for c in ("no2", "k1", "q"))
    print(f"V2: {'PASS' if res['main']['pass'] else 'FAIL'}; controls " +
          ", ".join(f"{c} {'fired' if not res[c]['pass'] else 'DID NOT FIRE'}" for c in ("no2", "k1", "q")),
          flush=True)
    return 0 if ok else 1


def a2_at(pr, At, tq, B, nord=12, Lt=None):
    """A_2's Taylor coefficients at tq (orders < nord): Ã (orders <= Lt, default all) shifted to tq, times 1/t's
    series. Also: log10 of Ã's last used term at tq against the sum, and Ã's largest term at tq (log10, order)."""
    ctx.prec = B
    M = pr.M
    L = At["U"].shape[0] - 1 if Lt is None else Lt
    S = a1.Smat(arb(tq), L + 1, nord)
    Am = arb_mat(len(FIELDS) * M, L + 1, [At[f][m][i] for f in FIELDS for i in range(M) for m in range(L + 1)])
    AT = a1.blocks(Am * S, FIELDS, M, nord)
    tc = arb(tq)
    inv = [(-1) ** i / tc ** (i + 1) for i in range(nord)]
    ATn = {f: np.array(AT[f], dtype=object) for f in FIELDS}
    out = {f: np.array([sum((inv[i] * ATn[f][m - i] for i in range(m + 1)), zeros(M)) for m in range(nord)],
                       dtype=object) for f in FIELDS}
    last = max(lgm(At[f][L] * tc ** L) - lgm(ATn[f][0]) for f in FIELDS)
    lt = math.log10(float(tq.p) / float(tq.q))
    hump = max((lgm(At[f][m]) + m * lt, m) for f in FIELDS for m in range(L + 1))
    return out, last, hump


def binom_hump(n, tq):
    """max_m log10 C(n, m) tq^m and its m: the binomial expansion of (1 - t)^n at tq"""
    lt = math.log10(float(tq.p) / float(tq.q))
    return max((math.lgamma(n + 1) / math.log(10) - math.lgamma(m + 1) / math.log(10)
                - math.lgamma(n - m + 1) / math.log(10) + m * lt, m) for m in range(n + 1))


def sconv(E, W, m, M):
    return sum((E[i] * W[m - i] for i in range(m + 1)), zeros(M))


def e1_join(pr, C, d, A2T, nord=11):
    M = pr.M
    W = {f: np.array(C.WT[f], dtype=object) for f in FIELDS}
    if A2T is not None:
        EA = {f: np.array([sconv(C.E, A2T[f], m, M) for m in range(12)], dtype=object) for f in FIELDS}
        W = {f: W[f] + EA[f] for f in FIELDS}
    w0 = (W["U"][0], W["V"][0], W["c"][0])
    _, res = a1.orders(pr, d, w0, nord, check=W, lin=False)
    EW = {f: [sconv(C.E, W[f], m, M) for m in range(nord)] for f in FIELDS}
    ratio = []
    for m in range(nord):
        ew = max(lgm(EW[f][m]) for f in FIELDS)
        y = max(lgm(np.array(C.A0[f][m], dtype=object) + EW[f][m]) for f in FIELDS)
        ratio.append(ew - y)
    ysc = {e: [r + ratio[m] for m, r in enumerate(res[e])] for e in EQS}
    return {"W_worst": {e: max(res[e]) for e in EQS}, "Y_worst": {e: max(ysc[e]) for e in EQS},
            "W_per_order": res, "Y_per_order": ysc, "EW_over_Y": ratio,
            "W": max(max(res[e]) for e in EQS), "Y": max(max(ysc[e]) for e in EQS)}


def mode_join(pr, Rq, out):
    B, Bref, p = int(opt("B", "425")), int(opt("bref", "1024")), int(opt("p", "16"))
    N, J = pr.N, pr.J
    assert J <= N - 2, (J, N)
    L = int(opt("L", str(J)))
    LT = int(opt("ltail", "20"))
    tJ = fmpq(1, 2 + pr.a)
    ext = None
    if L + 2 > J:
        # A_1's orders J+1..L+2 from the grade-1 recurrence (V1's) at Bref; A_1_j = Ã_(j+1)
        ops1 = Ops(pr, Rq, L + 6, Bref)
        At1, info1 = solve(ops1, ops1.F1, 1, L + 3, lab="A_1 extension")
        W = wstar_arr(pr, Bref, J + 1)
        ctx.prec = Bref
        dW = max(lgm(At1[f][j + 1] - W[f][j]) - lgm(W[f][j]) for f in OUTF for j in range(J + 1))
        print(f"A_1 extension: orders {J + 1}..{L + 2} from the grade-1 recurrence at {Bref} bits; against W* on "
              f"orders 0..{J}: worst max_θ|A_1 - W*|_j/max_θ|W*|_j 1e{dW:.1f}", flush=True)
        ext = {f: At1[f][J + 2: L + 4] for f in FIELDS}
        out["A1_ext"] = {"orders": [J + 1, L + 2], "bits": Bref, "vs_wstar": dW, "solve": info1}
        del ops1, At1, W
    A1 = a1_polys(pr, J + 1, ext)
    runs = {}
    for BB, labs in ((B, (("main", 2), ("k1", 1))), (Bref, (("ref", 2),))):
        ops = Ops(pr, Rq, L + 3, BB)
        frc = ops.q2(A1)
        for lab, k in labs:
            At, info = solve(ops, frc, k, L, lab=lab)
            P1 = lgm(At["U"][0] + At["V"][0]) - lgm(At["U"][1] + At["V"][1])
            runs[lab] = (At, {**info, "P_m1_rel": P1, "bits": BB})
        del ops, frc
    a1.build_mats(pr, Rq, B)
    C = a1.center(pr, tJ, p, B, cancel=True, wstar=True)
    oms = a1.OmMats(pr)
    d = a1.round_cd(pr, C, B, oms)
    print(f"center at t_J, {B} bits: radius 2^{C.rad:.0f} (bar 2^{a1.RAD_BAR}); input cancellation A_0 "
          f"{C.cancel['A_0']['max']:.1f}, Q {C.cancel['Q']['max']:.1f}", flush=True)
    for k in (1, 2):
        h, hm = binom_hump(k * N, tJ)
        print(f"binomial hump of (1 - t)^({k}N) at t_J: max_m C({k}N, m) t_J^m = 1e{h:.1f} at m = {hm}", flush=True)
    res = {}
    A2 = {}
    for lab in ("main", "k1", "ref"):
        A2[lab], last, hump = a2_at(pr, runs[lab][0], tJ, B)
        runs[lab][1]["last_term_rel"] = last
        runs[lab][1]["hump"] = hump
    ctx.prec = B
    dA = max(lgm(A2["main"][f][m] - A2["ref"][f][m]) - lgm(A2["ref"][f][m]) for f in FIELDS for m in range(12))
    # truncation: E (A_2 at L - LT) against E (A_2 at L), per Taylor order, against |Y_m| (Y = A_0 + E W*)
    A2t, _, _ = a2_at(pr, runs["ref"][0], tJ, B, Lt=L - LT)
    ctx.prec = B
    M = pr.M
    Wd = {f: np.array(C.WT[f], dtype=object) for f in FIELDS}
    trunc = []
    for m in range(11):
        y = max(lgm(np.array(C.A0[f][m], dtype=object) + sconv(C.E, Wd[f], m, M)) for f in FIELDS)
        dt = max(lgm(sconv(C.E, A2["ref"][f] - A2t[f], m, M)) for f in FIELDS)
        trunc.append(dt - y)
    tr = max(trunc)
    print(f"truncation of A_2 at t_J (ref): max_m |E (A_2,L - A_2,L-{LT})|_m / |Y_m| 1e{tr:.1f} (orders 0..10; "
          f"bar 1e{TRUNC_BAR:.0f}): {'OK' if tr <= TRUNC_BAR else 'NOT CONVERGED'}", flush=True)
    for lab, a2 in (("main", A2["main"]), ("no2", None), ("k1", A2["k1"]), ("ref", A2["ref"])):
        t0 = time.time()
        r = e1_join(pr, C, d, a2)
        r["pass"] = r["Y"] <= Y_BAR and C.rad <= a1.RAD_BAR
        r["sec"] = time.time() - t0
        if lab in runs:
            r["solve"] = runs[lab][1]
        res[lab] = r
        print(f"E1 at t_J, {lab}: W-scale worst " + ", ".join(f"{e} 1e{r['W_worst'][e]:.1f}" for e in EQS)
              + "; Y-scale worst " + ", ".join(f"{e} 1e{r['Y_worst'][e]:.1f}" for e in EQS)
              + f"; |EW|/|Y| 1e{r['EW_over_Y'][0]:.1f} (order 0) to 1e{r['EW_over_Y'][-1]:.1f} (order 10): Y "
              f"1e{r['Y']:.1f} against 1e{Y_BAR:.0f}: {'PASS' if r['pass'] else 'FAIL'}", flush=True)
        print(f"  {lab} Y-scale per order: " + " ".join(f"{m}:{max(r['Y_per_order'][e][m] for e in EQS):.1f}"
                                                       for m in range(11)), flush=True)
    for lab in ("main", "k1", "ref"):
        h, hm = runs[lab][1]["hump"]
        print(f"{lab}: Ã's last term at t_J against its sum 1e{runs[lab][1]['last_term_rel']:.1f}; largest term at "
              f"t_J 1e{h:.1f} (order {hm}); P_(-1)/P_0 1e{runs[lab][1]['P_m1_rel']:.1f}", flush=True)
    print(f"A_2 at t_J, {B} bits against {Bref} bits (orders 0..11, relative to A_2): 1e{dA:.1f}", flush=True)
    out.update({"join": res, "A2_B_vs_ref": dA, "center_rad_log2": C.rad, "cancel": C.cancel, "L": L, "p": p,
                "B": B, "bref": Bref, "trunc": trunc, "trunc_ltail": LT})
    conv = tr <= TRUNC_BAR
    ok = res["main"]["pass"] and not res["no2"]["pass"] and not res["k1"]["pass"] and conv
    verdict = ("PASS" if res["main"]["pass"] else "FAIL") if conv else "INCONCLUSIVE (A_2 not converged)"
    print(f"join: {verdict}; controls no2 "
          f"{'fired' if not res['no2']['pass'] else 'DID NOT FIRE'}, k1 "
          f"{'fired' if not res['k1']['pass'] else 'DID NOT FIRE'}", flush=True)
    return 0 if ok else (2 if not conv else 1)


def main():
    mode, path, statep = sys.argv[1], sys.argv[2], sys.argv[3]
    T0 = time.time()
    print(f"band2 {mode} start {utc()}; {' '.join(sys.argv[4:])}", flush=True)
    pr = a1.load(path, statep, opt("mob", a1.MOBDEF))
    Rq = a1.residuals(pr)
    out = {"mode": mode, "src": path, "D": pr.D, "N": pr.N, "M": pr.M, "a": pr.a, "J": pr.J, "dps": pr.dps,
           "delta_match": pr.delta_match, "eq_check_low": pr.low, "argv": sys.argv[1:]}
    rc = {"v1": mode_v1, "v2": mode_v2, "join": mode_join}[mode](pr, Rq, out)
    out["rc"], out["sec"] = rc, time.time() - T0
    if opt("json"):
        json.dump(out, open(opt("json"), "w"), indent=1, default=str)
    print(f"band2 {mode}: rc {rc}; {time.time() - T0:.0f} s; end {utc()}", flush=True)
    return rc


if __name__ == "__main__":
    sys.exit(main())
