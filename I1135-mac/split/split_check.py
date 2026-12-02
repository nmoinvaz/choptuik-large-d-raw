"""#1135, item 6: an mpmath transcription of DSS/Route3Split.lean's one-step model, against route3_cancel.py.

Runs no Lean. From this folder (lean/scratch1135/split of the worktree), with venv-314 (mpmath, sympy, python-flint):

    python3 split_check.py [--mutate=far|ok|rint|cg|wit]

  1. Model. The Lean model's dR (d3, Ss, Sd, E, R, dpsi with the inputs M3 mu p) equals route3_cancel.dr_builder's
     DR_j/K_nu (its own order-3 recursion `order3`, python-flint balls at 256 bits) at nu = 3, 4, 5, 7, each of
     mu = nu - 2, nu, nu + 2, w = w_phys and 0.3 w_phys, j = 2, 3, 4, 5, 7, 10, 17, 25, 40 (relative gap < 1e-30).
  2. Split. At the same j, split_terms (near, far, single, rintM), split_family (grouped by label, Inputs.C),
     split_index (grouped by input, Cg) and split_M3 (with Route3Interior's rint) each equal dR (< 1e-30). The value at
     j = 1 is printed, not tested.
  3. Coefficients. Cg per input equals route3_cancel.tail()'s C_lam with symbolic nu, as route3_bound.py's families()
     calls it, at the same nu, j, w (< 1e-30); the coefficients of Cg_minus and Cg_plus are 0.
  4. Tail. At odd nu = 3..11 and j0 = max(2 nu, 10) <= j <= 80, at w_phys and real p: hC (P6_route3.md 10.2's S_lam),
     hW (B6's W at j0) and the conclusion |dR| <= C_mu |p| nu / j^2 each hold (numerical evidence at these points;
     the theorem derives the conclusion from hC and hW).
  5. Witnesses. Each statement of review/MustFail1135zc.lean is false at its docstring's point.

  --mutate=far    split_terms without the far-end terms: 2 must fail
  --mutate=ok     the transcription keeps every product (ok = true): 1 must fail
  --mutate=rint   bI's interior sums from i = 4: 2 must fail
  --mutate=cg     Cg's near term grouped by the input p in place of r: 2 and 3 must fail
  --mutate=wit    the true statements in place of the mutated ones: 5 must fail

Shared with the Lean proof: the definitions of the model (Inputs, adm, F2, Ss, Sd, d3, E, R, dpsi, dR, rintM, Cg,
near, far, single, r0, r1, r2, A, cj, T, rho, M3, rint) as transcribed by hand from DSS/Route3Split.lean,
DSS/Route3Cancel.lean, DSS/Route3Interior.lean and DSS/Route3Tail.lean. Not shared: route3_cancel.py's order3 and
dr_builder (part 1, python-flint) and tail() (part 3, sympy, symbolic nu), and the S_lam of P6_route3.md 10.2 (part 4,
certified by route3_bound.py), which the Lean takes as hypotheses.
"""
import os
import re
import sys

import mpmath as mp

MUT = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--mutate=")), "")
assert MUT in ("", "far", "ok", "rint", "cg", "wit"), MUT
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(REPO, "solver", "proof"))
sys.argv = [sys.argv[0]]                                  # route3_cancel reads --mutate from argv at import
import route3_cancel as rc                                # noqa: E402
import sympy as sp                                        # noqa: E402
from flint import acb, arb, ctx                           # noqa: E402

mp.mp.dps = 60
I = mp.mpc(0, 1)
WPHYS = 2 * mp.pi / mp.mpf("1.64389375")                 # DSS.Route3Tail.ω
WSUP = mp.mpf(4729) / 10 ** 7                             # DSS.Route3Tail.Wsup
TOL = mp.mpf(10) ** -30
res = []


def rec(part, name, ok, info=""):
    res.append((part, name, bool(ok)))
    print("  [%s] %-34s %s  %s" % (part, name, "PASS" if ok else "FAIL", info))


