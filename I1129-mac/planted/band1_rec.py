"""#1129, route (b), measurement 2: band 1's own recurrence L_E[A_1] = -R(A_0)/E_N, order by order (criteria in
../README.md, "Route (b), measurement 2", written 2026-11-30 20:51 UTC before any run).

    band1_rec.py run REF.npz STATE.npz MOBDIR --prec=B [--A0bits=B] [--Fbits=A0bits] [--seed=0|1] --out=OUT.npz
        [--mutate=Na]
    band1_rec.py cmp RUN.npz REFRUN.npz [--json=OUT.json]
    band1_rec.py refcheck REFRUN.npz REF.npz R0.json [--json=OUT.json]
    band1_rec.py judge CMP_106_0.json CMP_106_1.json CMP_212_0.json CMP_212_1.json
    band1_rec.py planted MOBDIR [--D=40] [--M=8] [--prec=400] [--mutate=Na]

The series y = A_0 + E_N A_1 + E_N^2 A_2 + ..., E_N = ((1+a) t/(1-t))^N, N = (D-2)/2, a = 1 only, with A_0 = y's orders
0..N-1 and A_1 = sum_j b_j t^j (b_j = (1+a)^-N sum_{l<=j} (-1)^l C(N,l) y_{N+j-l}). With d_t(E_N f) = E_N D f,
D = d_t + N/(t(1-t)), band 1 solves the linearization of mobius_mp's five equations (r0_forcing.py's forms) at A_0:
  X: Om_e x - (n-1) x - q0 x - q1 X0 - q1,  q1 = U0 u + z V0 v - k U0 V0 - c0 (U0 v + u V0)
  G: g + g X0 + G0 x + (n-1) (k X0 + c0 x)
  C: h D k + g/2
  A+B: 2 (c0-1) h D u + 2 k h U0_t + 2 (c0-1) h D v + 2 (h-e) D v + 2 k h V0_t + Om_o (u + z v) - g (U0+V0) - G0 (u+v)
       + z v - (n-1) (k U0 + c0 u)
  A: -2 [h D u - c0 h D v - k h V0_t] + Om_o u - g V0 - G0 v
with (h D f)_m = [(N+m+1) f_{m+1} + ((a-1) m + N a) f_m - a (m-1) f_{m-1}]/(1+a) for m >= -1 and
((h-e) D v)_i = (N+i) v_i - (i-1) v_{i-1}, equal at band order i to F_i = -(1+a)^-N sum_{l<=min(N,i+1)} (-1)^l C(N,l)
R[N+i-l], R = R(A_0) (exact through i = N-2 for C, A+B, A and through N-1 for X, G: the E_N^2 terms start there).
Order by order as mobius_mp.horizon: c_0 and Q_0 from C and A at order -1; then per i: q1_i, X_i, G_i, c_{i+1} (C at i),
P_i (A+B at i, P = u + v), Q_{i+1} (A at i, Q = u - v). P_{N-1} needs the E_N^2 term and is not formed.

run: A_0 (orders < N of REF, ampl.py's 641-bit series) and the matrices omega D_o, omega D_e rounded to A0bits; the
forcing R and its binomial sum formed exactly (fmpz_poly) from the inputs rounded to Fbits, then rounded to B; the
recurrence in python-flint arb at B bits (midpoints: B-bit arithmetic; radii: a bound for it). --seed=1 takes b_0 (all
five fields) from REF's y_N, rounded to B, in place of the order-0 X, G and P steps and the order -1 C and A steps.
--A0bits=0 and --Fbits=0 mean unrounded (REF's 641 bits). --mutate=Na drops N a/(1+a) from h D.
cmp: per field and order, max_theta |b - b_ref| / max_theta |b_ref|; loss(j) = log10(rel(j)/2^-B), rel(j) the largest
over fields; orders where REFRUN's relative radius exceeds 1e-80 are marked untrusted. Also the forcings' difference.
refcheck: REFRUN against the exact split of REF (j <= K - N), per field, PASS iff rel <= 10^(lost_j + eps + 2) wherever
lost_j + eps <= -40 (lost_j from r0_forcing's JSON, eps its eps_ref_ge_log10). Exit 1 on FAIL.
planted: mobius_mp's 400-bit series at D 40, M 8, a 1, Q_0 = 0.3 N(0,1) (seed 1), omega 1.7, to order 2N+2; the
recurrence from its A_0 (unseeded and seeded) against its exact split, j <= N-1. PASS iff max rel <= 1e-80 in both;
under --mutate=Na the script exits 0 iff the check FAILED (rel > 1e-10).
--arith=mid (default) or ball. mid is floating point at B bits: every stored value drops its radius, and the X and P
solves are arb_mat.solve's approx (LU with partial pivoting on midpoints). ball keeps arb's radii, and there the midpoints
follow them: arb truncates a midpoint to the accuracy its radius claims, so radius growth by wrapping becomes real loss.
--solve=approx|precond|lu picks the solve (default approx under mid, precond under ball). FLINT's default takes interval LU
at prec > 10 M: 11.7 decades per order at D 1e3, M 48, 641 bits; precond, 0.88. --arith=ball reproduces either.
In cmp, a mid reference has no radius to trust: --ref2= names a run at higher precision, and an order is trusted iff the
reference differs from it by at most 1e-80 relative.
"""
import sys
import json
import math
import time
from decimal import Decimal

