"""#1129, the Taylor-step route: the planted stepper for band 1 (raw README, "Taylor-step route: the planted stepper",
written 2026-12-01 03:06 UTC, before any stepper run).
The split Y = A_0 + E W (A_0 = Y's orders < N, E = ((1 + a) t/(1 - t))^N, W = A_1) turns the five cleared equations
EQ_e(Y) = 0 into dEQ_e(W) + F_e = 0, F_e = EQ_e(A_0)/E = (1 + a)^-N (1 - t)^N t^-1 sum_(j >= 0) R_e[N - 1 + j] t^j,
R_e the exact residual coefficients of A_0 (fmpz_poly per node, omega D at the series' binary values). This script steps
W = (u, v, cw, x, g) by Taylor steps of order p from t_0 = 0.05 t_J to t_J and compares with the exact split
W* = sum_j b_j t^j (band1_family.split).
Usage:
  a1_step.py run AMPL.npz STATE.npz [--json=OUT] [--kappa=4] [--p=56] [--steps_in=50] [--cprec=1024] [--mob=DIR]
  a1_step.py e1 AMPL.npz STATE.npz [--mutate=eq] [--json=OUT]
run: E1 at t_0, the grid point nearest 0.5 t_J and t_J; then three outward variants in lockstep (P_s 212, P_s 160,
P_s 212 with every F_e times 1 + 1e-20) and the inward control (212 bits, from W*(t_J) back over the last steps_in
steps). Exit 0 iff E1, E2 (valid and <= 32), E3 and E4 pass; 1 if one fails; 2 if the center data's radius check stops
the run. e1: E1 only; with --mutate=eq (l = (N + 1)/(t(1 - t)) in D) exit 0 iff E1 FAILED at every center.
--lin=1: band 1's linear equation L_E[W] + F = 0 (README, amendment of 2026-12-01 on E1 at D 1e3): every product takes
A_0's fields in place of the full fields U0 + E u (and so on). W*'s orders below N solve it exactly.
--b0=1 (run only): t5's b_0 test (README, "b_0 at the join"). Four more 212-bit variants in the same lockstep: the start
W*(t_0) + (k - 1) b_0 for k = 0, 2 and 1 + 10^b0c (--b0c, default 20), and h, which solves the homogeneous linear
equation (F = 0) from h(t_0) = b_0. --mutate=seed drops (k - 1) b_0 from the k variants' starts (h kept): B2 must fail.
--e1gate=0: run on after an E1 failure; the numbers are then reported, not judged, and the exit code stays 1.
b_0's carry (run only; README, "b_0's carry to the join", 2026-12-01 08:04 UTC):
--hk0=K0.npz: the kappa = 0 hooked series. Adds g and g160, the homogeneous solution from g(t_0) = W*(t_0) - W*_k0(t_0)
= b_0 H(t_0) at 212 and 160 bits, and the plants p<e>, the full equation from W*(t_0) + 10^-e g(t_0) (--plants, default
10,20,30; control C1). K3 (series' b_0 H(t_J) from the two splits) runs when the hooked split reaches the same J.
--dstart=A.npz,B.npz: homogeneous variants d<prec> from W*_P(t_0) - W*(t_0) of each P-bit series, with A_0,P(t_J) -
A_0(t_J) beside them (J_dec). --save=OUT.npz: the join values (A_0, W*, every variant) as decimal strings.
--m0=X: the series' m_0 for K3 (h_join).
--gprof=1 (with --hk0): at each report point, g against the series' b_0 H(t) = W*(t) - W*_k0(t), each split at its
own J, with the hooked split's last term there (where the gap between g and b_0 H opens).
H3 (README, "H3: the hooked series has a defect", 2026-12-01 10:30 UTC): the hooked series' residual D_kappa in the
cleared equations (k = N-1..N+6, exact) forces H = W* - W*_kappa: L_E[H] + F_D = 0, F_D formed from D_kappa as F is
from A_0's residual.
  a1_step.py h3 AMPL.npz STATE.npz --hk=K0.npz,KC.npz --kap=0,1000000000000000000000000000001 [--json=OUT]
T0 (the defect: (a) zero to 1e-300 at k = N+4..N+6, (b) D(kc) = (1 - kc) D(0) to 1e-300; controls: kc (1 + 1e-20)
for (b), order N+5 times 1 + 2^-300 for (a)) and T1 (E1's check on H with F_D at t_0 and mid for both kappa, bar
1e-40; t_J reported; controls at t_0: F = 0 and F_D (1 + 1e-10) must fail the bar). Exit 0 iff all pass and fire.
--fd=1 (run, with --hk0): T2, two more variants from g's start, gD forced by F_D of the kappa = 0 series and gDm by
F_D (1 + 1e-10). Pass: |gD(t_J)| within 0.5 of the series' |H(t_J)| and |gD - H|/|H| <= 1e-20; control: gDm - gD
within 0.5 of |gD - g| - 10, and gDm fails 1e-20; --gref=X: g must give X within 0.1. In such a run K3 is reported
only, and T2 takes its place in the exit code."""
import sys
import json
import math
import time
from fractions import Fraction

import numpy as np
import mpmath as mp
from flint import arb, arb_mat, fmpz_poly, fmpq, ctx

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from band1_family import FIELDS, OUTF, opt, lg_int, fix_all, pfix_for, split, coeffs  # noqa: E402

EQS = ("X", "G", "C", "A", "AB")
SPATH = "/Users/nathan/Source/choptuik-large-d/solver/factored_s"
MOBDEF = ("/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/"
          "scratchpad/mob1129")
MUT = opt("mutate", "")
assert MUT in ("", "eq", "seed"), MUT
LIN = opt("lin", "0") == "1"
B0 = opt("b0", "0") == "1"
HK0 = opt("hk0", "")
GPROF = opt("gprof", "0") == "1" and bool(HK0)
FD = opt("fd", "0") == "1" and bool(HK0)
DEXTRA = 7
DST = [x for x in opt("dstart", "").split(",") if x]
PLANTS = [int(e) for e in opt("plants", "10,20,30").split(",")] if HK0 else []
L10_2 = math.log10(2)
E1_BAR, RAD_BAR, E2_BAR = -40.0, -280, 32.0


def utc():
    return time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime())


def dyadic(x):
    s, m, e, _ = x._mpf_ if x != 0 else (0, 0, 0, 0)
    return (-m if s else m), e


def lg(x):
    """log10 |midpoint of x|, -inf for 0"""
    m, e = x.mid().man_exp()
    m = int(m)
    return -math.inf if m == 0 else lg_int(m) + int(e) * L10_2


def lgmax(v):
    return max(lg(x) for x in v)


def zeros(shape):
    z = np.empty(shape, dtype=object)
    z[...] = arb(0)
    return z


def mids(v):
    return np.array([x.mid() for x in v], dtype=object)


def cv(A, B, m, lo=0, hi=None):
    """sum_(lo <= i <= hi) A[i] B[m - i], per node"""
    hi = m if hi is None else hi
    if hi < lo:
        return zeros(B.shape[1])
    i = np.arange(lo, hi + 1)
    return (A[i] * B[m - i]).sum(axis=0)


def cs(c, B, m):
    """sum_i c[i] B[m - i] for a scalar series c (per center)"""
    i = np.arange(0, min(m, len(c) - 1) + 1)
    return (c[i][:, None] * B[m - i]).sum(axis=0)


def matvec(A, v):
    w = A * arb_mat(len(v), 1, list(v))
    return np.array(w.entries(), dtype=object)


def smul(c, d):
    """product of two short scalar series (lists)"""
    out = [arb(0)] * (len(c) + len(d) - 1)
    for i, x in enumerate(c):
        for j, y in enumerate(d):
            out[i + j] = out[i + j] + x * y
    return out


class Prob:
    pass


