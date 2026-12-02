"""Independent check of Lemma B2(M) for the real system (#1135 item 8; lean/DSS/FastEigenvaluesMReal.lean).

Runs no Lean. The M-harmonic model of def:Mmodel (paper/math) is written in real cos/sin unknowns on a theta grid:
products are taken pointwise and projected onto the harmonics of their result by discrete orthogonality, and the
Jacobian of F1 (the order-n terms) is taken by complex step. Parts:
  1. counts: #odd = M + 1, #even = M + 2 for odd M (M and M + 1 for even M), from the real basis and the complex sets;
  2. eigenvalues of the real Jacobian at b = 1, m = -p against lambda_u(gamma_i), -1/x and 0 with the counts 2N,
     2N + 1 and 4N + 1, gamma_i the eigenvalues of the Hermitian matrix (c_{mu-nu}) from c's Fourier coefficients;
  3. min c <= gamma_i <= max c, with min and max refined on a fine grid; constant c; the premise of control_sampled;
  4. the full right side in complex coefficients (FFT products, d/dtheta = i mu) maps real fields to real fields;
     F1 = rhs(n = 1) - rhs(n = 0); the complex F1 equals the real one;
  5. the 33 MustFail statements of review/MustFail1135zg.lean are false at their docstrings' points.
Mutations (each must fail): --mutate=trunc (even harmonics |mu| <= M - 1; parts 1, 2), noi (d/dtheta = mu, no i;
part 4), sign (lambda_u with the wrong sign; part 2), wit (each mutated statement judged by its true statement's test;
part 5, all 33)."""
import argparse
import sys

import mpmath as mp
import numpy as np
from scipy.optimize import linear_sum_assignment, minimize_scalar

ap = argparse.ArgumentParser()
ap.add_argument("--mutate", default="", choices=["", "trunc", "noi", "sign", "wit"])
MUT = ap.parse_args().mutate
TOL = 1e-12
mp.mp.dps = 30
fails = []


def harm(M, plain=False):
    """Odd |mu| <= M for p, m and even |mu| <= M + 1 for b, c (M - 1 under --mutate=trunc unless plain)."""
    E = M - 1 if (MUT == "trunc" and not plain) else M + 1
    return [k for k in range(-M, M + 1) if k % 2], [k for k in range(-E, E + 1) if k % 2 == 0]


def rbasis(ks):
    """Real basis of the fields with the harmonics ks: 1 if 0 is in ks, cos k, sin k for each k > 0."""
    out = []
    for k in sorted({abs(k) for k in ks}):
        out += [(k, "c")] if k == 0 else [(k, "c"), (k, "s")]
    return out


def grid(M):
    K = 16 * (M + 2)
    return 2 * np.pi * np.arange(K) / K


def rfield(v, bas, th):
    return sum(v[i] * (np.cos(k * th) if t == "c" else np.sin(k * th)) for i, (k, t) in enumerate(bas))


def rproj(f, bas, th):
    return np.array([np.mean(f) if k == 0 else 2 * np.mean(f * (np.cos(k * th) if t == "c" else np.sin(k * th)))
                     for k, t in bas])


def F1_real(M, x, Y, plain=False):
    """F1 of def:Mmodel: (A^{-1}([[c(b-1)]p] + [c(p+m)]/2), B^{-1}(-[[c(b-1)]m] - [c(p+m)]/2), -[b(b-1)]/x,
    [c(b-1)]/x), A = x^2 - x[c .], B = x^2 + x[c .], in real cos/sin coefficients."""
    od, ev = harm(M, plain)
    bo, be, th = rbasis(od), rbasis(ev), grid(M)
    no, ne = len(bo), len(be)
    P, Mf = rfield(Y[:no], bo, th), rfield(Y[no:2 * no], bo, th)
    B, C = rfield(Y[2 * no:2 * no + ne], be, th), rfield(Y[2 * no + ne:], be, th)
    cb = rfield(rproj(C * (B - 1), be, th), be, th)
    Cm = np.array([rproj(C * rfield(e, bo, th), bo, th) for e in np.eye(no)]).T
    u = rproj(C * (P + Mf), bo, th)
    Fp = np.linalg.solve(x ** 2 * np.eye(no) - x * Cm, rproj(cb * P, bo, th) + u / 2)
    Fm = np.linalg.solve(x ** 2 * np.eye(no) + x * Cm, -rproj(cb * Mf, bo, th) - u / 2)
    return np.concatenate([Fp, Fm, -rproj(B * (B - 1), be, th) / x, rproj(C * (B - 1), be, th) / x])