import numpy as np
import mpmath as mp
from flint import fmpz_poly, fmpz, arb, arb_mat, ctx

P = 1100
FIELDS = ("U", "V", "X", "c", "G")
EQS = ("X", "G", "C", "A+B", "A")
OUTF = ("U", "V", "Q", "X", "c", "G")
L10_2 = math.log10(2)


def opt(name, default=None):
    v = [x.split("=", 1)[1] for x in sys.argv if x.startswith("--" + name + "=")]
    return v[0] if v else default


def fix(s):
    """round(y 2^P) of the decimal string s, exactly"""
    num, den = Decimal(s).as_integer_ratio()
    return (2 * num * (1 << P) + den) // (2 * den)


def dyadic(x):
    """(m, e) with x = m 2^e exactly, x an mpf"""
    if x == 0:
        return 0, 0
    s, m, e, _ = x._mpf_
    return (-m if s else m), e


def mpf_fix(x):
    m, e = dyadic(x)
    assert m == 0 or e + P >= 0, ("value below 2^-P", e)
    return m << (e + P) if m else 0


def round_bits(v, b):
    """v rounded to b significant bits (integers); b = 0: unrounded"""
    v = int(v)
    if not b:
        return v
    s = abs(v).bit_length() - b
    if s <= 0:
        return v
    return ((v >> (s - 1)) + 1) >> 1 << s if v > 0 else -((((-v) >> (s - 1)) + 1) >> 1 << s)


def coeffs(p, L):
    c = [int(x) for x in p.coeffs()]
    return (c + [0] * L)[:L]


def to_arb(v, T):
    """the integer v times 2^-T, rounded to ctx.prec"""
    return +arb((fmpz(int(v)), -int(T)))


def enc(x):
    m, e = x.mid().man_exp()
    return f"{int(m)} {int(e)}"


def dec(s):
    m, e = s.split()
    return arb((fmpz(int(m)), int(e)))


LN10 = None


def lg(x):
    """log10 |x| (x an arb, its midpoint), -inf at 0"""
    global LN10
    x = abs(x.mid())
    if x == 0:
        return -math.inf
    with ctx.workprec(64):
        if LN10 is None:
            LN10 = arb(10).log()
        return float((x.log() / LN10).mid())


# ---------------------------------------------------------------- exact pieces (integers at 2^P scales)
def odmat(om, Dm, M):
    ent = [[dyadic(om * Dm[i, j]) for j in range(M)] for i in range(M)]
    E = min(e for row in ent for m, e in row if m)
    return [[m << (e - E) if m else 0 for m, e in row] for row in ent], E


def round_mat(Mt, b):
    return [[round_bits(v, b) for v in row] for row in Mt]