def load(path, statep, mobdir):
    t0 = time.time()
    r = np.load(path)
    pr = Prob()
    pr.path = path
    a = float(r["a"])
    assert a == int(a), a
    pr.a = a = int(a)
    D = float(r["D"])
    n = D - 2
    N = int(round(n / 2))
    assert 2 * N == n, D
    pr.D, pr.N, pr.n1 = D, N, int(n) - 1
    K = min(int(r["K"]), r["U"].shape[0] - 1)
    pr.J = J = K - N
    pr.dps, pr.prec, pr.M = int(r["dps"]), int(r["prec"]), r["U"].shape[1]
    M = pr.M
    Y = {f: r[f] for f in FIELDS}
    mp.mp.dps = pr.dps
    assert mp.mp.prec == pr.prec, (mp.mp.prec, pr.prec)
    sys.path.insert(0, SPATH)
    sys.path.insert(0, mobdir)
    from profile_s import load_state, two_pi_of
    import mobius_mp
    _, _, Dl = load_state(statep)
    Dl = mp.mpf(Dl) + mp.mpf("0")
    dnpz = mp.mpf(str(r["Delta"]))  # ampl.py saved str(Delta), a 17-digit print
    pr.delta_rel = float(abs(Dl - dnpz) / dnpz)
    pr.delta_match = pr.delta_rel <= 1e-15
    om = two_pi_of("exact") / Dl
    Do, De = mobius_mp.dmat_odd_mp(M), mobius_mp.dmat_even_mp(M)

    def odmat(Dm):
        ent = [[dyadic(om * Dm[i, j]) for j in range(M)] for i in range(M)]
        E = min(e for row in ent for m, e in row if m)
        return [[m << (e - E) if m else 0 for m, e in row] for row in ent], E

    pr.ODo, pr.Eo = odmat(Do)
    pr.ODe, pr.Ee = odmat(De)
    pr.Pa = pfix_for(Y, range(N), pr.dps)
    pr.A0 = fix_all(Y, range(N), pr.Pa)
    pr.sc = [math.log10(k + 2) + max(lg_int(pr.A0[f][k + 1][i]) for f in FIELDS for i in range(M)) - pr.Pa * L10_2
             for k in range(N - 1)]
    rows = list(range(N, N + J + 1))
    pr.Pfix = pfix_for(Y, rows, pr.dps)
    Yi_rows = fix_all(Y, rows, pr.Pfix)
    Yi = {f: {N + i: Yi_rows[f][i] for i in range(J + 1)} for f in OUTF}
    pr.B, _ = split(Yi, N, J)
    pr.Bp = {f: [fmpz_poly(pr.B[f][i][: J + 1]) for i in range(M)] for f in OUTF}
    pr.den = fmpq((1 << pr.Pfix) * (1 + a) ** N)
    print(f"{path}: D {D:g}, N {N}, M {M}, a {a}, {pr.prec} bits, J {J}, Pa {pr.Pa}, Pfix {pr.Pfix}, Delta from the "
          f"state {'agrees with' if pr.delta_match else 'DIFFERS FROM'} the npz's 17-digit print (rel "
          f"{pr.delta_rel:.1e}); read in {time.time() - t0:.0f} s",
          flush=True)
    return pr


def split_at(path, pr, tq, cprec):
    """W*(tq) of another series of the same D, a and M (its own J), and its last term at tq over the value"""
    r = np.load(path)
    assert float(r["D"]) == pr.D and int(float(r["a"])) == pr.a and r["U"].shape[1] == pr.M, path
    N, M = pr.N, pr.M
    J = min(int(r["K"]), r["U"].shape[0] - 1) - N
    Y = {f: r[f] for f in FIELDS}
    rows = list(range(N, N + J + 1))
    Pf = pfix_for(Y, rows, int(r["dps"]))
    Yr = fix_all(Y, rows, Pf)
    B, _ = split({f: {N + i: Yr[f][i] for i in range(J + 1)} for f in OUTF}, N, J)
    ctx.prec = cprec
    den = fmpq((1 << Pf) * (1 + pr.a) ** N)
    w = {f: np.array([arb(fmpz_poly(B[f][i][: J + 1])(tq) / den) for i in range(M)], dtype=object) for f in OUTF}
    last = max(lgmax([arb(fmpq(B[f][i][J]) * tq ** J / den) for i in range(M)]) - lgmax(w[f]) for f in OUTF)
    return w, J, last, int(r["prec"])


def a0_at(path, pr, tq, cprec):
    """A_0(tq) = sum over k < N of y_k tq^k, exactly from the series' decimal strings, at cprec bits"""
    r = np.load(path)
    Y = {f: r[f] for f in FIELDS}
    Pa = pfix_for(Y, range(pr.N), int(r["dps"]))
    Yr = fix_all(Y, range(pr.N), Pa)
    ctx.prec = cprec
    return {f: np.array([arb(fmpz_poly([Yr[f][k][i] for k in range(pr.N)])(tq) / fmpq(1 << Pa)) for i in range(pr.M)],
                        dtype=object) for f in OUTF}


def strs(v):
    return np.array([x.mid().str(130, radius=False) for x in v])


def cleared(pr, Pl, Pa, L):
    """coefficients 0..L-1 of the five cleared equations at the fields Pl (fmpz_poly per node, values y 2^Pa), per
    equation and node, and the scale T_e (coefficient = residual 2^T_e)"""
    M, a, n1, Ee, Eo = pr.M, pr.a, pr.n1, pr.Ee, pr.Eo
    assert Ee <= 0 and Eo <= 0, (Ee, Eo)
    one = 1 << Pa
    xi, hh, o1, o2 = fmpz_poly([1, a]), fmpz_poly([1, a - 1, -a]), fmpz_poly([1, -1]), fmpz_poly([1, -2, 1])
    TX, TA = max(4 * Pa + 1, Pa - Ee), max(2 * Pa, Pa - Eo)
    T = {"X": TX, "G": 2 * Pa, "C": Pa + 1, "A": TA, "AB": TA}
    Wp = [xi * Pl["U"][j] + o1 * Pl["V"][j] for j in range(M)]
    cfs = {e: [] for e in EQS}
    zero = fmpz_poly([])
    for i in range(M):
        U, V, X, c, G = (Pl[f][i] for f in FIELDS)
        dU, dV, dc = U.derivative(), V.derivative(), c.derivative()
        S2 = (xi * U * U + o1 * V * V) * one - 2 * xi * c * U * V  # S 2^(3 Pa + 1)
        LX = sum((Pl["X"][j] * pr.ODe[i][j] for j in range(M) if pr.ODe[i][j]), zero) - X * (n1 << -Ee)
        eX = xi * LX * (1 << (TX - (Pa - Ee))) - (X + one) * S2 * (1 << (TX - 4 * Pa - 1))
        eG = G * one + G * X + n1 * c * X
        eC = 2 * hh * dc + (1 + a) * G
        LA = sum((Pl["U"][j] * pr.ODo[i][j] for j in range(M) if pr.ODo[i][j]), zero)
        eA = ((-2 * hh * (dU * one - c * dV) - (1 + a) * G * V) * (1 << (TA - 2 * Pa))
              + (1 + a) * LA * (1 << (TA - (Pa - Eo))))
        LW = sum((Wp[j] * pr.ODo[i][j] for j in range(M) if pr.ODo[i][j]), zero)
        eAB = ((xi * (2 * hh * (c - one) * dU + 2 * (hh * c - o2 * one) * dV)
                + (1 + a) * (-xi * G * (U + V) + o1 * V * one - n1 * xi * c * U)) * (1 << (TA - 2 * Pa))
               + (1 + a) * LW * (1 << (TA - (Pa - Eo))))
        for e, p in zip(EQS, (eX, eG, eC, eA, eAB)):
            cfs[e].append(coeffs(p, L))
    return cfs, T


def residuals(pr):
    """R_e[k] of the cleared equations at A_0, per node, exactly; keeps k >= N - 1 and checks k in [1, N - 2]"""
    t0 = time.time()
    N, M = pr.N, pr.M
    Pl = {f: [fmpz_poly([pr.A0[f][k][i] for k in range(N)]) for i in range(M)] for f in FIELDS}
    pr.W = W = 3 * N - 1
    cfs, pr.T = cleared(pr, Pl, pr.Pa, N - 1 + W)
    T = pr.T
    Rq = {e: [] for e in EQS}
    low = {e: -math.inf for e in EQS}
    for e in EQS:
        for cf in cfs[e]:
            for k in range(1, N - 1):
                if cf[k]:
                    low[e] = max(low[e], lg_int(cf[k]) - T[e] * L10_2 - pr.sc[k])
            Rq[e].append(cf[N - 1:])
    pr.low = low
    print(f"residuals formed in {time.time() - t0:.0f} s; equation check (reported): max over k in [1, N-2] of "
          "|R_e[k]|/((k+2) max|y_(k+1)|): " + ", ".join(f"{e} 1e{low[e]:.1f}" for e in EQS), flush=True)
    return Rq


def amat(rows):
    """arb_mat whose row r is vals_r 2^-sh_r, for rows [(vals, sh)]"""
    ent = []
    for vals, sh in rows:
        ent.extend(+arb((v, -sh)) for v in vals)
    return arb_mat(len(rows), len(rows[0][0]), ent)


def hooked(path, pr):
    r = np.load(path)
    assert float(r["D"]) == pr.D and int(float(r["a"])) == pr.a and r["U"].shape[1] == pr.M, path
    return r, min(int(r["K"]), r["U"].shape[0] - 1) - pr.N


def defect(pr, path, bump=None):
    """the cleared equations' coefficients k = N-1 .. N+DEXTRA-1 at a series' orders 0..N+DEXTRA (exact for those k),
    per equation and node, with their scale T_e: a hooked series' defect D_kappa (H3). bump = (k, s): order k of every
    field times 1 + 2^-s (T0's control)"""
    r, _ = hooked(path, pr)
    N, M = pr.N, pr.M
    Y = {f: r[f] for f in FIELDS}
    rows = range(N + DEXTRA + 1)
    Ph = pfix_for(Y, rows, int(r["dps"]))
    Yh = fix_all(Y, rows, Ph)
    if bump:
        kb, sb = bump
        for f in FIELDS:
            Yh[f][kb] = [v + (v >> sb) for v in Yh[f][kb]]
    Pl = {f: [fmpz_poly([Yh[f][k][i] for k in rows]) for i in range(M)] for f in FIELDS}
    cfs, T = cleared(pr, Pl, Ph, N + DEXTRA)
    return {e: [cf[N - 1:] for cf in cfs[e]] for e in EQS}, T