def jac_real(M, x, Y0, plain=False):
    h = 1e-30
    return np.array([np.imag(F1_real(M, x, Y0 + 1j * h * e, plain)) / h for e in np.eye(len(Y0))]).T


def Y0_real(M, p, c, plain=False):
    od, ev = harm(M, plain)
    one = np.array([1.0 if k == 0 else 0.0 for k, _ in rbasis(ev)])
    return np.concatenate([p, -p, one, c])


def cproj(f, ks, th):
    return np.array([np.mean(f * np.exp(-1j * k * th)) for k in ks])


def cfield(a, ks, th):
    return sum(a[i] * np.exp(1j * k * th) for i, k in enumerate(ks))


def gammas(M, C, th):
    """Eigenvalues of the Hermitian matrix (c_{mu-nu}) on the odd harmonics, c_k from the samples of c."""
    od, _ = harm(M)
    H = np.array([[np.mean(C * np.exp(-1j * (mu - nu) * th)) for nu in od] for mu in od])
    assert np.abs(H - H.conj().T).max() < TOL
    return np.linalg.eigvalsh(H)


def lam_u(x, g):
    s = -1 if MUT == "sign" else 1
    return s * g ** 2 / (x * (x ** 2 - g ** 2))


def match(ev, pred):
    """Largest |ev - pred| over the best pairing, relative to max(1, |pred|)."""
    if len(ev) != len(pred):
        return np.inf
    D = np.abs(np.subtract.outer(ev, pred)) / np.maximum(1, np.abs(pred))[None, :]
    r, c = linear_sum_assignment(D)
    return D[r, c].max()


def report(part, ok, msg):
    print("part %s: %s  %s" % (part, "pass" if ok else "FAIL", msg))
    if not ok:
        fails.append(part)


# ---- part 1: the counts --------------------------------------------------------------------------------------
bad = []
for M in range(0, 12):
    od, ev = harm(M)
    want = (M + 1, M + 2) if M % 2 else (M, M + 1)
    got = (len(rbasis(od)), len(rbasis(ev)), len(od), len(ev))
    if got != want * 2:
        bad.append((M, got, want))
    if M % 2 and 2 * (got[0] + got[1]) != 8 * (M + 1) // 2 + 2:
        bad.append((M, "dim", 2 * (got[0] + got[1])))
report(1, not bad, "M = 0..11: real basis and complex sets give (M + 1, M + 2) for odd M, (M, M + 1) for even M, "
       "and 8N + 2 real unknowns for odd M" + ("; bad: %s" % bad if bad else ""))

# ---- part 2: eigenvalues of the real Jacobian ----------------------------------------------------------------
rng = np.random.default_rng(1135)
worst, cases, sizes = 0.0, 0, []
for M in (1, 3, 5, 7):
    N = (M + 1) // 2
    od, ev = harm(M)
    bo, be, th = rbasis(od), rbasis(ev), grid(M)
    for x, amp in ((0.4, 0.3), (2.5, 0.3), (-1.9, 0.3), (3.0, 1.6)):
        while True:
            p = rng.normal(size=len(bo)) * 0.5
            c = rng.normal(size=len(be))
            c[0] = 0
            c *= amp / np.abs(c).sum()
            c[0] = 1 if amp < 1 else 0.2
            g = gammas(M, rfield(c, be, th), th)
            if np.abs(g).min() > 0.05 and np.abs(np.abs(g) - abs(x)).min() > 0.05:
                break
        J = jac_real(M, x, Y0_real(M, p, c))
        ev_ = np.linalg.eigvals(J)
        pred = np.concatenate([lam_u(x, g), np.full(2 * N + 1, -1 / x), np.zeros(4 * N + 1)])
        d = match(ev_, pred)
        worst, cases = max(worst, d), cases + 1
        sizes.append(J.shape[0])