def residuals(Y, ODo, Eo, ODe, Ee, N, M, ks):
    """R^e[k] of mobius_mp's five equations at A_0 (orders 0..N-1 of Y; a = 1), exact; r0_forcing.py's code"""
    L = max(ks) + 1
    zp = fmpz_poly([1] + [2 * (-1) ** j for j in range(1, L)])
    h2, e2 = fmpz_poly([1, 0, -1]), fmpz_poly([1, -2, 1])  # 2h, 2e at a = 1
    TX, TAB = max(4 * P + 1, P - Ee), max(2 * P + 1, P - Eo)
    T = {"X": TX, "G": 2 * P, "C": P + 1, "A+B": TAB, "A": TAB}
    R = {e: {k: [0] * M for k in ks} for e in EQS}
    zV_all, U_all, X_all = {}, {}, {}
    n1 = 2 * N - 1
    for i in range(M):
        A0 = {nm: [Y[nm][k][i] for k in range(N)] for nm in FIELDS}
        Up, Vp, Xp, cp, Gp = (fmpz_poly(A0[nm]) for nm in FIELDS)
        dUp = fmpz_poly([(k + 1) * A0["U"][k + 1] for k in range(N - 1)])
        dVp = fmpz_poly([(k + 1) * A0["V"][k + 1] for k in range(N - 1)])
        cm1 = fmpz_poly([A0["c"][0] - (1 << P)] + A0["c"][1:])
        UU, VV, UV = Up * Up, Vp * Vp, Up * Vp
        q = (UU + zp * VV) * (1 << P) - 2 * (cp * UV)  # 2^(3P+1)
        qX = q * Xp
        GX, cX = Gp * Xp, cp * Xp
        hc1 = h2 * cm1
        hce = h2 * cp - e2 * (1 << P)
        t1 = 2 * (hc1 * dUp + hce * dVp)
        zV = zp * Vp
        GU, GV, cU = Gp * Up, Gp * Vp, cp * Up
        hw = h2 * (dUp * (1 << P) - cp * dVp)
        c_q, c_qX = coeffs(q, L), coeffs(qX, L)
        c_GX, c_cX = coeffs(GX, L), coeffs(cX, L)
        c_t1, c_zV = coeffs(t1, L), coeffs(zV, L)
        c_GU, c_GV, c_cU, c_hw = coeffs(GU, L), coeffs(GV, L), coeffs(cU, L), coeffs(hw, L)
        cc = A0["c"] + [0] * (L + 2)
        GG = A0["G"] + [0] * L
        for k in ks:
            R["X"][k][i] = (-(c_qX[k] + (c_q[k] << P))) << (TX - 4 * P - 1)
            R["G"][k][i] = (GG[k] << P) + c_GX[k] + n1 * c_cX[k]
            R["C"][k][i] = sum(hh * (k - j + 1) * cc[k + 1 - j] for j, hh in ((0, 1), (2, -1))) + GG[k]
            R["A+B"][k][i] = (c_t1[k] - 2 * (c_GU[k] + c_GV[k]) + (c_zV[k] << (P + 1))
                              - 2 * n1 * c_cU[k]) << (TAB - 2 * P - 1)
            R["A"][k][i] = (-2 * c_hw[k] - 2 * c_GV[k]) << (TAB - 2 * P - 1)
            zV_all.setdefault(k, [0] * M)[i] = c_zV[k]
            U_all.setdefault(k, [0] * M)[i] = A0["U"][k] if k < N else 0
            X_all.setdefault(k, [0] * M)[i] = A0["X"][k] if k < N else 0
    for k in ks:
        w = [U_all[k][j] + zV_all[k][j] for j in range(M)]
        for i in range(M):
            R["A+B"][k][i] += sum(ODo[i][j] * w[j] for j in range(M)) << (TAB - (P - Eo))
            if k < N:
                R["A"][k][i] += sum(ODo[i][j] * U_all[k][j] for j in range(M)) << (TAB - (P - Eo))
                lx = sum(ODe[i][j] * X_all[k][j] for j in range(M))
                R["X"][k][i] += (lx << (TX - (P - Ee))) - (n1 * X_all[k][i] << (TX - P))
    return R, T


def forcing(R, T, N, M):
    """F^e_i (i = -1..N-1, row i+1) = -2^-N sum_l (-1)^l C(N,l) R^e[N+i-l], as integers at 2^-(T_e + N)"""
    sgnC = fmpz_poly([(-1) ** l * math.comb(N, l) for l in range(N + 1)])
    F = {}
    for e in EQS:
        F[e] = [[0] * M for _ in range(N + 1)]
        for th in range(M):
            c = coeffs(sgnC * fmpz_poly([R[e][N - 1 + m][th] for m in range(N + 1)]), N + 1)
            for m in range(N + 1):
                F[e][m][th] = -c[m]
    return F, {e: T[e] + N for e in EQS}


def products(Y, N, M):
    """the A_0 series the recurrence multiplies by, exact: name -> (rows N x M, scale)"""
    zp = fmpz_poly([1] + [2 * (-1) ** j for j in range(1, N)])
    h2 = fmpz_poly([1, 0, -1])
    sc = dict(U0=P, V0=P, X0=P, c0=P, G0=P, q0=3 * P + 1, UV0=2 * P, zV0=P, cU0=2 * P, cV0=2 * P, hW0t=P + 1,
              hV0t=P + 1, W0=P)
    out = {nm: [[0] * M for _ in range(N)] for nm in sc}
    for th in range(M):
        A0 = {nm: [Y[nm][k][th] for k in range(N)] for nm in FIELDS}
        Up, Vp, Xp, cp, Gp = (fmpz_poly(A0[nm]) for nm in FIELDS)
        dUp = fmpz_poly([(k + 1) * A0["U"][k + 1] for k in range(N - 1)])
        dVp = fmpz_poly([(k + 1) * A0["V"][k + 1] for k in range(N - 1)])
        UV = Up * Vp
        polys = dict(U0=Up, V0=Vp, X0=Xp, c0=cp, G0=Gp, q0=(Up * Up + zp * Vp * Vp) * (1 << P) - 2 * (cp * UV),
                     UV0=UV, zV0=zp * Vp, cU0=cp * Up, cV0=cp * Vp, hW0t=h2 * (dUp + dVp), hV0t=h2 * dVp, W0=Up + Vp)
        for nm, p in polys.items():
            c = coeffs(p, N)
            for k in range(N):
                out[nm][k][th] = c[k]
    return out, sc


# ---------------------------------------------------------------- the recurrence in arb
def arr(rows, T):
    A = np.empty((len(rows), len(rows[0])), dtype=object)
    for k, row in enumerate(rows):
        for j, v in enumerate(row):
            A[k, j] = to_arb(v, T)
    return A