def dsize(pr, Rq, d, T):
    """per equation and k = N-1+j: log10 max over nodes |D_e[k]|, relative to max over the same k range and nodes of
    A_0's |R_e[k]|"""
    out = {}
    nk = len(d[EQS[0]][0])
    for e in EQS:
        sc = max(lg_int(Rq[e][i][j]) for i in range(pr.M) for j in range(nk)) - pr.T[e] * L10_2
        out[e] = [max(lg_int(d[e][i][j]) for i in range(pr.M)) - T[e] * L10_2 - sc for j in range(nk)]
    return out


def dmat(d, T):
    return amat([(d[e][i], T[e]) for e in EQS for i in range(len(d[e]))])


def hooked_cb(pr, path):
    """the hooked series' split b_j as a matrix (rows FIELDS x nodes, entries b 2^-Pf), and its J"""
    r, Jk = hooked(path, pr)
    N, M = pr.N, pr.M
    Y = {f: r[f] for f in FIELDS}
    rows = list(range(N, N + Jk + 1))
    Pf = pfix_for(Y, rows, int(r["dps"]))
    Yr = fix_all(Y, rows, Pf)
    B, _ = split({f: {N + i: Yr[f][i] for i in range(Jk + 1)} for f in OUTF}, N, Jk)
    return amat([(B[f][i][: Jk + 1], Pf) for f in FIELDS for i in range(M)]), Jk


def build_mats(pr, Rq, cprec):
    ctx.prec = cprec
    t0 = time.time()
    M, N, J = pr.M, pr.N, pr.J

    def mk(rows, absval):
        ent = []
        for vals, sh in rows:
            ent.extend(+arb((abs(v) if absval else v, -sh)) for v in vals)
        return arb_mat(len(rows), len(rows[0][0]), ent)

    rA = [([pr.A0[f][k][i] for k in range(N)], pr.Pa) for f in FIELDS for i in range(M)]
    rQ = [(Rq[e][i], pr.T[e]) for e in EQS for i in range(M)]
    rB = [(pr.B[f][i][: J + 1], pr.Pfix) for f in FIELDS for i in range(M)]
    pr.CA, pr.CAa = mk(rA, False), mk(rA, True)
    pr.CQ, pr.CQa = mk(rQ, False), mk(rQ, True)
    pr.CB = mk(rB, False)
    pr.ap1N = arb(1 + pr.a) ** (-pr.N)
    print(f"matrices at {cprec} bits in {time.time() - t0:.0f} s: A_0 {pr.CA.nrows()}x{pr.CA.ncols()}, "
          f"R {pr.CQ.nrows()}x{pr.CQ.ncols()}, b {pr.CB.nrows()}x{pr.CB.ncols()}", flush=True)


def Smat(tc, rows, cols):
    """S[k, m] = C(k, m) tc^(k - m) by S[k, m] = S[k-1, m-1] + tc S[k-1, m]"""
    prev = zeros(cols)
    prev[0] = arb(1)
    out = [prev]
    for _ in range(1, rows):
        cur = prev * tc
        cur[1:] = cur[1:] + prev[:-1]
        out.append(cur)
        prev = cur
    return arb_mat(rows, cols, [x for r in out for x in r])


def blocks(Mx, groups, M, cols):
    ent = Mx.entries()
    return {g: [[ent[(gi * M + i) * cols + m] for i in range(M)] for m in range(cols)] for gi, g in enumerate(groups)}


def center(pr, tq, p, cprec, cancel=False, wstar=False):
    """Taylor data at t_c = tq (exact dyadic fmpq) at cprec bits"""
    ctx.prec = cprec
    N, M, a = pr.N, pr.M, pr.a
    tc = arb(tq)
    C = Prob()
    C.tq = tq
    SA = Smat(tc, N, p + 2)
    A0T = pr.CA * SA
    SQ = Smat(tc, pr.W, p + 1)
    QT = pr.CQ * SQ
    # g(s) = (1 - t)^N / t at t = tc + s
    om_ = 1 - tc
    ga = [arb(math.comb(N, j)) * om_ ** (N - j) * (-1) ** j if j <= N else arb(0) for j in range(p + 1)]
    gb = [(-1) ** k / tc ** (k + 1) for k in range(p + 1)]
    gs = [sum((ga[j] * gb[m - j] for j in range(m + 1)), arb(0)) for m in range(p + 1)]
    Gt = arb_mat(p + 1, p + 1, [gs[m - i] if m >= i else arb(0) for i in range(p + 1) for m in range(p + 1)])
    F = (QT * Gt) * pr.ap1N
    C.A0 = blocks(A0T, FIELDS, M, p + 2)
    C.F = blocks(F, EQS, M, p + 1)
    C.FD = {}
    for lab, CQd in getattr(pr, "CQD", {}).items():  # H3: F_D from a hooked series' defect, as F from A_0's residual
        C.FD[lab] = blocks(((CQd * Smat(tc, CQd.ncols(), p + 1)) * Gt) * pr.ap1N, EQS, M, p + 1)
    # radius check: each (field or equation, order) block, rad <= 2^-280 max |mid|
    worst = -math.inf
    for dct in (C.A0, C.F, *C.FD.values()):
        for g, cols in dct.items():
            for col in cols:
                mx = lgmax(col)
                if mx == -math.inf:
                    continue
                worst = max(worst, (max(lg(x.rad()) for x in col) - mx) / L10_2)
    C.rad = worst
    # E and l: (m + 1) E[m + 1] = sum_i l[i] E[m - i]
    lser = [N * ((-1) ** i / tc ** (i + 1) + 1 / om_ ** (i + 1)) for i in range(p + 1)]
    E = [((1 + a) * tc / om_) ** N]
    for m in range(p):
        E.append(sum((lser[i] * E[m - i] for i in range(m + 1)), arb(0)) / (m + 1))
    C.E, C.l = E, lser
    C.lD = [x * (N + 1) / N for x in lser] if MUT == "eq" else lser
    xi = [1 + a * tc, arb(a)]
    hh = [(1 - tc) * (1 + a * tc), arb(a - 1) - 2 * a * tc, arb(-a)]
    o1 = [om_, arb(-1)]
    o2 = [om_ * om_, -2 * om_, arb(1)]
    C.xi, C.hh, C.o1 = xi, hh, o1
    C.xihh, C.xio2 = smul(xi, hh), smul(xi, o2)
    if cancel:
        AT = pr.CAa * SA
        QTa = pr.CQa * SQ
        C.cancel = {}
        for lab, val, ab, groups, cols in (("A_0", A0T, AT, FIELDS, p + 2), ("Q", QT, QTa, EQS, p + 1)):
            bv, ba = blocks(val, groups, M, cols), blocks(ab, groups, M, cols)
            per = {g: [lgmax(ba[g][m]) - lgmax(bv[g][m]) for m in range(cols)] for g in groups}
            C.cancel[lab] = {"order0": max(per[g][0] for g in groups), "max": max(max(per[g]) for g in groups)}
    if wstar:
        SB = Smat(tc, pr.J + 1, 12)
        WT = (pr.CB * SB) * pr.ap1N
        C.WT = {f: np.array(c, dtype=object) for f, c in blocks(WT, FIELDS, M, 12).items()}
    return C


class OmMats:
    def __init__(self, pr):
        self.pr, self.cache = pr, {}

    def get(self, P):
        if P not in self.cache:
            ctx.prec = P
            M = self.pr.M
            self.cache[P] = tuple(arb_mat(M, M, [(+arb((I[i][j], E))).mid() for i in range(M) for j in range(M)])
                                  for I, E in ((self.pr.ODe, self.pr.Ee), (self.pr.ODo, self.pr.Eo)))
        return self.cache[P]


def round_cd(pr, C, P, oms, fmul=None, fzero=False, fsrc=None):
    """the center data rounded to P bits, as midpoints; fzero: F = 0 (the homogeneous equation); fsrc: F_D of that
    hooked series in place of F (H3)"""
    ctx.prec = P
    d = Prob()
    rd = lambda x: (+x).mid()  # noqa: E731
    for f in FIELDS:
        setattr(d, f + "0", np.array([[rd(x) for x in col] for col in C.A0[f]], dtype=object))
    src = C.FD[fsrc] if fsrc else C.F
    d.F = {e: np.array([[rd(x) for x in col] for col in src[e]], dtype=object) for e in EQS}
    if fmul is not None:
        fm = arb(1) + arb(fmul)
        d.F = {e: np.vectorize(lambda x: (x * fm).mid(), otypes=[object])(d.F[e]) for e in EQS}
    if fzero:
        d.F = {e: zeros(d.F[e].shape) for e in EQS}
    L = d.U0.shape[0]
    d.dU0 = np.array([d.U0[m + 1] * (m + 1) for m in range(L - 1)], dtype=object)
    d.dV0 = np.array([d.V0[m + 1] * (m + 1) for m in range(L - 1)], dtype=object)
    d.X0p1 = d.X0.copy()
    d.X0p1[0] = d.X0p1[0] + 1
    for nm in ("E", "lD", "xi", "hh", "o1", "xihh", "xio2"):
        setattr(d, nm, np.array([rd(x) for x in getattr(C, nm)], dtype=object))
    d.omDe, d.omDo = oms.get(P)
    d.M = pr.M
    return d