# ---------------------------------------------------------------- Route3Tail, Route3Weights, Route3Cancel
TC = {}


def T(w, lam, n):
    key = (w, lam, n)
    if key not in TC:
        TC[key] = mp.mpc(1) if n == 0 else T(w, lam, n - 1) * a(w, lam, n - 1)
    return TC[key]


def alpha(w, lam):
    return (1 + lam * w * I) / 2


def beta(w, lam):
    return (2 + lam * w * I) / 2


def a(w, lam, m):
    return (m + alpha(w, lam)) * (m + beta(w, lam)) / (m + 1)


def cj(w, nu, j):                                         # Route3Tail.cj
    return (2 * j + 2 + nu * w * I) / (4 * (j + 1))


def rho(w, lam, nu, l):
    return T(w, lam, l) / T(w, nu, l)


def al(w, lam):                                           # Route3Cancel.al, be, A, cj, r0, r1, r2, T1
    return (1 + I * lam * w) / 2


def be(w, lam):
    return (2 + I * lam * w) / 2


def ldiv(x, y):
    """Lean's division: x / 0 = 0 (only A(lam, -1) at j = 1, which the j = 1 line prints)"""
    return mp.mpc(0) if y == 0 else x / y


def A(w, lam, x):
    return ldiv((x + al(w, lam)) * (x + be(w, lam)), x + 1)


def cjC(w, nu, J):
    return (2 * J + 2 + I * nu * w) / (4 * (J + 1))


def r0(w, nu, J):
    return ldiv(1, A(w, nu, J))


def r1(w, nu, lam, J):
    return ldiv(1, A(w, nu, J) * A(w, lam, J - 1))


def r2(w, nu, lam, J):
    return ldiv(1, A(w, nu, J) * A(w, lam, J - 1) * A(w, lam, J - 2))


def T1(w, lam):
    return al(w, lam) * be(w, lam)


def near(w, nu, lp, lq, lr, dp, dq, dr, J):
    dp, dq, dr = mp.mpc(dp), mp.mpc(dq), mp.mpc(dr)                # no Python float from integer inputs
    c = cjC(w, nu, J)
    return (-(c * (dp * dq / 8) * (2 * J - 1 + I * lr * w) * dr * r1(w, nu, lr, J))
            - dp * dq / 8 * dr * r0(w, nu, J)
            - c * (dp * dq * (T1(w, lq) + T1(w, lp)) / 16) * (2 * J - 3 + I * lr * w) * dr * r2(w, nu, lr, J)
            - dp * dq * (T1(w, lq) + T1(w, lp)) / 16 * dr * r1(w, nu, lr, J))


def far(w, nu, dp, dq, dr, J):
    dp, dq, dr = mp.mpc(dp), mp.mpc(dq), mp.mpc(dr)
    return -(dr * dp * dq) / (8 * (J + 1)) * r0(w, nu, J)


def single(w, nu, lr, kE, kP, F2, dr, J):
    F2, dr = mp.mpc(F2), mp.mpc(dr)
    if nu - lr == 0:
        return kP * (F2 / 2) * dr * (1 / (J + al(w, nu)) + 1 / (J + be(w, nu)))
    return -F2 / (I * (nu - lr) * w) * kE * dr * (A(w, lr, J) / A(w, nu, J) - 1)


# ---------------------------------------------------------------- Route3Interior: lapG, bI, rint
def lapG(u, v, m):
    return mp.fsum(u(l) * v(m - 1 - l) for l in range(m)) / (8 * m)


def bI(c, w, lr, u, v, z, j):
    lo = 4 if MUT == "rint" else 3
    s1 = mp.fsum(lapG(u, v, i) * ((2 * (j - i) + 1 + lr * w * I) * z(j - i)) for i in range(lo, j + 1))
    s2 = mp.fsum(lapG(u, v, i) * z(j + 1 - i) for i in range(lo, j + 1))
    s3 = mp.fsum(u(l) * v(j - l) for l in range(1, j)) / (8 * (j + 1)) * z(0)
    return c * s1 + s2 + s3