def zeros(K, M):
    A = np.empty((K, M), dtype=object)
    A[:] = arb(0)
    return A


def cv(A, B, i, lo=0, hi=None):
    """sum_{m=lo}^{hi} A[m] B[i-m], per theta"""
    hi = i if hi is None else hi
    if hi < lo:
        return zeros(1, A.shape[1])[0]
    return (A[lo:hi + 1] * B[i - hi:i - lo + 1][::-1]).sum(axis=0)


def colvec(v):
    return arb_mat([[x] for x in v])


def mv(Mat, v):
    r = Mat * colvec(v)
    return np.array([r[j, 0] for j in range(r.nrows())], dtype=object)


ARITH = opt("arith", "mid")
assert ARITH in ("mid", "ball"), ARITH
SOLVE = opt("solve", "approx" if ARITH == "mid" else "precond")
assert SOLVE in ("approx", "precond", "lu"), SOLVE


def md(x):
    """midpoint of an arb or of an array of them under --arith=mid; unchanged under ball"""
    if ARITH == "ball":
        return x
    if isinstance(x, np.ndarray):
        out = np.empty(x.shape, dtype=object)
        for ix, y in np.ndenumerate(x):
            out[ix] = y.mid()
        return out
    return x.mid()


def solve(Mat, v):
    r = Mat.solve(colvec(v), algorithm=SOLVE)
    return np.array([r[j, 0] for j in range(r.nrows())], dtype=object)


def recur(Sx, Fx, ODo, Eo, ODe, Ee, N, M, B, seed=None, mutate=""):
    """band 1 at B bits. Sx: products() as arb arrays; Fx: forcing as arb arrays (row i+1 = order i)"""
    ctx.prec = B
    a, n1 = 1, 2 * N - 1
    Sx, Fx = {e: md(A) for e, A in Sx.items()}, {e: md(A) for e, A in Fx.items()}
    U0, V0, X0, c0, G0 = (Sx[k] for k in ("U0", "V0", "X0", "c0", "G0"))
    q0, UV0, zV0, cU0, cV0 = (Sx[k] for k in ("q0", "UV0", "zV0", "cU0", "cV0"))
    hW0t, hV0t, W0 = Sx["hW0t"], Sx["hV0t"], Sx["W0"]
    z = np.empty((N + 1, M), dtype=object)
    for j in range(N + 1):
        z[j, :] = arb(1 if j == 0 else 2 * (-1) ** j)
    Do = arb_mat([[md(to_arb(v, -Eo)) for v in row] for row in ODo])
    De = [[md(to_arb(v, -Ee)) for v in row] for row in ODe]
    Xm = arb_mat([[md(De[i][j] - ((n1 + q0[0, i]) if i == j else 0)) for j in range(M)] for i in range(M)])
    Dol = [[Do[i, j] for j in range(M)] for i in range(M)]
    u, v, x, g, k = (zeros(N + 1, M) for _ in range(5))
    q1 = zeros(N + 1, M)
    HDu, HDv, HDs = (zeros(N + 2, M) for _ in range(3))  # row m+1 = order m, m >= -1
    cNa = 0 if mutate == "Na" else N * a

    def hD(f, m):
        s = (N + m + 1) * f[m + 1]
        if m >= 0:
            s = s + ((a - 1) * m + cNa) * f[m]
        if m >= 1:
            s = s - a * (m - 1) * f[m - 1]
        return md(s / (1 + a))

    def setHD(m):
        HDu[m + 1] = hD(u, m)
        HDv[m + 1] = hD(v, m)
        HDs[m + 1] = md(HDu[m + 1] + HDv[m + 1])

    def ab_res(i):
        zv = cv(z, v, i)
        r = 2 * cv(c0, HDs, i + 1, 1, i + 1) + 2 * cv(k, hW0t, i)
        r = r + 2 * ((N + i) * v[i] - ((i - 1) * v[i - 1] if i >= 1 else 0))
        r = r + mv(Do, u[i] + zv) - cv(g, W0, i) - cv(G0, u, i) - cv(G0, v, i) + zv
        return md(r - n1 * (cv(k, U0, i) + cv(c0, u, i)))

    def a_res(i):
        r = -2 * (HDu[i + 1] - cv(c0, HDv, i + 1, 0, i + 1) - cv(k, hV0t, i))
        return md(r + mv(Do, u[i]) - cv(g, V0, i) - cv(G0, v, i))

    if seed is None:
        k[0] = md(Fx["C"][0] * (1 + a) / N)
        Q = md(-Fx["A"][0] * (1 + a) / (2 * N))
        u[0], v[0] = md(Q / 2), md(-Q / 2)
    else:
        u[0], v[0], x[0], k[0], g[0] = (md(seed[f]) for f in FIELDS)  # FIELDS: U, V, X, c, G
    t0 = time.time()
    for i in range(N):
        q1[i] = md(cv(U0, u, i) + cv(zV0, v, i) - cv(UV0, k, i) - cv(cU0, v, i) - cv(cV0, u, i))
        if not (seed is not None and i == 0):
            rX = -cv(q0, x, i, 1, i) - cv(q1, X0, i) - q1[i]
            x[i] = md(solve(Xm, md(Fx["X"][i + 1] - rX)))
            rG = cv(g, X0, i, 0, i - 1) + cv(G0, x, i) + n1 * (cv(k, X0, i) + cv(c0, x, i))
            g[i] = md((Fx["G"][i + 1] - rG) / (1 + X0[0]))
        if i <= N - 2:
            rC = (((a - 1) * i + N * a) * k[i] - (a * (i - 1) * k[i - 1] if i >= 1 else 0)) / (1 + a) + g[i] / 2
            k[i + 1] = md((Fx["C"][i + 1] - rC) * (1 + a) / (N + i + 1))
            if not (seed is not None and i == 0):
                setHD(i - 1)
                rAB = ab_res(i)
                dg = [md((N + i) * (2 * c0[1, j] + 1 + a) / (1 + a) - G0[0, j] - (N - 1)) for j in range(M)]
                Lk = arb_mat([[md(Dol[r][c] + (dg[r] if r == c else 0)) for c in range(M)] for r in range(M)])
                Pi = md(solve(Lk, md(Fx["A+B"][i + 1] - rAB)))
                u[i], v[i] = md(u[i] + Pi / 2), md(v[i] + Pi / 2)
            setHD(i - 1)
            setHD(i)
            rA = a_res(i)
            Q = md((rA - Fx["A"][i + 1]) * (1 + a) / (2 * (N + i + 1)))
            u[i + 1], v[i + 1] = md(Q / 2), md(-Q / 2)
        if i % 50 == 0:
            print(f"  order {i}: {time.time() - t0:.0f} s", flush=True)
    return dict(U=u[:N - 1], V=v[:N - 1], Q=(u - v)[:N], X=x[:N], c=k[:N], G=g[:N])