report(2, worst < 1e-9, "%d cases (M = 1, 3, 5, 7; x = 0.4, 2.5, -1.9, 3.0): sizes %s, largest relative deviation "
       "of the eigenvalues from lambda_u(gamma_i) (2N), -1/x (2N + 1), 0 (4N + 1): %.3g (bound 1e-9)"
       % (cases, sorted(set(sizes)), worst))

# ---- part 3: min c <= gamma_i <= max c -------------------------------------------------------------------------


def cminmax(cf):
    t = np.linspace(0, 2 * np.pi, 40001)
    v = cf(t)
    dt = t[1] - t[0]
    lo = minimize_scalar(cf, bounds=(t[v.argmin()] - dt, t[v.argmin()] + dt), method="bounded",
                         options={"xatol": 1e-13}).fun
    hi = -minimize_scalar(lambda s: -cf(s), bounds=(t[v.argmax()] - dt, t[v.argmax()] + dt), method="bounded",
                          options={"xatol": 1e-13}).fun
    return min(lo, v.min()), max(hi, v.max())


margins, viol, nconst = [], [], 0
for M in (1, 3, 5, 7):
    od, ev = harm(M)
    be, th = rbasis(ev), grid(M)
    for trial in range(20):
        c = rng.normal(size=len(be)) * (0.2 + trial / 4)
        cf = lambda s, c=c: rfield(c, be, np.asarray(s))
        g = gammas(M, rfield(c, be, th), th)
        lo, hi = cminmax(cf)
        margins.append(min(g.min() - lo, hi - g.max()))
        if g.min() < lo - TOL or g.max() > hi + TOL:
            viol.append((M, trial, g.min() - lo, hi - g.max()))
    for c0 in (-0.7, 1.0, 2.3):
        c = np.zeros(len(be))
        c[0] = c0
        g = gammas(M, rfield(c, be, th), th)
        nconst += 1
        if np.abs(g - c0).max() > TOL:
            viol.append((M, "const", c0))
th1 = grid(1)
g1 = gammas(1, 2 * np.cos(2 * th1), th1)
ctrl = np.allclose(g1, [-1, 1], atol=TOL) and 2 * np.cos(0) == 2 and abs(2 * np.cos(2 * np.pi) - 2) < TOL
report(3, not viol and ctrl and min(margins) > -TOL,
       "80 random real c (M = 1, 3, 5, 7): smallest margin min(gamma_min - min c, max c - gamma_max) = %.3g; "
       "%d constant c give gamma_i = c; control_sampled's c = 2 cos 2theta at M = 1 has gamma = %s, outside "
       "[c(0), c(pi)] = [2, 2]%s" % (min(margins), nconst, np.round(g1, 12), "; bad: %s" % viol if viol else ""))

# ---- part 4: real fields to real fields, complex coefficients -------------------------------------------------


def dth(a, ks):
    return np.array([(k if MUT == "noi" else 1j * k) * a[i] for i, k in enumerate(ks)])


def cop(Cf, od, th):
    return np.array([cproj(Cf * cfield(e, od, th), od, th) for e in np.eye(len(od))]).T