def lab(mu):
    return [mp.mpf(1), mp.mpf(-1), mp.mpf(mu)]


def amp(p):
    return [-I, I, mp.mpc(p)]


DEG = [0, 0, 1]


def trip(nu, mu):
    L = lab(mu)
    return [(x, y, z) for x in range(3) for y in range(3) for z in range(3)
            if L[x] + L[y] + L[z] == nu and DEG[x] + DEG[y] + DEG[z] == 1]


def rint(w, nu, mu, p, j):
    X = lambda i: (lambda l: amp(p)[i] * T(w, lab(mu)[i], l))
    s = mp.fsum(bI(cj(w, nu, j), w, lab(mu)[z], X(x), X(y), X(z), j) for x, y, z in trip(nu, mu))
    return -s / T(w, nu, j + 1)


# ---------------------------------------------------------------- Route3Split: the model
class Model:
    """Inputs (lam, d, g, ok) with target nu at w: the Lean model of Route3Split.lean."""

    def __init__(self, lam, d, g, ok, nu, w):
        self.lam, self.d, self.g, self.ok = [mp.mpf(x) for x in lam], [mp.mpc(x) for x in d], list(g), ok
        self.nu, self.w = mp.mpf(nu), mp.mpf(w)
        self.ix = range(len(lam))
        self.adm = [(p, q, r) for p in self.ix for q in self.ix for r in self.ix
                    if ok(self.g[p] + self.g[q] + self.g[r]) and self.lam[p] + self.lam[q] + self.lam[r] == self.nu]
        self.gc, self.d3c = {}, [mp.mpc(0)]

    def X(self, r, l):
        return self.d[r] * T(self.w, self.lam[r], l)

    def lap(self, p, q, m):
        if (p, q, m) not in self.gc:
            self.gc[(p, q, m)] = lapG(lambda l: self.X(p, l), lambda l: self.X(q, l), m)
        return self.gc[(p, q, m)]

    def F2(self, r):
        return mp.fsum(self.d[p] * self.d[q] / 4 for p in self.ix for q in self.ix
                       if self.ok(self.g[p] + self.g[q] + self.g[r]) and self.lam[p] + self.lam[q] == self.nu - self.lam[r])

    def Ss(self, j):
        w = self.w
        return mp.fsum(self.lap(p, q, i) * ((2 * (j - i) + 1 + self.lam[r] * w * I) * self.X(r, j - i))
                       for p, q, r in self.adm for i in range(1, j + 1))

    def Sd(self, j):
        return mp.fsum(self.lap(p, q, i) * self.X(r, j + 1 - i) for p, q, r in self.adm for i in range(1, j + 2))

    def d3(self, j):
        while len(self.d3c) <= j:
            k = len(self.d3c) - 1
            self.d3c.append(cj(self.w, self.nu, k) * ((2 * k + 1 + self.nu * self.w * I) * self.d3c[k] - self.Ss(k))
                            - self.Sd(k))
        return self.d3c[j]

    def E(self, r):
        h = self.nu - self.lam[r]
        return mp.mpc(0) if h == 0 else -self.F2(r) / (I * h * self.w)

    def R(self, j):
        TN = T(self.w, self.nu, j)
        return self.d3(j) / TN + mp.fsum(self.E(r) * self.X(r, j) / TN for r in self.ix)

    def dpsi(self, j):
        w, nu = self.w, self.nu
        return mp.fsum(self.F2(r) / 2 * self.d[r] * (1 / (j + alpha(w, nu)) + 1 / (j + beta(w, nu)))
                       for r in self.ix if self.lam[r] == nu)

    def dR(self, j):
        return self.R(j + 1) - self.R(j) + self.dpsi(j)

    def rintM(self, j):
        w, L, X = self.w, self.lam, (lambda r: (lambda l: self.X(r, l)))
        s = mp.fsum(bI(cj(w, self.nu, j), w, L[r], X(p), X(q), X(r), j) for p, q, r in self.adm)
        return -s / T(w, self.nu, j + 1)

    def single_r(self, r, J, kP=1):
        return single(self.w, self.nu, self.lam[r], 1, kP, self.F2(r), self.d[r], J)

    def Cg(self, phi, k, J, kP=1):
        w, nu, L, d = self.w, self.nu, self.lam, self.d
        s = mp.mpc(0)
        for p, q, r in self.adm:
            nr = p if MUT == "cg" else r
            if phi(nr) == k:
                s += near(w, nu, L[p], L[q], L[r], d[p], d[q], d[r], J)
            if phi(q) == k:
                s += far(w, nu, d[p], d[q], d[r], J)
            if phi(p) == k:
                s += far(w, nu, d[p], d[q], d[r], J)
        return s + mp.fsum(self.single_r(r, J, kP) for r in self.ix if phi(r) == k)

    def rho(self, lam, j):
        return rho(self.w, lam, self.nu, j)

    def split_terms(self, j):
        w, nu, L, d = self.w, self.nu, self.lam, self.d
        s = mp.mpc(0)
        for p, q, r in self.adm:
            s += near(w, nu, L[p], L[q], L[r], d[p], d[q], d[r], j) * self.rho(L[r], j)
            if MUT != "far":
                s += far(w, nu, d[p], d[q], d[r], j) * (self.rho(L[q], j) + self.rho(L[p], j))
        return s + mp.fsum(self.single_r(r, j) * self.rho(L[r], j) for r in self.ix) + self.rintM(j)

    def split_family(self, j):
        fams = sorted(set(self.lam))
        return mp.fsum(self.Cg(lambda r: self.lam[r], f, j) * self.rho(f, j) for f in fams) + self.rintM(j)

    def split_index(self, j):
        return mp.fsum(self.Cg(lambda r: r, k, j) * self.rho(self.lam[k], j) for k in self.ix) + self.rintM(j)