def orders(pr, d, w0, nord, check=None, lin=False):
    """order-by-order solve at one center, m = 0..nord-1: x[m], g[m], cw[m+1], u[m+1], v[m+1] (README order).
    check: W*'s Taylor coefficients {U, V, X, c, G}; the unknowns are then set from it and the residuals returned.
    lin: L_E, the linearization at A_0 (the full fields U_f, V_f, c_f, X_f are A_0's)."""
    M, a, n1 = pr.M, pr.a, pr.n1
    L = nord + 2
    names = ("u", "v", "cw", "x", "g", "Uf", "Vf", "cf", "cfm1", "Xf", "Xf1", "UU0f", "VV0f", "upv", "UVf", "UfUf",
             "VfVf", "UfVf", "cfUV", "Sf", "P1", "P2", "Q3", "P34", "dS", "DeX", "Dcw", "Du", "Dv", "inA", "T1", "GUV",
             "CU")
    s = {k: zeros((L, M)) for k in names}
    u, v, cw, x, g = (s[k] for k in ("u", "v", "cw", "x", "g"))
    u[0], v[0], cw[0] = w0
    E, lD, xi, hh, o1, xihh, xio2 = d.E, d.lD, d.xi, d.hh, d.o1, d.xihh, d.xio2
    F = d.F
    ap1 = arb(1 + a)
    half_ap1 = ap1 / 2
    res = {e: [] for e in EQS}
    solve = check is None
    JXinv = JX = None

    def rec(e, r, jw):
        res[e].append(lgmax(r + jw) - max(lgmax(r), lgmax(jw)))

    for m in range(nord):
        s["Uf"][m] = d.U0[m] if lin else d.U0[m] + cs(E, u, m)
        s["Vf"][m] = d.V0[m] if lin else d.V0[m] + cs(E, v, m)
        s["cf"][m] = d.c0[m] if lin else d.c0[m] + cs(E, cw, m)
        s["cfm1"][m] = s["cf"][m] - (1 if m == 0 else 0)
        s["UU0f"][m] = d.U0[m] + s["Uf"][m]
        s["VV0f"][m] = d.V0[m] + s["Vf"][m]
        s["upv"][m] = u[m] + v[m]
        s["UVf"][m] = s["Uf"][m] + s["Vf"][m]
        Uf, Vf, cf = s["Uf"], s["Vf"], s["cf"]
        s["UfUf"][m] = cv(Uf, Uf, m)
        s["VfVf"][m] = cv(Vf, Vf, m)
        s["UfVf"][m] = cv(Uf, Vf, m)
        s["cfUV"][m] = cv(cf, s["UfVf"], m)
        s["Sf"][m] = (cs(xi, s["UfUf"], m) + cs(o1, s["VfVf"], m)) / 2 - cs(xi, s["cfUV"], m)
        s["P1"][m] = cv(u, s["UU0f"], m)
        s["P2"][m] = cv(v, s["VV0f"], m)
        s["Q3"][m] = cv(d.U0, v, m) + cv(u, Vf, m)
        s["P34"][m] = cv(d.c0, s["Q3"], m) + cv(cw, s["UfVf"], m)
        s["dS"][m] = (cs(xi, s["P1"], m) + cs(o1, s["P2"], m)) / 2 - cs(xi, s["P34"], m)
        # X: xi (om De x - (n-1) x) - (X0 + 1) dS - x S_f + F_X = 0
        r = -cv(d.X0p1, s["dS"], m) - cv(x, s["Sf"], m, 0, m - 1) + F["X"][m]
        if m:
            r = r + a * (s["DeX"][m - 1] - n1 * x[m - 1])
        if m == 0:
            Sf0 = s["Sf"][0]
            dent = d.omDe.entries()
            JX = arb_mat(M, M, [xi[0] * dent[i * M + j] - ((xi[0] * n1 + Sf0[i]) if i == j else 0)
                                for i in range(M) for j in range(M)])
            if solve:
                JXinv = JX.solve(arb_mat(M, M, [1 if i == j else 0 for i in range(M) for j in range(M)]),
                                 algorithm="approx")
        if solve:
            x[m] = mids(-matvec(JXinv, r))
        else:
            x[m] = check["X"][m]
            rec("X", r, matvec(JX, x[m]))
        s["DeX"][m] = matvec(d.omDe, x[m])
        s["Xf"][m] = d.X0[m] if lin else d.X0[m] + cs(E, x, m)
        s["Xf1"][m] = s["Xf"][m] + (1 if m == 0 else 0)
        # G: g (1 + X_f) + G0 x + (n-1)(c0 x + cw X_f) + F_G = 0
        r = (cv(g, s["Xf1"], m, 0, m - 1) + cv(d.G0, x, m) + n1 * (cv(d.c0, x, m) + cv(cw, s["Xf"], m))
             + F["G"][m])
        JG = s["Xf1"][0]
        if solve:
            g[m] = mids(-r / JG)
        else:
            g[m] = check["G"][m]
            rec("G", r, JG * g[m])
        # C: hh D(cw) + (1 + a) g/2 + F_C = 0
        s["Dcw"][m] = cs(lD, cw, m)
        r = cs(hh, s["Dcw"], m) + half_ap1 * g[m] + F["C"][m]
        JC = hh[0] * (m + 1)
        if solve:
            cw[m + 1] = mids(-r / JC)
        else:
            cw[m + 1] = check["c"][m + 1]
            rec("C", r, JC * cw[m + 1])
        s["Dcw"][m] = s["Dcw"][m] + (m + 1) * cw[m + 1]
        # A and A+B, unknowns pu = (m+1) u[m+1], pv = (m+1) v[m+1]
        Du, Dv = s["Du"], s["Dv"]
        Du[m] = cs(lD, u, m)
        Dv[m] = cs(lD, v, m)
        cfDv = cv(cf, Dv, m)
        cwV0p = cv(cw, d.dV0, m)
        cwU0p = cv(cw, d.dU0, m)
        s["inA"][m] = Du[m] - cfDv - cwV0p
        rA = (-2 * cs(hh, s["inA"], m) + ap1 * (matvec(d.omDo, u[m]) - cv(d.G0, v, m) - cv(g, Vf, m))
              + F["A"][m])
        s["T1"][m] = cv(s["cfm1"], Du, m) + cwU0p + cfDv + cwV0p
        s["GUV"][m] = cv(d.G0, s["upv"], m) + cv(g, s["UVf"], m)
        s["CU"][m] = cv(d.c0, u, m) + cv(cw, Uf, m)
        wv = cs(xi, u, m) + cs(o1, v, m)
        rAB = (2 * cs(xihh, s["T1"], m) - 2 * cs(xio2, Dv, m)
               + ap1 * (matvec(d.omDo, wv) - cs(xi, s["GUV"], m) + cs(o1, v, m) - n1 * cs(xi, s["CU"], m))
               + F["AB"][m])
        cf0, cfm10 = cf[0], s["cfm1"][0]
        a11, a12 = -2 * hh[0] + 0 * cf0, 2 * hh[0] * cf0
        a21, a22 = 2 * xihh[0] * cfm10, 2 * xihh[0] * cf0 - 2 * xio2[0]
        if solve:
            det = a11 * a22 - a12 * a21
            pu = mids((-rA * a22 + a12 * rAB) / det)
            pv = mids((-a11 * rAB + a21 * rA) / det)
        else:
            pu, pv = check["U"][m + 1] * (m + 1), check["V"][m + 1] * (m + 1)
            rec("A", rA, a11 * pu + a12 * pv)
            rec("AB", rAB, a21 * pu + a22 * pv)
        u[m + 1] = pu / (m + 1) if not solve else mids(pu / (m + 1))
        v[m + 1] = pv / (m + 1) if not solve else mids(pv / (m + 1))
        Du[m] = Du[m] + pu
        Dv[m] = Dv[m] + pv
        s["inA"][m] = s["inA"][m] + pu - cf0 * pv
        s["T1"][m] = s["T1"][m] + cfm10 * pu + cf0 * pv
    return s, res


def step(ser, h, p):
    acc = ser[p].copy()
    for m in range(p - 1, -1, -1):
        acc = acc * h + ser[m]
    return mids(acc)


def wstar_at(pr, tq, cprec):
    ctx.prec = cprec
    return {f: np.array([arb(pr.Bp[f][i](tq) / pr.den) for i in range(pr.M)], dtype=object) for f in OUTF}


def loss_at(pr, vals, ws, P, cprec):
    """max over fields of log10(max|W_step - W*| / max|W*|) + P log10 2"""
    ctx.prec = cprec
    per = {}
    for f in OUTF:
        dv = vals[f] - ws[f]
        per[f] = lgmax(dv) - lgmax(ws[f])
    return max(per.values()) + P * L10_2, per


def grid(pr, kappa):
    a, N = pr.a, pr.N
    tJ = Fraction(1, 2 + a)
    t = Fraction(round(tJ / 20 * 2 ** 40), 2 ** 40)
    ts = [t]
    while True:
        h = Fraction(round(kappa * t * (1 - t) / N * 2 ** 48), 2 ** 48)
        if t + h >= tJ:
            ts.append(tJ)
            break
        t = t + h
        ts.append(t)
    return [fmpq(x.numerator, x.denominator) for x in ts], [float(x / tJ) for x in ts]