def rhs_c(M, n, x, w, Y, plain=False):
    """def:Mmodel's right side (p_x, m_x, b_x, c_x) in complex coefficients."""
    od, ev = harm(M, plain)
    th = grid(M)
    no, ne = len(od), len(ev)
    p, m, b, c = Y[:no], Y[no:2 * no], Y[2 * no:2 * no + ne], Y[2 * no + ne:]
    P, Mf, B, C = cfield(p, od, th), cfield(m, od, th), cfield(b, ev, th), cfield(c, ev, th)
    cb = cfield(cproj(C * (B - 1), ev, th), ev, th)
    Cm = cop(C, od, th)
    u = cproj(C * (P + Mf), od, th)
    px = np.linalg.solve(x ** 2 * np.eye(no) - x * Cm, -w * x * dth(p, od) + (n - 1) * cproj(cb * P, od, th)
                         - cproj(C * P, od, th) + n / 2 * u)
    mx = np.linalg.solve(x ** 2 * np.eye(no) + x * Cm, -w * x * dth(m, od) - (n - 1) * cproj(cb * Mf, od, th)
                         + cproj(C * Mf, od, th) - n / 2 * u)
    pm = cfield(cproj(P * P + Mf * Mf, ev, th), ev, th)
    bx = (cproj(B * pm, ev, th) - (n - 1) * cproj(B * (B - 1), ev, th)) / x
    cx = (n - 1) * cproj(C * (B - 1), ev, th) / x
    return np.concatenate([px, mx, bx, cx])


def F1_c(M, x, Y, plain=False):
    return rhs_c(M, 1, x, 0.7, Y, plain) - rhs_c(M, 0, x, 0.7, Y, plain)


def ks_all(M, plain=False):
    od, ev = harm(M, plain)
    return od + od + ev + ev


def nonreal(a, ks):
    """max |a_{-k} - conj a_k| over the four blocks."""
    out, i = 0.0, 0
    for blk in np.split(np.arange(len(ks)), np.cumsum([len(b) for b in blocks(ks)])[:-1]):
        kk = [ks[j] for j in blk]
        d = dict(zip(kk, a[blk]))
        out = max(out, max(abs(d[-k] - np.conj(d[k])) for k in kk))
    return out


def blocks(ks):
    n = len(ks)
    no = sum(1 for k in ks if k % 2) // 2
    ne = (n - 2 * no) // 2
    return [ks[:no], ks[no:2 * no], ks[2 * no:2 * no + ne], ks[2 * no + ne:]]


def to_c(M, Yr, plain=False):
    """Complex coefficients of the real fields with real coefficients Yr."""
    od, ev = harm(M, plain)
    bo, be, th = rbasis(od), rbasis(ev), grid(M)
    no, ne = len(bo), len(be)
    parts = [(Yr[:no], bo, od), (Yr[no:2 * no], bo, od), (Yr[2 * no:2 * no + ne], be, ev), (Yr[2 * no + ne:], be, ev)]
    return np.concatenate([cproj(rfield(v, bas, th), ks, th) for v, bas, ks in parts])


worst_real, worst_lin, worst_x, nr = 0.0, 0.0, 0.0, 0
for M in (1, 3, 5, 7):
    od, ev = harm(M)
    nreal = 2 * len(rbasis(od)) + 2 * len(rbasis(ev))
    for n_, x, w in ((3.0, 0.8, 1.7), (40.0, 2.2, -0.6), (7.5, -1.4, 3.1)):
        Yr = rng.normal(size=nreal) * 0.4
        Yr[2 * len(rbasis(od))] += 1
        Yr[2 * len(rbasis(od)) + len(rbasis(ev))] += 1.5
        Y = to_c(M, Yr)
        ks = ks_all(M)
        worst_real = max(worst_real, nonreal(rhs_c(M, n_, x, w, Y), ks), nonreal(F1_c(M, x, Y), ks))
        lin = rhs_c(M, n_, x, w, Y) - (n_ * F1_c(M, x, Y) + rhs_c(M, 0, x, w, Y))
        worst_lin = max(worst_lin, np.abs(lin).max())
        F = F1_c(M, x, Y)
        worst_x = max(worst_x, np.abs(F - to_c(M, F1_real(M, x, Yr))).max() / max(1, np.abs(F).max()))
        nr += 1