def okf(n):
    return True if MUT == "ok" else n == 1


def M3(mu, p, nu, w):
    return Model(lab(mu), amp(p), DEG, okf, nu, w)


def rel(x, y):
    return abs(x - y) / max(abs(y), mp.mpf(10) ** -300)


# ---------------------------------------------------------------- 1. the model against dr_builder
P0 = mp.mpc("0.7", "0.3")
JS = [2, 3, 4, 5, 7, 10, 17, 25, 40]


def dr_builder_vals(NU, sh, p, wf, js):
    ctx.prec = 256
    wv = acb(arb(wf) * 2 * arb.pi() / arb("1.64389375"))
    eps = acb(10) ** -40
    pa = acb(arb(mp.nstr(p.real, 50)), arb(mp.nstr(p.imag, 50)))
    labels = [(1, acb(0, -1), 0), (-1, acb(0, 1), 0), (NU + sh, eps * pa, 1)]
    if sh != 0:
        labels.append((NU, acb(0), 1))
    DR0, _, _ = rc.dr_builder(labels, NU, max(js) + 2, wv, 1, "")
    out = {}
    for jv in js:
        v = DR0(jv) / eps
        out[jv] = mp.mpc(mp.mpf(v.real.str(70, radius=False)), mp.mpf(v.imag.str(70, radius=False)))
    return out, mp.mpf(wv.real.str(70, radius=False))


print("1. the Lean model's dR against route3_cancel.dr_builder (relative gap, pass < 1e-30)")
for NU in (3, 4, 5, 7):
    for sh in (-2, 0, 2):
        for wf in ("1.0", "0.3"):
            ref, w = dr_builder_vals(NU, sh, P0, wf, JS)
            M = M3(NU + sh, P0, NU, w)
            g = max(rel(M.dR(jv), ref[jv]) for jv in JS)
            rec("1", "nu %d mu %+d wf %s" % (NU, NU + sh, wf), g < TOL, mp.nstr(g, 3))