def e1(pr, ts, idx, p, cprec, oms):
    out = {}
    ok_all, fail_all = True, True
    for lab, i in idx.items():
        t0 = time.time()
        C = center(pr, ts[i], p, cprec, cancel=True, wstar=True)
        d = round_cd(pr, C, cprec, oms)
        w0 = (C.WT["U"][0], C.WT["V"][0], C.WT["c"][0])
        _, res = orders(pr, d, w0, 11, check=C.WT, lin=LIN)
        worst = {e: max(res[e]) for e in EQS}
        ok = all(w <= E1_BAR for w in worst.values()) and C.rad <= RAD_BAR
        ok_all &= ok
        fail_all &= not ok
        out[lab] = {"t_over_tJ": float(ts[i] * (2 + pr.a)), "worst": worst, "per_order": res, "rad_log2": C.rad,
                    "cancel": C.cancel, "pass": ok, "sec": time.time() - t0}
        print(f"E1 at {lab} (t = {out[lab]['t_over_tJ']:.4f} t_J): worst over orders 0-10 " +
              ", ".join(f"{e} 1e{worst[e]:.1f}" for e in EQS) + f"; center radius 2^{C.rad:.0f}; input cancellation "
              f"A_0 {C.cancel['A_0']['order0']:.1f} (order 0), {C.cancel['A_0']['max']:.1f} (max), Q "
              f"{C.cancel['Q']['order0']:.1f}, {C.cancel['Q']['max']:.1f}: {'PASS' if ok else 'FAIL'} "
              f"({time.time() - t0:.0f} s)", flush=True)
    return out, ok_all, fail_all