report(4, worst_real < 1e-11 and worst_lin < 1e-11 and worst_x < 1e-11,
       "%d random real Y (M = 1, 3, 5, 7): rhs and F1 real to %.3g (|a_-k - conj a_k|); rhs = n F1 + rhs(n = 0) to "
       "%.3g; complex F1 = real F1 to %.3g relative to max(1, max|F1|) (bound 1e-11 each)"
       % (nr, worst_real, worst_lin, worst_x))

# ---- part 5: the MustFail statements are false at their points ------------------------------------------------


def Od(M):
    return {k for k in range(-M, M + 1) if k % 2}


def Ev(M):
    return {k for k in range(-M - 1, M + 2) if k % 2 == 0}


def e(k, t):
    return mp.exp(1j * k * t)


def close(a, b, tol=TOL):
    return np.abs(np.asarray(a, dtype=complex) - np.asarray(b, dtype=complex)).max() < tol


def cj(a, ks, th):
    """Coefficients of the conjugate field, by FFT."""
    return cproj(np.conj(cfield(a, ks, th)), ks, th)


def unit(ks, k, z=1.0):
    return np.array([z if j == k else 0 for j in ks], dtype=complex)


def isreal_field(a, ks, th):
    return np.abs(np.imag(cfield(a, ks, th))).max() < TOL


TH = 2 * np.pi * np.arange(64) / 64
H2 = mp.pi / 2
W = []
W.append(("Od_odd", {2 * k - 1 + 1 for k in range(2)} == Od(1), {2 * k - 1 for k in range(2)} == Od(1)))
W.append(("card_Od", len(Od(1)) == 3, len(Od(1)) == 2))
W.append(("Ev_odd", {2 * k - 1 for k in range(3)} == Ev(1), {2 * k - 2 for k in range(3)} == Ev(1)))
W.append(("card_Ev", len(Ev(1)) == 2, len(Ev(1)) == 3))
W.append(("card_Od_even", len(Od(0)) == 1, len(Od(0)) == 0))
W.append(("card_Ev_even", len(Ev(0)) == 0, len(Ev(0)) == 1))
I0 = mp.quad(lambda t: e(0, t), [0, 2 * mp.pi])
W.append(("integral_e", abs(I0 - mp.pi) < TOL, abs(I0 - 2 * mp.pi) < TOL))
W.append(("ee_mul", abs(e(0, H2) * e(1, H2) - e(-1, H2)) < TOL, abs(e(0, H2) * e(1, H2) - e(1, H2)) < TOL))
W.append(("star_ee", abs(mp.conj(e(1, H2)) - e(1, H2)) < TOL, abs(mp.conj(e(1, H2)) - e(-1, H2)) < TOL))
Iq = mp.quad(lambda t: 1 * abs(1) ** 2, [0, 2 * mp.pi])
W.append(("quad_eq", abs(1 - Iq) < TOL, abs(1 - Iq / (2 * mp.pi)) < TOL))
W.append(("norm_field_le", 0.0 < 0.0, 0.0 <= 0.0))
W.append(("mem_Od_neg", ((-1 in Od(1)) == (1 in Ev(1))), ((-1 in Od(1)) == (1 in Od(1)))))
a13 = {1: 1, -1: 0}
f13 = sum(a13[k] * e(k, H2) for k in a13)
W.append(("star_field", abs(mp.conj(f13) - sum(mp.conj(a13[k]) * e(k, H2) for k in a13)) < TOL,
          abs(mp.conj(f13) - sum(mp.conj(a13[-k]) * e(k, H2) for k in a13)) < TOL))
th1 = grid(1)
g14 = gammas(1, np.ones_like(th1), th1) if MUT != "trunc" else np.linalg.eigvalsh(np.eye(2))
W.append(("eig_bounds", all(gi - 1 > TOL and gi - 1 <= TOL for gi in g14),
          all(gi - 1 >= -TOL and gi - 1 <= TOL for gi in g14)))