# ---------------------------------------------------------------- 2. the split
print("2. split_terms, split_family, split_index, split_M3 against dR, j = 2..40 as in 1 (relative gap, pass < 1e-30)")
for NU in (3, 4, 5, 7):
    for sh in (-2, 0, 2):
        for w in (WPHYS, WPHYS * mp.mpf("0.3")):
            M = M3(NU + sh, P0, NU, w)
            mu = mp.mpf(NU + sh)
            gaps = [0, 0, 0, 0]
            for jv in JS:
                ref = M.dR(jv)
                gaps[0] = max(gaps[0], rel(M.split_terms(jv), ref))
                gaps[1] = max(gaps[1], rel(M.split_family(jv), ref))
                gaps[2] = max(gaps[2], rel(M.split_index(jv), ref))
                s3 = (M.Cg(lambda r: r, 0, jv) * M.rho(1, jv) + M.Cg(lambda r: r, 1, jv) * M.rho(-1, jv)
                      + M.Cg(lambda r: r, 2, jv) * M.rho(mu, jv) + rint(M.w, M.nu, mu, P0, jv))
                gaps[3] = max(gaps[3], rel(s3, ref))
            rec("2", "nu %d mu %+d w %s" % (NU, NU + sh, mp.nstr(w, 4)), max(gaps) < TOL,
                "terms %s family %s index %s M3 %s" % tuple(mp.nstr(x, 3) for x in gaps))
M = M3(1, P0, 3, WPHYS)
print("   j = 1 (not a criterion): dR %s, split_terms %s" % (mp.nstr(M.dR(1), 8), mp.nstr(M.split_terms(1), 8)))

# ---------------------------------------------------------------- 3. Cg against tail() with symbolic nu
print("3. Cg per input against route3_cancel.tail() with symbolic nu (relative gap, pass < 1e-30)")
psym = sp.Rational(7, 10) + sp.Rational(3, 10) * sp.I
for sh in (-2, 0, 2):
    fam = rc.tail([(1, -sp.I, 0), (-1, sp.I, 0), (rc.nu + sh, psym, 1)], rc.nu, 1, mutate="")
    keys = {0: sp.Integer(1), 1: sp.Integer(-1), 2: sp.expand(rc.nu + sh)}
    fn = {k: sp.lambdify((rc.j, rc.w, rc.nu), fam.get(v, sp.Integer(0)), "mpmath") for k, v in keys.items()}
    for NU in (3, 4, 5, 7):
        for w in (WPHYS, WPHYS * mp.mpf("0.3")):
            M = M3(NU + sh, P0, NU, w)
            g, zero = mp.mpf(0), mp.mpf(0)
            for jv in (2, 3, 5, 10, 17, 40):
                for k in range(3):
                    lean = M.Cg(lambda r: r, k, jv)
                    ref = mp.mpc(fn[k](mp.mpf(jv), M.w, M.nu))
                    if (sh, k) in ((-2, 1), (2, 0)):
                        zero = max(zero, abs(lean), abs(ref))
                    else:
                        g = max(g, rel(lean, ref))
            rec("3", "nu %d mu %+d w %s" % (NU, NU + sh, mp.nstr(w, 4)), g < TOL and zero == 0,
                "gap %s, Cg_minus/Cg_plus %s" % (mp.nstr(g, 3), mp.nstr(zero, 3)))

# ---------------------------------------------------------------- 4. hC, hW and the tail bound
print("4. hC (S_lam), hW (W at j0) and |dR| <= C_mu |p| nu / j^2 at w_phys, odd nu <= 11, j0 <= j <= 80")
SL = {-2: [(2, mp.mpf("0.56383"), 1), (0, mp.mpf("0.92291"), 2)],
      0: [(2, mp.mpf("1.1028"), 1), (1, mp.mpf("1.0454"), 2), (0, mp.mpf("0.95300"), 2)],
      2: [(2, mp.mpf("1.1776"), 1), (1, mp.mpf("2.6324"), 2)]}