# ---------------------------------------------------------------- inputs
def load_ref(refp, statep, mobdir):
    ref = np.load(refp)
    dps, K, a, D = int(ref["dps"]), int(ref["K"]), float(ref["a"]), float(ref["D"])
    n = D - 2
    N = int(round(n / 2))
    assert a == 1.0 and 2 * N == n, (a, n)
    M = ref["U"].shape[1]
    mp.mp.dps = dps
    sys.path.insert(0, "/Users/nathan/Source/choptuik-large-d/solver/factored_s")
    sys.path.insert(0, mobdir)
    from profile_s import load_state, two_pi_of
    import mobius_mp
    _, _, Dl = load_state(statep)
    om = two_pi_of("exact") / (mp.mpf(Dl) + mp.mpf("0"))
    assert mp.mp.prec == int(ref["prec"]), (mp.mp.prec, int(ref["prec"]))
    ODo, Eo = odmat(om, mobius_mp.dmat_odd_mp(M), M)
    ODe, Ee = odmat(om, mobius_mp.dmat_even_mp(M), M)
    return ref, N, M, K, D, ODo, Eo, ODe, Ee


def split_exact(Yhi, N, M, J):
    """b_j (j <= J) = 2^-N sum_{l<=j} (-1)^l C(N,l) y_{N+j-l}, Yhi[f][m] = y_{N+m} at 2^P: integers at 2^-(P+N)"""
    sgnC = fmpz_poly([(-1) ** l * math.comb(N, l) for l in range(min(N, J) + 1)])
    out = {}
    for f in FIELDS:
        out[f] = [[0] * M for _ in range(J + 1)]
        for th in range(M):
            c = coeffs(sgnC * fmpz_poly([Yhi[f][m][th] for m in range(J + 1)]), J + 1)
            for j in range(J + 1):
                out[f][j][th] = c[j]
    return out


def setup(Y, ODo, Eo, ODe, Ee, N, M, A0bits, Fbits, B):
    """round the inputs, form the forcing exactly, convert to arb at B"""
    t0 = time.time()
    Yr = {f: [[round_bits(v, A0bits) for v in row] for row in Y[f][:N]] for f in FIELDS}
    Odr, Oer = round_mat(ODo, A0bits), round_mat(ODe, A0bits)
    if Fbits == A0bits:
        Yf, Odf, Oef = Yr, Odr, Oer
    else:
        Yf = {f: [[round_bits(v, Fbits) for v in row] for row in Y[f][:N]] for f in FIELDS}
        Odf, Oef = round_mat(ODo, Fbits), round_mat(ODe, Fbits)
    R, T = residuals(Yf, Odf, Eo, Oef, Ee, N, M, list(range(N - 1, 2 * N)))
    F, TF = forcing(R, T, N, M)
    t1 = time.time()
    Sint, sc = products(Yr, N, M)
    ctx.prec = B
    Fx = {e: arr(F[e], TF[e]) for e in EQS}
    Sx = {nm: arr(Sint[nm], sc[nm]) for nm in Sint}
    print(f"inputs: A_0 and omega D at {A0bits or 'all'} bits, forcing from {Fbits or 'all'} bits: R and F exact in "
          f"{t1 - t0:.0f} s, products and conversion to {B} bits in {time.time() - t1:.0f} s", flush=True)
    return Fx, Sx, Odr, Oer