H15 = np.array([[1.0 if abs(mu - nu) == 2 else 0.0 for nu in (-1, 1)] for mu in (-1, 1)])
g15 = np.linalg.eigvalsh(H15)
lo15, hi15 = cminmax(lambda s: 2 * np.cos(2 * np.asarray(s)))
W.append(("eig_iInf_iSup", all(lo15 <= gi + TOL and gi <= lo15 + TOL for gi in g15),
          all(lo15 <= gi + TOL and gi <= hi15 + TOL for gi in g15)))
S16 = [-1, 1]
a16 = unit(S16, 1)
c16 = cj(a16, S16, TH)
W.append(("cj_apply", close(c16[0], np.conj(a16[0])), close(c16[0], np.conj(a16[1]))))
W.append(("ext0_cj", close(c16[0], np.conj(a16[0])), close(c16[0], np.conj(a16[1]))))
a18 = unit([0], 0)
c18 = cj(a18, [0], TH)
r18 = isreal_field(a18, [0], TH)
W.append(("isReal_iff_cj", r18 == close(c18, -a18), r18 == close(c18, a18)))
Jc = np.diag([1.0, -1.0])  # conj on C = R^2
fix = 2 - np.linalg.matrix_rank(Jc - np.eye(2))
W.append(("charpoly_fix", fix == 2 * 1, fix == 1))
W.append(("span_fix", np.linalg.matrix_rank(np.array([[1.0], [0.0]])) == 2,
          np.linalg.matrix_rank(np.array([[1.0 + 0j]])) == 1))


def pl(a, b, S, T, U, th):
    return cproj(cfield(a, S, th) * cfield(b, T, th), U, th)


a21, b21 = unit([0], 0, 1j), unit([0], 0)
l21 = pl(cj(a21, [0], TH), cj(b21, [0], TH), [0], [0], [0], TH)
W.append(("prodL_cj", close(l21, pl(a21, b21, [0], [0], [0], TH)),
          close(l21, cj(pl(a21, b21, [0], [0], [0], TH), [0], TH))))


def dnum(a, ks, th, h=1e-4):
    """Coefficients of d/dtheta of the field, by central differences of the samples."""
    return cproj((cfield(a, ks, th + h) - cfield(a, ks, th - h)) / (2 * h), ks, th)


O1 = sorted(Od(1))
v22 = unit(O1, 1)
d22 = dnum(v22, O1, TH)
W.append(("Dθ_apply", close(d22[1], 1 * v22[1], 1e-6), close(d22[1], 1j * 1 * v22[1], 1e-6)))
W.append(("Dθ_cj", close(d22, cj(d22, O1, TH), 1e-6), close(dnum(cj(v22, O1, TH), O1, TH), cj(d22, O1, TH), 1e-6)))
E1 = sorted(Ev(1))
one1 = unit(E1, 0)
W.append(("cj_one", close(cj(one1, E1, TH), -one1), close(cj(one1, E1, TH), one1)))
W.append(("inverse_conj", close(np.conj(1j) / 1, 1j / 1), close(np.conj(1j) / 1, np.conj(1j / 1))))
A26 = 2.0 ** 2 * np.eye(2) - 2.0 * cop(cfield(one1, E1, TH), O1, TH)
v26 = unit(O1, 1, 1j)
l26 = cj(np.linalg.solve(A26, v26), O1, TH)
W.append(("RealProducts.invA", close(l26, np.linalg.solve(A26, v26)),
          close(l26, np.linalg.solve(A26, cj(v26, O1, TH)))))


def conjY(Y, M):
    od, ev = sorted(Od(M)), sorted(Ev(M))
    no, ne = len(od), len(ev)
    return np.concatenate([cj(Y[:no], od, TH), cj(Y[no:2 * no], od, TH), cj(Y[2 * no:2 * no + ne], ev, TH),
                           cj(Y[2 * no + ne:], ev, TH)])