CMU = {-2: mp.mpf("28.4492"), 0: mp.mpf("56.8735"), 2: mp.mpf("4766110")}
PR = mp.mpf("-0.7")


def hW(NU):
    j0 = max(2 * NU, 10)
    return NU * abs(rho(WPHYS, 1, NU, j0))


for sh in (-2, 0, 2):
    wc, wb = mp.mpf(0), mp.mpf(0)
    for NU in (3, 5, 7, 9, 11):
        M = M3(NU + sh, PR, NU, WPHYS)
        for jv in range(max(2 * NU, 10), 81):
            for k, S, dd in SL[sh]:
                wc = max(wc, abs(M.Cg(lambda r: r, k, jv)) / (S * abs(PR) * mp.mpf(NU) ** dd / jv ** 2))
            wb = max(wb, abs(M.dR(jv)) / (CMU[sh] * abs(PR) * NU / jv ** 2))
    whw = max(hW(NU) for NU in (3, 5, 7, 9, 11)) / WSUP
    rec("4", "mu = nu %+d" % sh, wc <= 1 and whw <= 1 and wb <= 1,
        "max |Cg|/hC %s, max nu|rho|/W %s, max |dR|/bound %s" % (mp.nstr(wc, 5), mp.nstr(whw, 5), mp.nstr(wb, 4)))

# ---------------------------------------------------------------- 5. witnesses
print("5. each MustFail statement is false at its docstring's point%s" % (" (mutation wit: the true ones)" if MUT == "wit" else ""))
TR = MUT == "wit"
tol = mp.mpf(10) ** -20
Z = mp.mpf(0)


def one_input(nu=0, w=0, every=True):
    """one input of label 0 with d0 = 1 and degree 0, every product kept (or none, every=False)"""
    return Model([0], [1], [0], (lambda n: True) if every else (lambda n: False), nu, w)


def differ(x, y):
    return abs(x - y) > tol


def w_al_eq():
    return differ(al(Z, Z), alpha(Z, Z) if TR else beta(Z, Z))


def w_be_eq():
    return differ(be(Z, Z), beta(Z, Z) if TR else alpha(Z, Z))


def w_A_eq():
    x = 0 if TR else 1                                    # h : x = m (true) or x = m + 1, at m = 0
    return differ(A(Z, Z, mp.mpf(x)), a(Z, Z, 0))


def w_cj_eq():
    return differ(cjC(1, 1, mp.mpf(0)), cj(1, 1, mp.mpf(0 if TR else 1)))


def w_T_zero_():
    return differ(T(Z, Z, 0), 1 if TR else 0)


def w_T_succ_():
    return differ(T(Z, Z, 1), T(Z, Z, 0) * a(Z, Z, 0 if TR else 1))


def w_T1_eq():
    return differ(T1(Z, Z), T(Z, Z, 1 if TR else 2))


u1 = lambda l: mp.mpc(1)


def w_lapG_one():
    return differ(lapG(u1, u1, 1), mp.mpf(1) / (8 if TR else 16))


def w_lapG_two():
    return differ(lapG(u1, u1, 2), mp.mpf(2) / (16 if TR else 8))


def w_lapG_succ():
    jv = 1 if TR else 0                                   # the true statement needs j >= 1
    rhs = (1 + 1 + mp.fsum(1 for l in range(1, jv))) / (8 * (jv + 1))
    return differ(lapG(u1, u1, jv + 1), rhs)


def w_split_sums():
    jv, c = 2, Z
    lhs = (c * mp.fsum(lapG(u1, u1, i) * (2 * (jv - i) + 1) for i in range(1, jv + 1))
           + mp.fsum(lapG(u1, u1, i) for i in range(1, jv + 2)))
    rhs = (bI(c, Z, Z, u1, u1, u1, jv) + mp.mpf(1) / 8 + mp.mpf(2) / 16
           + mp.mpf(2) / (8 * (jv + 1) if TR else 8 * jv))
    return differ(lhs, rhs)