def save_run(outp, b, Fx, meta):
    d = {}
    for f, A in b.items():
        d["b_" + f] = np.array([[enc(x) for x in row] for row in A])
        d["r_" + f] = np.array([[enc(x.rad()) for x in row] for row in A])
    for e, A in Fx.items():
        d["F_" + e.replace("+", "p")] = np.array([[enc(x) for x in row] for row in A])
    np.savez(outp, meta=json.dumps(meta), **d)


def load_run(p):
    r = np.load(p)
    meta = json.loads(str(r["meta"]))
    b = {f: r["b_" + f] for f in OUTF}
    rr = {f: r["r_" + f] for f in OUTF}
    F = {e: r["F_" + e.replace("+", "p")] for e in EQS}
    return meta, b, rr, F


# ---------------------------------------------------------------- modes
def rel_rows(A, Bref):
    """per row: log10 max_theta |A - B| - log10 max_theta |B| (A, B arb arrays or encoded), at 4000 bits"""
    out = []
    with ctx.workprec(4000):
        for ra, rb in zip(A, Bref):
            xa = [dec(s) if isinstance(s, str) else s for s in ra]
            xb = [dec(s) if isinstance(s, str) else s for s in rb]
            nb = max(lg(y) for y in xb)
            nd = max(lg(p - q) for p, q in zip(xa, xb))
            out.append(nd - nb if nb > -math.inf else math.nan)
    return out


def mode_run():
    args = [x for x in sys.argv[2:] if not x.startswith("--")]
    refp, statep, mobdir = args
    B = int(opt("prec"))
    A0bits = int(opt("A0bits", str(B)))
    A0bits = 0 if A0bits >= 641 else A0bits
    Fbits = int(opt("Fbits", str(A0bits)))
    Fbits = 0 if Fbits >= 641 else Fbits
    seed = opt("seed", "0") == "1"
    mut = opt("mutate", "")
    outp = opt("out")
    assert outp and mut in ("", "Na")
    t0 = time.time()
    ref, N, M, K, D, ODo, Eo, ODe, Ee = load_ref(refp, statep, mobdir)
    Y = {f: [[fix(s) for s in ref[f][k]] for k in range(N)] for f in FIELDS}
    print(f"REF {refp}: D {D:g} N {N} M {M} K {K}; B {B}, A0bits {A0bits or 641}, Fbits {Fbits or 641}, seed {seed}, "
          f"mutate '{mut}', arith {ARITH}, solve {SOLVE}; read in {time.time() - t0:.0f} s", flush=True)
    Fx, Sx, Odr, Oer = setup(Y, ODo, Eo, ODe, Ee, N, M, A0bits, Fbits, B)
    sd = None
    if seed:
        ctx.prec = B
        sd = {f: np.array([to_arb(fix(s), P + N) for s in ref[f][N]], dtype=object) for f in FIELDS}
    t1 = time.time()
    b = recur(Sx, Fx, Odr, Eo, Oer, Ee, N, M, B, seed=sd, mutate=mut)
    tr = time.time() - t1
    meta = dict(refp=refp, statep=statep, D=D, N=N, M=M, K=K, prec=B, arith=ARITH, solve=SOLVE, A0bits=A0bits or 641, Fbits=Fbits or 641,
                seed=seed, mutate=mut, sec_recurrence=tr, sec_total=time.time() - t0)
    save_run(outp, b, Fx, meta)
    print(f"recurrence {tr:.0f} s, total {time.time() - t0:.0f} s; saved {outp}", flush=True)