def h3(pr, Rq, ts, idx, p, cprec, oms):
    """T0 and T1 of the raw README's "H3: the hooked series has a defect" (2026-12-01 10:30 UTC)"""
    t0all = time.time()
    paths = opt("hk").split(",")
    kaps = opt("kap").split(",")
    assert len(paths) == len(kaps) == 2 and mp.mpf(kaps[0]) == 0, (paths, kaps)
    N, M = pr.N, pr.M
    kq = Fraction(kaps[1])  # exact: mp.mpf at the default 15 digits would round 1 + 10^30 to 10^30
    assert kq.denominator == 1, kaps[1]
    kc = int(kq)
    out = {"hk": paths, "kap": kaps}
    # the hooked file's own scale: order N of each field over the base's, exactly from the stored strings
    zb, zc = np.load(pr.path), np.load(paths[1])
    sdev = max(abs(Fraction(str(zc[f][N][i])) / Fraction(str(zb[f][N][i])) / kc - 1)
               for f in ("U", "V", "X", "c", "G") for i in range(M) if Fraction(str(zb[f][N][i])) != 0)
    lsd = math.log10(sdev.numerator) - math.log10(sdev.denominator) if sdev else -math.inf  # below float range
    out["scale_check"] = lsd
    print(f"T0 scale: {paths[1]}'s order N over the base's against kappa {kaps[1]}: 1e{lsd:.1f} relative", flush=True)
    if lsd > -100:
        print("T0 scale: the file's hook is not --kap; give its kappa (README: kappa_c = 1 + 10^30). Not judged.",
              flush=True)
        sys.exit(2)
    # T0
    base = np.load(pr.path)
    dd, TT = {}, {}
    t0 = {}
    for path, kp in zip(paths, kaps):
        r, Jk = hooked(path, pr)
        same = all(np.array_equal(r[f][:N], base[f][:N]) for f in FIELDS)
        dd[kp], TT[kp] = defect(pr, path)
        ds = dsize(pr, Rq, dd[kp], TT[kp])
        a_ = max(max(ds[e][5:8]) for e in EQS)
        t0[kp] = {"J": Jk, "A0_identical": same, "size": ds, "tail_N4_N6": a_, "pass_a": a_ <= -300}
        print(f"T0 kappa {kp} ({path}, J {Jk}): orders < N identical to the base series: {'yes' if same else 'NO'}; "
              f"log10 max|D_e[k]| over A_0's max|R_e| at k = N-1..N+{DEXTRA - 1}:", flush=True)
        for e in EQS:
            print(f"    {e:2s} " + " ".join(f"{x:8.1f}" for x in ds[e]), flush=True)
        print(f"  (a) worst at k = N+4..N+6: 1e{a_:.1f} (<= 1e-300: {'PASS' if a_ <= -300 else 'FAIL'})", flush=True)
    # (b) exact: D(kc) 2^T0 against (1 - kc) D(0) 2^Tc, relative to max |D(kc)| per equation
    def prop(dc, Tc, fac):
        worst = -math.inf
        for e in EQS:
            mx = max(lg_int(v) for row in dc[e] for v in row) - Tc[e] * L10_2
            for row_c, row_0 in zip(dc[e], dd[kaps[0]][e]):
                for vc, v0 in zip(row_c, row_0):
                    diff = (vc << TT[kaps[0]][e]) - (fac * v0 << Tc[e])
                    worst = max(worst, lg_int(diff) - (Tc[e] + TT[kaps[0]][e]) * L10_2 - mx)
        return worst
    pb = prop(dd[kaps[1]], TT[kaps[1]], 1 - kc)
    pbc = prop(dd[kaps[1]], TT[kaps[1]], 1 - kc - kc // 10 ** 20)  # control: kappa_c (1 + 1e-20)
    dbump, Tbump = defect(pr, paths[0], bump=(N + 5, 300))
    ab = max(max(dsize(pr, Rq, dbump, Tbump)[e][5:8]) for e in EQS)
    out["T0"] = {"per_kappa": t0, "b_rel": pb, "pass_b": pb <= -300, "ctl_b_rel": pbc, "ctl_b_fires": pbc > -300,
                 "ctl_a_tail": ab, "ctl_a_fires": ab > -300}
    okT0 = all(t["pass_a"] and t["A0_identical"] for t in t0.values()) and pb <= -300
    ctlT0 = pbc > -300 and ab > -300
    print(f"  (b) D(kappa {kaps[1]}) against (1 - kappa) D(0): 1e{pb:.1f} relative (<= 1e-300: "
          f"{'PASS' if pb <= -300 else 'FAIL'})", flush=True)
    print(f"  controls: (b) with kappa (1 + 1e-20) 1e{pbc:.1f} ({'fires' if pbc > -300 else 'DID NOT FIRE'}); (a) with "
          f"order N+5 of kappa 0 times 1 + 2^-300, tail 1e{ab:.1f} ({'fires' if ab > -300 else 'DID NOT FIRE'})",
          flush=True)
    print(f"T0: {'PASS' if okT0 else 'FAIL'}; controls {'fire' if ctlT0 else 'DO NOT FIRE'} ({time.time() - t0all:.0f} s)",
          flush=True)
    # T1
    ctx.prec = cprec
    cbk = {}
    pr.CQD = {}
    for path, kp in zip(paths, kaps):
        cbk[kp] = hooked_cb(pr, path)
        pr.CQD[kp] = dmat(dd[kp], TT[kp])
    t1 = {}
    okT1, ctlT1 = True, True
    for lab, i in idx.items():
        tq = time.time()
        C = center(pr, ts[i], p, cprec, wstar=True)
        tc = arb(ts[i])
        t1[lab] = {"t_over_tJ": float(ts[i] * (2 + pr.a)), "rad_log2": C.rad}
        for kp in kaps:
            CBk, Jk = cbk[kp]
            ctx.prec = cprec
            WTk = blocks((CBk * Smat(tc, Jk + 1, 12)) * pr.ap1N, FIELDS, M, 12)
            H = {f: C.WT[f] - np.array(WTk[f], dtype=object) for f in FIELDS}
            hrad = max(max(lg(x.rad()) for x in H[f][m]) - lgmax(H[f][m]) for f in FIELDS for m in range(12))
            w0 = (H["U"][0], H["V"][0], H["c"][0])
            row = {"H_rad_rel": hrad}
            for v, kw in (("FD", {"fsrc": kp}), ("F0", {"fzero": True}), ("FDm", {"fsrc": kp, "fmul": "1e-10"})):
                d = round_cd(pr, C, cprec, oms, **kw)
                _, res = orders(pr, d, w0, 11, check=H, lin=True)
                row[v] = {"worst": {e: max(res[e]) for e in EQS}, "per_order": res}
                row[v]["max"] = max(row[v]["worst"].values())
            judged = lab in ("t_0", "mid")
            okp = row["FD"]["max"] <= E1_BAR
            fa, fb = row["F0"]["max"] > E1_BAR, row["FDm"]["max"] > E1_BAR
            if judged:
                okT1 &= okp
            if lab == "t_0":
                ctlT1 &= fa and fb
            row.update({"pass": okp if judged else None, "ctl_A_fires": fa, "ctl_B_fires": fb})
            t1[lab][kp] = row
            print(f"T1 at {lab} ({t1[lab]['t_over_tJ']:.4f} t_J), kappa {kp}: H's radius 1e{hrad:.1f} of |H|; worst over "
                  f"orders 0-10 with F_D " + ", ".join(f"{e} 1e{row['FD']['worst'][e]:.1f}" for e in EQS)
                  + f": {('PASS' if okp else 'FAIL') if judged else 'reported'}; control A (F = 0) 1e{row['F0']['max']:.1f}"
                  f" ({'fires' if fa else 'no fire'}), control B (F_D (1 + 1e-10)) 1e{row['FDm']['max']:.1f} "
                  f"({'fires' if fb else 'no fire'})", flush=True)
        print(f"  center {lab}: radius 2^{C.rad:.0f}; {time.time() - tq:.0f} s", flush=True)
    out["T1"] = {"points": t1, "pass": okT1, "controls_fire": ctlT1}
    print(f"T1: {'PASS' if okT1 else 'FAIL'}; controls at t_0 {'fire' if ctlT1 else 'DO NOT FIRE'}", flush=True)
    ok = okT0 and ctlT0 and okT1 and ctlT1
    out["pass"] = ok
    print(f"H3 on the series (T0, T1 with controls): {'PASS' if ok else 'FAIL'}; {time.time() - t0all:.0f} s; end {utc()}",
          flush=True)
    return out, ok


def main():
    mode = sys.argv[1]
    path, statep = sys.argv[2], sys.argv[3]
    kappa, p = int(opt("kappa", "4")), int(opt("p", "56"))
    cprec, nin = int(opt("cprec", "1024")), int(opt("steps_in", "50"))
    T0 = time.time()
    print(f"a1_step {mode} start {utc()}; kappa {kappa}, p {p}, cprec {cprec}, mutate {MUT or 'none'}, "
          f"equation {'band 1 linear (L_E)' if LIN else 'full fields'}, b_0 test {'on' if B0 else 'off'}", flush=True)
    pr = load(path, statep, opt("mob", MOBDEF))
    Rq = residuals(pr)
    build_mats(pr, Rq, cprec)
    if FD and mode == "run":
        ctx.prec = cprec
        dk0, Tk0 = defect(pr, HK0)
        pr.CQD = {"k0": dmat(dk0, Tk0)}
        ds = dsize(pr, Rq, dk0, Tk0)
        print(f"H3 forcing F_D from {HK0}'s defect, k = N-1..N+{DEXTRA - 1} (log10 max|D_e[k]| over A_0's max|R_e|): "
              + "; ".join(f"{e} " + " ".join(f"{x:.0f}" for x in ds[e]) for e in EQS), flush=True)
    ts, sf = grid(pr, kappa)
    n = len(ts) - 1
    imid = min(range(n + 1), key=lambda i: abs(sf[i] - 0.5))
    print(f"grid: {n} steps, t_0 = {sf[0]:.6f} t_J, middle point {imid} at {sf[imid]:.4f} t_J", flush=True)
    oms = OmMats(pr)
    out = {"src": path, "D": pr.D, "N": pr.N, "M": pr.M, "a": pr.a, "prec": pr.prec, "J": pr.J, "kappa": kappa, "p": p,
           "cprec": cprec, "steps": n, "mutate": MUT, "lin": LIN, "b0": B0, "delta_match": pr.delta_match, "delta_rel": pr.delta_rel, "eq_check_low": pr.low}
    if mode == "h3":
        res, ok = h3(pr, Rq, ts, {"t_0": 0, "mid": imid, "t_J": n}, p, cprec, oms)
        out["h3"] = res
        if opt("json"):
            json.dump(out, open(opt("json"), "w"), indent=1, default=str)
        return 0 if ok else 1
    E1, ok1, fail1 = e1(pr, ts, {"t_0": 0, "mid": imid, "t_J": n}, p, cprec, oms)
    out["E1"] = E1
    if mode == "e1":
        if MUT:
            print(f"control --mutate=eq: {'fired (E1 FAILED at every center, as required)' if fail1 else 'DID NOT FIRE'}"
                  f"; {time.time() - T0:.0f} s; end {utc()}", flush=True)
            rc = 0 if fail1 else 1
        else:
            print(f"E1: {'PASS' if ok1 else 'FAIL'}; {time.time() - T0:.0f} s; end {utc()}", flush=True)
            rc = 0 if ok1 else 1
        if opt("json"):
            json.dump(out, open(opt("json"), "w"), indent=1, default=str)
        return rc
    if not ok1 and opt("e1gate", "1") != "0":
        print("E1 FAILED: the stepper does not run", flush=True)
        return 1
    if not ok1:
        print("E1 FAILED; --e1gate=0: the run continues, and its numbers are reported, not judged (rc stays 1)",
              flush=True)
    # outward, three variants in lockstep
    # variant: (P_s, forcing factor, k - 1 for the b_0 runs, homogeneous)
    var = {"212": (212, None, None, False), "160": (160, None, None, False), "212F": (212, "1e-20", None, False)}
    MAIN = tuple(var)
    b0c = int(opt("b0c", "20"))
    if B0:
        var.update({"k0": (212, None, -1, False), "k2": (212, None, 1, False), "kc": (212, None, 10 ** b0c, False),
                    "h": (212, None, None, True)})
    rep = sorted({min(range(n + 1), key=lambda i: abs(sf[i] - s / 10)) for s in range(1, 10)} | {0, n})
    ws0 = wstar_at(pr, ts[0], cprec)
    ctx.prec = cprec
    b0v = {f: np.array([arb(fmpq(pr.B[f][i][0]) / pr.den) for i in range(pr.M)], dtype=object) for f in OUTF}
    bases, cinfo = {}, {}
    if HK0:
        wk0, Jk0, lk0, _ = split_at(HK0, pr, ts[0], cprec)
        g0 = {f: ws0[f] - wk0[f] for f in OUTF}
        cinfo.update({"hk0": HK0, "J_k0": Jk0, "last_k0_t0": lk0})
        var.update({"g": (212, None, None, True), "g160": (160, None, None, True)})
        bases["g"] = bases["g160"] = g0
        if FD:  # T2: g's start, forced by F_D (H3) and by F_D (1 + 1e-10)
            var.update({"gD": (212, None, None, "D"), "gDm": (212, "1e-10", None, "D")})
            bases["gD"] = bases["gDm"] = g0
        for e in PLANTS:
            var[f"p{e}"] = (212, None, None, False)
            bases[f"p{e}"] = {f: ws0[f] + arb(10) ** -e * g0[f] for f in OUTF}
    dkeys = {}
    for path in DST:
        wP, JP, lP, pP = split_at(path, pr, ts[0], cprec)
        k = f"d{pP}"
        dkeys[k] = path
        var[k] = (212, None, None, True)
        bases[k] = {f: wP[f] - ws0[f] for f in OUTF}
        cinfo[k] = {"src": path, "J": JP, "last_t0": lP,
                    "start_rel": max(lgmax(bases[k][f]) - lgmax(ws0[f]) for f in OUTF)}
    if HK0 or DST:
        ctx.prec = cprec
        lw0 = max(lgmax([arb(fmpq(pr.B[f][i][pr.J]) * ts[0] ** pr.J / pr.den) for i in range(pr.M)]) - lgmax(ws0[f])
                  for f in OUTF)
        cinfo["last_t0"] = lw0
        print("carry variants: " + ", ".join(k for k in var if k in bases) + f"; last term at t_0 over the start: "
              f"this series 1e{lw0:.1f}" + (f", hooked 1e{lk0:.1f} (J {Jk0})" if HK0 else "")
              + "".join(f", {k} 1e{cinfo[k]['last_t0']:.1f} (J {cinfo[k]['J']}, start diff 1e{cinfo[k]['start_rel']:.1f})"
                        for k in dkeys), flush=True)
    state = {}
    for k, (P, _, kk, hom) in var.items():
        ctx.prec = cprec
        if k in bases:
            base = bases[k]
        elif hom:
            base = b0v
        elif kk is not None and MUT != "seed":
            base = {f: ws0[f] + kk * b0v[f] for f in ("U", "V", "c")}
        else:
            base = ws0
        ctx.prec = P
        state[k] = tuple(mids(base[f]) for f in ("U", "V", "c"))
    prof = {k: [] for k in var}
    gprof = []
    trunc = {k: -math.inf for k in var}
    bj = None
    radw = -math.inf
    tl = time.time()
    for i in range(n + 1):
        C = center(pr, ts[i], p, cprec)
        radw = max(radw, C.rad)
        if C.rad > RAD_BAR:
            print(f"STOP: center {i} radius 2^{C.rad:.0f} > 2^{RAD_BAR}; raise --cprec", flush=True)
            out["stop"] = {"center": i, "rad_log2": C.rad}
            json.dump(out, open(opt("json"), "w"), indent=1, default=str) if opt("json") else None
            return 2
        ws = wstar_at(pr, ts[i], cprec) if i in rep else None
        dc, cur = {}, {}
        for k, (P, fm, kk, hom) in var.items():
            if (P, fm, hom) not in dc:
                dc[(P, fm, hom)] = round_cd(pr, C, P, oms, fm, fzero=hom is True, fsrc="k0" if hom == "D" else None)
            d = dc[(P, fm, hom)]
            nord = p if i < n else 1
            ser, _ = orders(pr, d, state[k], nord, lin=LIN or bool(hom))
            if ws is not None:
                ctx.prec = P
                vals = {"U": state[k][0], "V": state[k][1], "Q": state[k][0] - state[k][1], "X": ser["x"][0],
                        "c": state[k][2], "G": ser["g"][0]}
                cur[k] = vals
                if k in MAIN:
                    ls, per = loss_at(pr, vals, ws, P, cprec)
                    prof[k].append({"i": i, "t_over_tJ": sf[i], "loss": ls, "per": per})
            if i < n:
                ctx.prec = P
                h = arb(ts[i + 1] - ts[i])
                state[k] = tuple(step(ser[f], h, p) for f in ("u", "v", "cw"))
                tr = max(lgmax(ser[f][p] * h ** p) - lgmax(ser[f][0]) for f in ("u", "v", "cw"))
                trunc[k] = max(trunc[k], tr)
        if ws is not None and GPROF:
            ctx.prec = cprec
            wk0i, _, lk0i, _ = split_at(HK0, pr, ts[i], cprec)
            gsi = {f: ws[f] - wk0i[f] for f in OUTF}
            gp = {"i": i, "t_over_tJ": sf[i], "g": max(lgmax(cur["g"][f]) - lgmax(ws[f]) for f in OUTF),
                  "b0H": max(lgmax(gsi[f]) - lgmax(ws[f]) for f in OUTF),
                  "rel": max(lgmax(cur["g"][f] - gsi[f]) - lgmax(gsi[f]) for f in OUTF), "last_k0": lk0i}
            if FD:
                gp["gD"] = max(lgmax(cur["gD"][f]) - lgmax(ws[f]) for f in OUTF)
                gp["rel_gD"] = max(lgmax(cur["gD"][f] - gsi[f]) - lgmax(gsi[f]) for f in OUTF)
            gprof.append(gp)
            print(f"  g at {sf[i]:.3f} t_J (log10 over |W*|): g {gp['g']:.2f}, series' b_0 H {gp['b0H']:.2f}, relative "
                  f"difference {gp['rel']:.2f}" + (f"; gD {gp['gD']:.2f}, relative difference {gp['rel_gD']:.2f}"
                                                  if FD else "") + f"; hooked split's last term {lk0i:.1f}", flush=True)
        if ws is not None and B0:
            ctx.prec = cprec
            for k in ("k0", "k2", "kc"):
                per = {f: lgmax(cur[k][f] - cur["212"][f]) - lgmax(ws[f]) for f in OUTF}
                prof[k].append({"i": i, "t_over_tJ": sf[i], "per": per, "move": max(per.values())})
            per = {f: lgmax(cur["h"][f]) - lgmax(ws[f]) for f in OUTF}
            prof["h"].append({"i": i, "t_over_tJ": sf[i], "per": per, "size": max(per.values())})
            if i == n:
                A0J = {f: np.array(C.A0[f][0], dtype=object) for f in FIELDS}
                A0J["Q"] = A0J["U"] - A0J["V"]
                lY = {f: lgmax(A0J[f] + ws[f]) for f in OUTF}
                rel = lambda v: max(lgmax(v[f]) - lY[f] for f in OUTF)  # noqa: E731
                lin = {}
                for k, kk in (("k0", -1), ("k2", 1), ("kc", 10 ** b0c)):
                    lin[k] = max(lgmax((cur[k][f] - cur["212"][f]) - kk * cur["h"][f]) - lgmax(kk * cur["h"][f])
                                 for f in OUTF)
                bj = {"floor": rel({f: cur["212"][f] - ws[f] for f in OUTF}),
                      "m_b0": rel(cur["h"]),
                      "d": {k: rel({f: cur[k][f] - cur["212"][f] for f in OUTF}) for k in ("k0", "k2", "kc")},
                      "lin": lin,
                      "m_b0_over_V": max(lgmax(cur["h"][f]) - lgmax(ws[f]) for f in OUTF),
                      "b0_over_Y": rel(b0v),
                      "b0_1131": max(lgmax(b0v[f]) for f in OUTF) + pr.N * math.log10((1 + pr.a) / (2 + pr.a)),
                      "lY": lY, "b0c": b0c}
        if i == n and (HK0 or DST or opt("save")):
            ctx.prec = cprec
            A0J = {f: np.array(C.A0[f][0], dtype=object) for f in FIELDS}
            A0J["Q"] = A0J["U"] - A0J["V"]
            lY = {f: lgmax(A0J[f] + ws[f]) for f in OUTF}
            rel = lambda v: max(lgmax(v[f]) - lY[f] for f in OUTF)  # noqa: E731
            cy = {"lY": lY, "floor": rel({f: cur["212"][f] - ws[f] for f in OUTF})}
            if HK0:
                cy["m0_step"] = rel(cur["g"])
                cy["m0_step_per"] = {f: lgmax(cur["g"][f]) - lY[f] for f in OUTF}
                cy["g160_rel"] = max(lgmax(cur["g160"][f] - cur["g"][f]) - lgmax(cur["g"][f]) for f in OUTF)
                cy["plants"] = {}
                for e in PLANTS:
                    dv = {f: cur[f"p{e}"][f] - cur["212"][f] for f in OUTF}
                    eg = {f: arb(10) ** -e * cur["g"][f] for f in OUTF}
                    cy["plants"][e] = {"move": rel(dv), "pred": cy["m0_step"] - e,
                                       "lin": max(lgmax(dv[f] - eg[f]) - lgmax(eg[f]) for f in OUTF)}
                if Jk0 == pr.J:
                    wk0J, _, lk0J, _ = split_at(HK0, pr, ts[n], cprec)
                    gs = {f: ws[f] - wk0J[f] for f in OUTF}
                    cy["K3"] = {"m0_series": rel(gs), "rel_diff": max(lgmax(cur["g"][f] - gs[f]) - lgmax(gs[f])
                                                                    for f in OUTF), "last_k0_tJ": lk0J}
                    if FD:
                        rd = lambda x: max(lgmax(x[f] - gs[f]) - lgmax(gs[f]) for f in OUTF)  # noqa: E731
                        cy["T2"] = {"m0_gD": rel(cur["gD"]), "m0_series": rel(gs), "rel_diff": rd(cur["gD"]),
                                    "g_rel": rel({f: cur["gD"][f] - cur["g"][f] for f in OUTF}),
                                    "ctl_move": rel({f: cur["gDm"][f] - cur["gD"][f] for f in OUTF}),
                                    "ctl_rel_diff": rd(cur["gDm"])}
            if DST:
                A0ref = a0_at(pr.path, pr, ts[n], cprec)
                cy["a0_self"] = rel({f: A0ref[f] - A0J[f] for f in OUTF})
                cy["d"] = {}
                for k, path in dkeys.items():
                    A0P = a0_at(path, pr, ts[n], cprec)
                    dA = {f: A0P[f] - A0ref[f] for f in OUTF}
                    cy["d"][k] = {"W": rel(cur[k]), "A0": rel(dA), "J_dec": rel({f: dA[f] + cur[k][f] for f in OUTF})}
            cinfo["join"] = cy
            if opt("save"):
                sv = {f"A0_{f}": strs(A0J[f]) for f in OUTF}
                sv.update({f"Ws_{f}": strs(ws[f]) for f in OUTF})
                for k in var:
                    sv.update({f"{k}_{f}": strs(cur[k][f]) for f in OUTF})
                np.savez_compressed(opt("save"), variants=np.array(list(var)), D=pr.D, N=pr.N, a=pr.a, prec=pr.prec,
                                    src=pr.path, **sv)
        if i in rep:
            print(f"  out {i}/{n} t {sf[i]:.3f} t_J: loss " + ", ".join(f"{k} {prof[k][-1]['loss']:.2f}" for k in MAIN)
                  + ("; b_0 moves (rel W*) " + ", ".join(f"{k} {prof[k][-1]['move']:.2f}" for k in ("k0", "k2", "kc"))
                     + f", h {prof['h'][-1]['size']:.2f}" if B0 else "") + f"; {time.time() - tl:.0f} s; {utc()}",
                  flush=True)
    out["outward"] = {"gprof": gprof, "profile": prof, "trunc_log10": trunc, "rad_log2_worst": radw, "sec": time.time() - tl}
    L212, L160, LF = (prof[k][-1]["loss"] for k in ("212", "160", "212F"))
    # inward control from W*(t_J) at 212 bits
    tl = time.time()
    ctx.prec = 212
    wsJ = wstar_at(pr, ts[n], cprec)
    ctx.prec = 212
    st = tuple(mids(wsJ[f]) for f in ("U", "V", "c"))
    inw = []
    for i in range(n, n - nin - 1, -1):
        C = center(pr, ts[i], p, cprec)
        d = round_cd(pr, C, 212, oms)
        nord = p if i > n - nin else 1
        ser, _ = orders(pr, d, st, nord, lin=LIN)
        ws = wstar_at(pr, ts[i], cprec)
        vals = {"U": st[0], "V": st[1], "Q": st[0] - st[1], "X": ser["x"][0], "c": st[2], "G": ser["g"][0]}
        ls, per = loss_at(pr, vals, ws, 212, cprec)
        inw.append({"i": i, "t_over_tJ": sf[i], "loss": ls})
        if i > n - nin:
            ctx.prec = 212
            h = arb(ts[i - 1] - ts[i])
            st = tuple(step(ser[f], h, p) for f in ("u", "v", "cw"))
    Lin = inw[-1]["loss"]
    k10 = [x["loss"] for x in inw]
    slope = (k10[-1] - k10[min(5, len(k10) - 1)]) / max(1, len(k10) - 1 - min(5, len(k10) - 1))
    out["inward"] = {"profile": inw, "loss": Lin, "slope_per_step": slope, "sec": time.time() - tl}
    print(f"  in: from t_J back {nin} steps to {inw[-1]['t_over_tJ']:.4f} t_J: loss {Lin:.2f}, growth "
          f"{slope:.2f} decades/step (from step 5 on); {time.time() - tl:.0f} s", flush=True)
    valid = abs(L212 - L160) <= 2
    e2 = valid and L212 <= E2_BAR
    e3 = Lin >= L212 + 10
    e4 = LF > E2_BAR
    out["verdict"] = {"E1": ok1, "E2_loss": L212, "E2_loss160": L160, "E2_valid": valid, "E2": e2, "E3_loss_in": Lin,
                      "E3": e3, "E4_loss": LF, "E4": e4, "trunc_log10": trunc, "sec": time.time() - T0}
    print(f"E2 loss at t_J: {L212:.2f} (212 bits), {L160:.2f} (160 bits; valid iff within 2: "
          f"{'yes' if valid else 'NO, void'}); bar 32: {'PASS' if e2 else 'FAIL'}", flush=True)
    print(f"E3 inward loss {Lin:.2f} >= {L212 + 10:.2f}: {'PASS' if e3 else 'FAIL'}", flush=True)
    print(f"E4 forcing control loss {LF:.2f} > 32: {'PASS' if e4 else 'FAIL'}", flush=True)
    print(f"last Taylor term over the value, worst step: " + ", ".join(f"{k} 1e{trunc[k]:.1f}" for k in var)
          + f"; center radius worst 2^{radw:.0f}; {time.time() - T0:.0f} s; end {utc()}", flush=True)
    okb = True
    if B0:
        b1 = bj["m_b0"] < -64
        pred = b0c + bj["m_b0"]
        resolved = pred >= bj["floor"] + 4
        b2 = abs(bj["d"]["kc"] - pred) <= 0.5 if resolved else None
        bj.update({"B1_droppable": b1, "B2_pred": pred, "B2_resolved": resolved, "B2": b2})
        out["b0"] = bj
        print(f"b_0 test (log10, relative to max|Y_f(t_J)|): m_b0 {bj['m_b0']:.2f}; moves d_0 {bj['d']['k0']:.2f}, "
              f"d_2 {bj['d']['k2']:.2f}, d_c {bj['d']['kc']:.2f}; floor (k = 1 run's error) {bj['floor']:.2f}",
              flush=True)
        print(f"B1: b_0 {'IS' if b1 else 'is NOT'} droppable at the join (m_b0 {bj['m_b0']:.2f} vs -64)", flush=True)
        print(f"B2 control: predicted {pred:.2f}, measured {bj['d']['kc']:.2f}, floor + 4 = {bj['floor'] + 4:.2f}: "
              + ("UNRESOLVED" if not resolved else ("PASS" if b2 else "FAIL")), flush=True)
        print(f"B3 linearity (reported): " + ", ".join(f"{k} {v:.2f}" for k, v in bj["lin"].items())
              + f"; m_b0 relative to V {bj['m_b0_over_V']:.2f}; |b_0|/|Y| {bj['b0_over_Y']:.2f}; #1131's "
              f"|b_0| ((1 + a) t_J)^N {bj['b0_1131']:.2f}", flush=True)
        okb = b2 is True
        if MUT == "seed":
            print(f"control --mutate=seed: {'fired (B2 FAILED, as required)' if b2 is False else 'DID NOT FIRE'}",
                  flush=True)
    okc = True
    if HK0 or DST or opt("save"):
        out["carry"] = cinfo
        cy = cinfo["join"]
        print(f"carry (log10, relative to max|Y_f(t_J)|): floor {cy['floor']:.2f}", flush=True)
        if HK0:
            m0s = cy["m0_step"]
            print(f"m_0^step {m0s:.2f}; per field " + ", ".join(f"{f} {v:.2f}" for f, v in cy["m0_step_per"].items())
                  + f"; g at 160 bits against 212: 1e{cy['g160_rel']:.1f} of g", flush=True)
            c1 = True
            for e, pl in cy["plants"].items():
                pred, mv = pl["pred"], pl["move"]
                resolved = pred >= cy["floor"] + 4
                near = abs(mv - pred) <= 0.5 if resolved else None
                fires = mv > -64
                need = True if pred >= -61 else (False if pred <= -67 else None)
                okp = near is not False and (need is None or fires == need)
                pl.update({"resolved": resolved, "near": near, "fires": fires, "must_fire": need, "ok": okp})
                c1 = c1 and okp
                print(f"C1 plant eps 1e-{e}: move {mv:.2f}, predicted {pred:.2f} ("
                      + ("unresolved" if not resolved else f"within 0.5: {'yes' if near else 'NO'}")
                      + f"); K1 on the plant {'fails (fires)' if fires else 'passes'}, required "
                      + {True: "fire", False: "no fire", None: "either"}[need] + f"; linearity 1e{pl['lin']:.1f}: "
                      + ("OK" if okp else "FAIL"), flush=True)
            k3 = True
            if "K3" in cy:
                k3s = cy["K3"]
                k3 = abs(m0s - k3s["m0_series"]) <= 0.5
                if opt("m0"):
                    k3 = k3 and abs(m0s - float(opt("m0"))) <= 0.5
                cy["K3"]["pass"] = k3
                print(f"K3: m_0^step {m0s:.2f} against the series' {k3s['m0_series']:.2f} (this script)"
                      + (f" and {float(opt('m0')):.2f} (h_join)" if opt("m0") else "")
                      + f"; g(t_J) against the series' b_0 H(t_J): 1e{k3s['rel_diff']:.1f}; hooked split's last term "
                      f"at t_J 1e{k3s['last_k0_tJ']:.1f}: {'PASS' if k3 else 'FAIL'}", flush=True)
            else:
                print(f"K3: not available (hooked J {cinfo['J_k0']} < J {pr.J})", flush=True)
            print(f"C1: {'PASS' if c1 else 'FAIL'}", flush=True)
            okc = c1 and k3
            if FD:
                t2 = cy.get("T2")
                if t2 is None:
                    print(f"T2: not available (hooked J {cinfo['J_k0']} < J {pr.J})", flush=True)
                    okc = False
                else:
                    pa = abs(t2["m0_gD"] - t2["m0_series"]) <= 0.5
                    pb = t2["rel_diff"] <= -20
                    ca = abs(t2["ctl_move"] - (t2["g_rel"] - 10)) <= 0.5
                    cb = t2["ctl_rel_diff"] > -20
                    gref = float(opt("gref")) if opt("gref") else None
                    pg = None if gref is None else abs(m0s - gref) <= 0.1
                    t2.update({"pass_m0": pa, "pass_rel": pb, "ctl_move_ok": ca, "ctl_fires": cb, "g_ref": gref,
                               "g_ref_ok": pg, "pass": pa and pb and ca and cb and pg is not False})
                    print(f"T2 (H3 in the stepper): |gD(t_J)| {t2['m0_gD']:.2f} against the series' "
                          f"{t2['m0_series']:.2f} (within 0.5: {'yes' if pa else 'NO'}); |gD - H|/|H| at t_J "
                          f"1e{t2['rel_diff']:.1f} (<= 1e-20: {'yes' if pb else 'NO'})", flush=True)
                    print(f"T2 control: gDm - gD {t2['ctl_move']:.2f}, |gD - g| - 10 = {t2['g_rel'] - 10:.2f} (within "
                          f"0.5: {'yes' if ca else 'NO'}); gDm against H 1e{t2['ctl_rel_diff']:.1f} (fails 1e-20, as "
                          f"required: {'yes' if cb else 'NO'})" + ("" if gref is None else
                          f"; g {m0s:.2f} against the earlier {gref:.2f} (within 0.1: {'yes' if pg else 'NO'})"),
                          flush=True)
                    print(f"T2: {'PASS' if t2['pass'] else 'FAIL'} (K3 above is reported only in an H3 run)",
                          flush=True)
                    okc = c1 and t2["pass"]
        if DST:
            print(f"A_0(t_J): center data against the exact sum 1e{cy['a0_self']:.1f}", flush=True)
            for k, dv in cy["d"].items():
                print(f"{k}: start difference carried 1e{dv['W']:.2f}, A_0's difference 1e{dv['A0']:.2f}, J_dec "
                      f"1e{dv['J_dec']:.2f}", flush=True)
        if opt("save"):
            print(f"join values saved to {opt('save')}", flush=True)
    if opt("json"):
        json.dump(out, open(opt("json"), "w"), indent=1, default=str)
    if MUT == "seed":
        return 0 if (B0 and out["b0"]["B2"] is False) else 1
    return 0 if (ok1 and e2 and e3 and e4 and okb and okc) else 1


if __name__ == "__main__":
    sys.exit(main())