def w_triple():
    jv, w, nu = 2, Z, Z
    Xf = lambda l: T(w, Z, l)
    c = cj(w, nu, jv)
    lhs = -(c * mp.fsum(lapG(Xf, Xf, i) * ((2 * (jv - i) + 1) * Xf(jv - i)) for i in range(1, jv + 1))
            + mp.fsum(lapG(Xf, Xf, i) * Xf(jv + 1 - i) for i in range(1, jv + 2))) / T(w, nu, jv + 1)
    b = bI(c, w, Z, Xf, Xf, Xf, jv) / T(w, nu, jv + 1)
    rhs = near(w, nu, Z, Z, Z, 1, 1, 1, jv) + 2 * far(w, nu, 1, 1, 1, jv) + (-b if TR else b)
    return differ(lhs, rhs)


def w_cj_mul():
    return differ(cj(Z, Z, 0) * 1, a(Z, Z, 0 if TR else 1))


def w_d3_step():
    M = one_input()
    lhs = M.d3(1) / T(Z, Z, 1) - M.d3(0) / T(Z, Z, 0)
    rhs = -(cj(Z, Z, 0) * M.Ss(0) + (1 if TR else -1) * M.Sd(0)) / T(Z, Z, 1)
    return differ(lhs, rhs)


def w_single_step():
    M, jv = one_input(), 0
    lhs = (M.E(0) * M.X(0, jv + 1) / T(Z, Z, jv + 1) - M.E(0) * M.X(0, jv) / T(Z, Z, jv)
           + M.F2(0) / 2 * M.d[0] * (1 / (jv + alpha(Z, Z)) + 1 / (jv + beta(Z, Z))))
    return differ(lhs, M.single_r(0, jv, 1 if TR else 2) * M.rho(Z, jv))


def w_sum3_comb():
    c, x, f, g, h, k = 2, 1, 1, 0, -2, 0                  # H: -(c f + g)/x = h - k/x holds
    assert -(c * f + g) / x == h - k / x
    return differ(-((c if TR else c * c) * f + g) / x, h - k / x)


def w_split_terms():
    M, jv = one_input(), 2
    return differ(M.dR(jv), M.split_terms(jv) - (0 if TR else 2) * M.rintM(jv))


def w_Cg_lam():
    M = one_input()
    return differ(M.Cg(lambda r: M.lam[r], Z, 3), M.Cg(lambda r: M.lam[r], Z, 3, kP=1 if TR else 2))


def w_sum4_comm():
    G = lambda k, p, q, r: 1 if (p == 0 and q == 1) else 0
    lhs = sum(G(0, p, q, r) for p in range(2) for q in range(2) for r in range(2))
    rhs = sum(G(0, p, q if TR else p, r) for p in range(2) for q in range(2) for r in range(2))
    return lhs != rhs


def w_regroup():
    M = one_input()
    S = [Z] if TR else []                                 # hS fails for S = [] in the true statement
    return differ(M.Cg(lambda r: M.lam[r], Z, 3), mp.fsum(M.Cg(lambda r: M.lam[r], f, 3) for f in S))


def w_split_family():
    M, jv = one_input(), 2
    S = [Z] if TR else []
    return differ(M.dR(jv), mp.fsum(M.Cg(lambda r: M.lam[r], f, jv) * M.rho(f, jv) for f in S) + M.rintM(jv))


def w_split_index():
    M, jv = M3(3, 1, 3, 1), 2
    rhs = mp.fsum(M.Cg(lambda r: r, k, jv) * M.rho(M.lam[k] if TR else M.nu, jv) for k in M.ix) + M.rintM(jv)
    return differ(M.dR(jv), rhs)


def w_adm_M3():
    M = M3(3, 1, 3, 1)
    return ((0, 1, 2) in M.adm) != ((0, 1, 2) in trip(3, 3 if TR else 5))