def mode_cmp():
    runp, refp = [x for x in sys.argv[2:] if not x.startswith("--")]
    m1, b1, r1, F1 = load_run(runp)
    m0, b0, r0, F0 = load_run(refp)
    assert m1["N"] == m0["N"] and m1["D"] == m0["D"]
    N, B = m1["N"], m1["prec"]
    per = {f: rel_rows(b1[f], b0[f]) for f in OUTF}
    ref2 = opt("ref2")
    if m0.get("arith", "ball") == "mid":
        assert ref2, "a midpoint reference needs --ref2=, a run at higher precision, for its trust"
        m2, b2, _, _ = load_run(ref2)
        assert m2["prec"] > m0["prec"] and m2["N"] == N and m2.get("arith") == "mid", (m2["prec"], m0["prec"])
        rad = {f: rel_rows(b0[f], b2[f]) for f in OUTF}
        tname = f"reference against {ref2} <= 1e-80 relative"
    else:
        rad = {f: [] for f in OUTF}
        with ctx.workprec(4000):
            for f in OUTF:
                for rows, rr in zip(b0[f], r0[f]):
                    rad[f].append(max(lg(dec(s)) for s in rr) - max(lg(dec(s)) for s in rows))
        tname = "reference relative radius <= 1e-80"
    rel = [max(per[f][j] for f in OUTF if j < len(per[f])) for j in range(N)]
    trusted = [max(rad[f][j] for f in OUTF if j < len(rad[f])) <= -80 for j in range(N)]  # nan compares False
    loss = [r + B * L10_2 for r in rel]
    Frel = {e: rel_rows(F1[e], F0[e]) for e in EQS}
    tj = [j for j in range(N) if trusted[j]]
    jmax = max(tj, key=lambda j: loss[j]) if tj else None
    js = [j for j in tj if j >= N // 4]
    slope = float(np.polyfit(js, [loss[j] for j in js], 1)[0]) if len(js) > 2 else math.nan
    print(f"{runp} against {refp}: B {B}, A0bits {m1['A0bits']}, Fbits {m1['Fbits']}, seed {m1['seed']}; "
          f"{len(tj)} of {N} orders trusted ({tname})")
    pts = [j for j in (0, 1, 2, 5, 10, 20, 50, 100, 200, 300, 400, N - 2, N - 1) if j < N]
    print("  loss(j) = log10(rel/2^-B): " + ", ".join(f"j {j}: {loss[j]:.1f}{'' if trusted[j] else '*'}" for j in pts))
    print("  per field at those j: " + "; ".join(f + " " + ",".join(f"{per[f][j] + B * L10_2:.1f}" if j < len(per[f])
                                                                     else "-" for j in pts) for f in OUTF))
    if jmax is not None:
        print(f"  largest trusted loss {loss[jmax]:.1f} at j {jmax}; slope over j >= {N // 4}: {slope:.4f} decades per "
              f"order; reference's relative radius or error at the last order 1e{max(rad[f][N - 1] for f in ('Q', 'X', 'c', 'G')):.1f}")
    print("  forcing's difference (log10 rel) at those j: " + "; ".join(
        e + " " + ",".join(f"{Frel[e][j + 1]:.1f}" for j in pts) for e in EQS))
    out = dict(run=runp, ref=refp, ref2=ref2, B=B, meta=m1, rel=rel, loss=loss, trusted=trusted, per_field=per, rad_ref=rad,
               F_rel=Frel, jmax=jmax, max_loss=loss[jmax] if jmax is not None else None, slope=slope)
    jo = opt("json")
    if jo:
        json.dump(out, open(jo, "w"), default=float)


def mode_refcheck():
    runp, refp, r0p = [x for x in sys.argv[2:] if not x.startswith("--")]
    m0, b0, r0, _ = load_run(runp)
    ref = np.load(refp)
    N, M, K = m0["N"], m0["M"], int(ref["K"])
    J = K - N
    Yhi = {f: [[fix(s) for s in ref[f][N + m]] for m in range(J + 1)] for f in FIELDS}
    sp = split_exact(Yhi, N, M, J)
    r0j = json.load(open(r0p))
    eps = r0j["eps_ref_ge_log10"]
    ok, rows = True, []
    with ctx.workprec(4000):
        spa = {f: [[arb((fmpz(v), -(P + N))) for v in row] for row in sp[f]] for f in FIELDS}
        spa["Q"] = [[p - q for p, q in zip(ru, rv)] for ru, rv in zip(spa["U"], spa["V"])]
    lost = {f: [r0j["split"][f][j]["lost"] for j in range(len(r0j["split"][f]))] for f in FIELDS}
    lost["Q"] = [max(p, q) for p, q in zip(lost["U"], lost["V"])]
    worst = -math.inf
    for f in OUTF:
        Jf = min(J, len(b0[f]) - 1, len(lost[f]) - 1)
        rr = rel_rows(b0[f][:Jf + 1], spa[f][:Jf + 1])
        for j in range(Jf + 1):
            bar = lost[f][j] + eps
            if bar <= -40:
                good = rr[j] <= bar + 2
                ok &= good
                worst = max(worst, rr[j] - bar)
                if not good:
                    rows.append((f, j, rr[j], bar))
        print(f"  {f}: rel at j 0, 1, 10, 50, 100, 150, {Jf}: " + ", ".join(
            f"{rr[j]:.1f} (bar {lost[f][j] + eps + 2:.1f})" for j in (0, 1, 10, 50, 100, 150, Jf) if j <= Jf))
    print(f"refcheck: {runp} against the exact split of {refp} (j <= {J}): largest rel - (lost + eps) {worst:.2f}; "
          f"criterion rel <= 10^(lost + eps + 2): {'PASS' if ok else 'FAIL'}" + (f"; failures {rows[:8]}" if rows else ""))
    jo = opt("json")
    if jo:
        json.dump(dict(run=runp, ref=refp, eps=eps, worst=worst, ok=ok, fails=rows), open(jo, "w"), default=float)
    sys.exit(0 if ok else 1)


def mode_judge():
    ps = [x for x in sys.argv[2:] if not x.startswith("--")]
    cs = [json.load(open(p)) for p in ps]
    rows = []
    for p, c in zip(ps, cs):
        m = c["meta"]
        rows.append((m["prec"], m["seed"], c["max_loss"], c["jmax"], c["slope"]))
        print(f"  {p}: B {m['prec']} seed {m['seed']}: largest trusted loss {c['max_loss']:.1f} at j {c['jmax']}, "
              f"slope {c['slope']:.4f}")
    u106 = [c for c in cs if c["meta"]["prec"] == 106 and not c["meta"]["seed"]]
    unstable = any(r >= -6 for c in u106 for r, t in zip(c["rel"], c["trusted"]) if t)
    stable = len(cs) == 4 and all(c["max_loss"] <= 10 for c in cs)
    v = "STABLE" if stable else ("UNSTABLE" if unstable else "BOUNDED")
    print(f"measurement 2 verdict: {v}")
    jo = opt("json")
    if jo:
        json.dump(dict(runs=ps, rows=rows, verdict=v), open(jo, "w"), default=float)


def mode_planted():
    mobdir = [x for x in sys.argv[2:] if not x.startswith("--")][0]
    D, M, B = int(opt("D", "40")), int(opt("M", "8")), int(opt("prec", "400"))
    mut = opt("mutate", "")
    N = (D - 2) // 2
    sys.path.insert(0, mobdir)
    import mobius_mp
    mp.mp.prec = B
    om = mp.mpf("1.7")
    rng = np.random.default_rng(1)
    Q0 = np.array([mp.mpf(0.3 * rng.standard_normal()) for _ in range(M)], dtype=object)
    o = mobius_mp.make(mp.mpf(D), M, 1.0, backend="mp", ks=2 * N + 2)
    t0 = time.time()
    o.horizon(Q0, om)
    S = o.series
    print(f"planted: D {D} N {N} M {M} prec {B}, omega 1.7, Q_0 seed 1; mobius_mp series to {2 * N + 2} in "
          f"{time.time() - t0:.1f} s; mutate '{mut}', arith {ARITH}, solve {SOLVE}", flush=True)
    Y = {f: [[mpf_fix(S[f][k][th]) for th in range(M)] for k in range(2 * N + 2)] for f in FIELDS}
    ODo, Eo = odmat(om, o.Do, M)
    ODe, Ee = odmat(om, o.De, M)
    Fx, Sx, Odr, Oer = setup(Y, ODo, Eo, ODe, Ee, N, M, 0, 0, B)
    sp = split_exact({f: Y[f][N:2 * N] for f in FIELDS}, N, M, N - 1)
    ctx.prec = 4000
    spa = {f: [[arb((fmpz(v), -(P + N))) for v in row] for row in sp[f]] for f in FIELDS}
    spa["Q"] = [[p - q for p, q in zip(ru, rv)] for ru, rv in zip(spa["U"], spa["V"])]
    worst_all = -math.inf
    for sd_on in (False, True):
        ctx.prec = B
        sd = {f: np.array([to_arb(Y[f][N][th], P + N) for th in range(M)], dtype=object) for f in FIELDS} \
            if sd_on else None
        b = recur(Sx, Fx, Odr, Eo, Oer, Ee, N, M, B, seed=sd, mutate=mut)
        per = {f: rel_rows(b[f], spa[f][:len(b[f])]) for f in OUTF}
        worst = max(max(per[f]) for f in OUTF)
        worst_all = max(worst_all, worst)
        print(f"  {'seeded' if sd_on else 'unseeded'}: largest rel over fields and j <= {N - 1} 1e{worst:.1f}; per "
              f"field " + ", ".join(f"{f} 1e{max(per[f]):.1f}" for f in OUTF)
              + "; rel(j) at j 0, 1, 2, 5, 10, N-1: " + ", ".join(
                  f"{max(per[f][j] for f in OUTF if j < len(per[f])):.1f}" for j in (0, 1, 2, 5, 10, N - 1)), flush=True)
    ok = worst_all <= -80
    print(f"planted check (rel <= 1e-80, unseeded and seeded): {'PASS' if ok else 'FAIL'} (worst 1e{worst_all:.1f})")
    if mut:
        fired = worst_all > -10
        print("control --mutate=Na:", "fired (rel > 1e-10, the check FAILED, as required)" if fired else "DID NOT FIRE")
        sys.exit(0 if fired else 1)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    {"run": mode_run, "cmp": mode_cmp, "refcheck": mode_refcheck, "judge": mode_judge,
     "planted": mode_planted}[sys.argv[1]]()