def jac_c(M, x, p, c, h, t=1e-3):
    """jac at (p, -p, 1, c) applied to h: F1 is at most quadratic along h = (0, 0, b, 0), so this is exact."""
    Y0 = np.concatenate([p, -p, unit(sorted(Ev(M)), 0), c])
    return (F1_c(M, x, Y0 + t * h, True) - F1_c(M, x, Y0 - t * h, True)) / (2 * t)


p27 = unit(O1, 1, 1j) + unit(O1, -1, 1j)
pr27 = unit(O1, 1) + unit(O1, -1)
h27 = np.concatenate([np.zeros(2), np.zeros(2), one1, np.zeros(3)])
hc27 = close(cj(one1, E1, TH), one1)


def jac_claim(p):
    return close(jac_c(1, 2.0, p, one1, conjY(h27, 1)), conjY(jac_c(1, 2.0, p, one1, h27), 1), 1e-9)


W.append(("RealProducts.jac", (not (close(cj(p27, O1, TH), -p27) and hc27)) or jac_claim(p27),
          ((not (close(cj(p27, O1, TH), p27) and hc27)) or jac_claim(p27)) and jac_claim(pr27)))
Y28 = np.concatenate([np.zeros(4), np.zeros(3), unit(E1, 0, 1j)])
blk28 = [(Y28[:2], O1), (Y28[2:4], O1), (Y28[4:7], E1), (Y28[7:], E1)]
real28 = [isreal_field(a, ks, TH) for a, ks in blk28]
in28 = close(conjY(Y28, 1), Y28)
W.append(("mem_realY", in28 == all(real28[:3]), in28 == all(real28)))
J29 = jac_real(1, 2.0, Y0_real(1, np.zeros(2), np.array([1.0, 0, 0]), True), True)
e29 = np.linalg.eigvals(J29)
l29 = 1.0 ** 2 / (2.0 * (2.0 ** 2 - 1.0 ** 2))
rest29 = [-1 / 2.0] * 3 + [0.0] * 5
W.append(("lemmaB2M_real", match(e29, np.array([-l29] * 2 + rest29)) < 1e-9,
          match(e29, np.array([l29] * 2 + rest29)) < 1e-9))
dim30 = len(J29)
W.append(("lemmaB2M_real_odd", dim30 == 8 * 1 + 1 and len(Od(1)) == 2, dim30 == 8 * 1 + 2 and len(Od(1)) == 2))
I31b = mp.quad(lambda t: e(1, t) * e(1, t), [0, 2 * mp.pi]) / (2 * mp.pi)
I31t = mp.quad(lambda t: e(1, t) * e(-1, t), [0, 2 * mp.pi]) / (2 * mp.pi)
W.append(("coef_field", abs(I31b - 1) < TOL, abs(I31t - 1) < TOL))
a32 = unit([0], 0)
r32 = close(a32[0], np.conj(a32[0]))
f32 = cfield(a32, [0], TH)
W.append(("isReal_iff_field", r32 == close(np.conj(f32), -f32), r32 == close(np.conj(f32), f32)))
Y33 = np.concatenate([np.zeros(4), np.zeros(3), one1])
f33 = [cfield(a, ks, TH) for a, ks in [(Y33[:2], O1), (Y33[2:4], O1), (Y33[4:7], E1), (Y33[7:], E1)]]
in33 = close(conjY(Y33, 1), Y33)
W.append(("mem_realY_field", in33 == (all(close(np.conj(f), f) for f in f33[:3]) and close(np.conj(f33[3]), -f33[3])),
          in33 == all(close(np.conj(f), f) for f in f33)))

assert len(W) == 33 and len({w[0] for w in W}) == 33
val = {n: (t if MUT == "wit" else b) for n, b, t in W}
held = [n for n, v in val.items() if v]
true_bad = [n for n, b, t in W if not t]
report(5, not held and not true_bad,
       "33 MustFail statements: false at their points: %d; true statements that fail there: %s%s"
       % (33 - len(held), true_bad, "; statements that hold: %s" % held if held else ""))

print("FAIL: parts %s" % fails if fails else "all parts pass")
sys.exit(1 if fails else 0)