def w_rintM_M3():
    M = M3(3, 1, 3, 1)
    return differ(M.rintM(3), rint(1, 3, 3, 1 if TR else 2, 3))


def w_split_M3():
    M, jv = M3(3, 1, 3, 1), 2
    rhs = (M.Cg(lambda r: r, 0, jv) * M.rho(1, jv) + M.Cg(lambda r: r, 1, jv) * M.rho(-1 if TR else 1, jv)
           + M.Cg(lambda r: r, 2, jv) * M.rho(3, jv) + rint(1, 3, 3, 1, jv))
    return differ(M.dR(jv), rhs)


def w_adm_minus():
    M = M3(1, 1, 3, 1)
    return (0, 0, 2) in M.adm and (1 if TR else 0) == 0


def w_adm_plus():
    M = M3(5, 1, 3, 1)
    return (1, 1, 2) in M.adm and (0 if TR else 1) == 1


def w_F2_minus():
    return differ(M3(1, 1, 3, 1).F2(1 if TR else 0), 0)


def w_F2_plus():
    return differ(M3(5, 1, 3, 1).F2(0 if TR else 1), 0)


def w_single_F2_zero():
    return differ(single(Z, Z, Z, 1, 1, 0 if TR else 1, 1, mp.mpf(0)), 0)


def w_Cg_minus():
    return differ(M3(1, 1, 3, 1).Cg(lambda r: r, 1 if TR else 0, 10), 0)


def w_Cg_plus():
    return differ(M3(5, 1, 3, 1).Cg(lambda r: r, 0 if TR else 1, 10), 0)


def w_rho_self():
    return differ(rho(1, 3, 3, 10), 1 if TR else 0)


def w_weight_pm():
    s = 1 if TR else 2                                    # |s| = 1 (true) or |s| = 2
    return hW(3) <= WSUP and abs(rho(WPHYS, s, 3, 10)) * 9 > WSUP * 3


def tail_wit(sh):
    NU, jv, p = 3, 10, mp.mpf(-1)
    M = M3(NU + sh, p, NU, WPHYS)
    hC = all(abs(M.Cg(lambda r: r, k, jv)) <= S * abs(p) * mp.mpf(NU) ** dd / jv ** 2 for k, S, dd in SL[sh])
    return hC and hW(NU) <= WSUP and abs(M.dR(jv)) > CMU[sh] * (abs(p) if TR else p) * NU / jv ** 2


def w_tail_split_minus():
    return tail_wit(-2)


def w_tail_split_zero():
    return tail_wit(0)


def w_tail_split_plus():
    return tail_wit(2)


WIT = [(k[2:], v) for k, v in list(globals().items()) if k.startswith("w_") and callable(v)]
src = open(os.path.join(REPO, "lean", "review", "MustFail1135zc.lean"), encoding="utf-8").read()
names = [n.replace("'", "_") for n in re.findall(r"theorem wrong_(\S+)", src)]
assert sorted(names) == sorted(k for k, _ in WIT), set(names) ^ set(k for k, _ in WIT)
for k, f in WIT:
    rec("5", "wrong_" + k, f())
print("   values: nu|rho^1_10| at nu = 3 %s (W %s); 9|rho^2_10| %s against 3W %s; rintM at one input, j = 2: %s"
      % (mp.nstr(hW(3), 6), mp.nstr(WSUP, 6), mp.nstr(abs(rho(WPHYS, 2, 3, 10)) * 9, 6), mp.nstr(3 * WSUP, 6),
         mp.nstr(one_input().rintM(2), 8)))

fails = [r for r in res if not r[2]]
parts = sorted(set(r[0] for r in res))
print("summary:", ", ".join("part %s %d/%d" % (q, sum(r[2] for r in res if r[0] == q), sum(r[0] == q for r in res))
                            for q in parts), "; mutate=%s" % (MUT or "none"))
sys.exit(1 if fails else 0)
