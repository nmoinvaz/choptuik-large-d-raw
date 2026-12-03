"""Independent check of DSS/FastEigenvaluesMRealKer.lean (#1135, FORMAL.md row 11): the kernel and the eigenvectors of
Lemma B2(M)'s Jacobian on the real fields. Numerical evidence (numpy, double precision).

    python3 check_b2ker.py [--mutate=gamma0|exchange|wit|witname] [--lean=DIR]      (exit 0 iff every part passes)

DIR is a checkout's lean/ folder, which holds review/MustFail1135zt.lean and zu.lean; the default is two folders above
this script.

(1) The Jacobian J of def:Mmodel's order-n part F1 at (p, -p, 1, c), from F1 itself by the complex step, with the
    fields as real cos/sin coefficients (odd: cos, sin of mu = 1, 3, ..., M; even: 1 and cos, sin of mu = 2, ..., M + 1)
    and every product taken on a grid of L angles and projected by discrete Fourier sums. At M = 1, 3, 5, 7 with random
    real c, p and x: the null spaces of J and J^2 have dimension #odd + #even = 4N + 1 (SVD, with a gap), and the null
    space has du = dp + dm = 0 and db = 0 and is spanned by the (nu, -nu, 0, 0) and (0, 0, 0, kappa).
(2) The matrix of [c .] on the real odd fields is symmetric, and its eigenvalues are those of the Hermitian matrix
    (c_{mu - nu}) of the complex coefficients, with their multiplicities.
(3) For each real eigenpair [c a] = d a, Y_u = ((d a + x a)/2, (d a - x a)/2, 0, 0) has J Y_u = lam(x, d) Y_u with
    lam(x, d) = d^2/(x(x^2 - d^2)); for each real even beta, Y_b = (-K beta/x, -K beta/x, beta, -[c beta]) with
    K beta = [[c beta] p] has J Y_b = -Y_b/x; ell(Y) = x du + 2 K db has ell(J Y) = Lambda_u ell(Y) with
    Lambda_u = (A^-1 - B^-1)[c .]/2, A = x^2 - x[c .], B = x^2 + x[c .].
(4) The 8N + 2 directions of (3) and of the kernel are a basis (condition number), J is diagonal in it with the
    eigenvalues lam(x, gamma_i), -1/x (2N + 1 times) and 0 (4N + 1 times), and numpy's eigenvalues of J are that list.
(5) Each statement of review/MustFail1135zt.lean and zu.lean is false at the point its docstring names, and the true
    statement holds there (or a hypothesis fails), with the Lean definitions transcribed on complex coefficients
    indexed by Od M and Ev M; the tested names are the files' breaks.

Mutations, each of which must fail: gamma0 (c shifted so that one gamma_i = 0: (1) and (4) must fail), exchange
((du, dv) = (x a, d a) in Y_u: (3) and (4) must fail), wit (each mutated statement judged true: (5) must fail),
witname (one witness dropped: (5) must fail).

Shared with the Lean: the truncation (odd |mu| <= M, even |mu| <= M + 1), the projection of every product, and the
definitions of Y_u, Y_b, ell, Lambda_u and lam, transcribed from the paper (Lemma B2(M)) for (3) and (4) and from the
Lean file for (5). Not shared: the linearization ((1)-(4) differentiate def:Mmodel's equations by the complex step, not
the Lean `jac`), the real cos/sin representation on a grid, numpy's SVD and eigen-decompositions, and none of the
proof (`Psi_inj`, `ker_jacR`, `eigenbasis_real`)."""
import os
import re
import sys
import time

import numpy as np

MUT = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--mutate=")), "")
assert MUT in ("", "gamma0", "exchange", "wit", "witname"), MUT
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--lean=")),
                            os.path.join(HERE, "..", "..")))
REVIEW = {s: open(os.path.join(ROOT, "review", "MustFail1135%s.lean" % s), encoding="utf-8").read() for s in ("zt", "zu")}
T0 = time.time()
fails = []


def rep(part, name, ok, info=""):
    print("  [%s] %-44s %s  %s" % (part, name, "PASS" if ok else "FAIL", info), flush=True)
    if not ok:
        fails.append((part, name))


L = 64
TH = 2 * np.pi * np.arange(L) / L


def lam(x, d):
    return d ** 2 / (x * (x ** 2 - d ** 2))


class Real:
    """Real cos/sin coefficients for odd M; synthesis G (grid values) and analysis P (projection) per parity."""

    def __init__(self, M):
        self.M, self.N = M, (M + 1) // 2
        odd = list(range(1, M + 1, 2))
        ev = list(range(2, M + 2, 2))
        self.Go = np.column_stack([np.cos(k * TH) for k in odd] + [np.sin(k * TH) for k in odd])
        self.Ge = np.column_stack([np.ones(L)] + [np.cos(k * TH) for k in ev] + [np.sin(k * TH) for k in ev])
        self.Po = np.vstack([2 * np.cos(k * TH) / L for k in odd] + [2 * np.sin(k * TH) / L for k in odd])
        self.Pe = np.vstack([np.ones(L) / L] + [2 * np.cos(k * TH) / L for k in ev] + [2 * np.sin(k * TH) / L for k in ev])
        self.no, self.ne = self.Go.shape[1], self.Ge.shape[1]
        self.n = 2 * self.no + 2 * self.ne
        self.sl = [slice(0, self.no), slice(self.no, 2 * self.no), slice(2 * self.no, 2 * self.no + self.ne),
                   slice(2 * self.no + self.ne, self.n)]

    def F1(self, Y, x):
        """def:Mmodel's terms of order n, divided by n, at n = infinity (each equation solved for its x-derivative)."""
        p, m, b, c = (G @ Y[s] for G, s in zip((self.Go, self.Go, self.Ge, self.Ge), self.sl))
        cb1 = self.Ge @ (self.Pe @ (c * (b - 1)))
        Cm = self.Po @ (c[:, None] * self.Go)
        I = np.eye(self.no)
        fp = np.linalg.solve(x ** 2 * I - x * Cm, self.Po @ (cb1 * p) + 0.5 * (self.Po @ (c * (p + m))))
        fm = np.linalg.solve(x ** 2 * I + x * Cm, -(self.Po @ (cb1 * m)) - 0.5 * (self.Po @ (c * (p + m))))
        fb = -(self.Pe @ (b * (b - 1))) / x
        fc = (self.Pe @ (c * (b - 1))) / x
        return np.concatenate([fp, fm, fb, fc])

    def jac(self, Y0, x, h=1e-30):
        J = np.empty((self.n, self.n))
        for k in range(self.n):
            e = np.zeros(self.n, complex)
            e[k] = 1j * h
            J[:, k] = self.F1(Y0 + e, x).imag / h
        return J

    def Cm(self, cc):
        return self.Po @ ((self.Ge @ cc)[:, None] * self.Go)

    def toeplitz(self, cc):
        ck = np.fft.fft(self.Ge @ cc) / L
        od = list(range(-self.M, self.M + 1, 2))
        return np.array([[ck[(i - j) % L] for j in od] for i in od])

    def K(self, cc, pp, beta):
        cb = self.Ge @ (self.Pe @ ((self.Ge @ cc) * (self.Ge @ beta)))
        return self.Po @ (cb * (self.Go @ pp))

    def Mee(self, cc, beta):
        return self.Pe @ ((self.Ge @ cc) * (self.Ge @ beta))


def nullity(A, rel=1e-9):
    s = np.linalg.svd(A, compute_uv=False)
    k = int(np.sum(s < rel * s[0]))
    gap = s[len(s) - k - 1] / s[0] if k < len(s) else 0.0
    return k, gap


def draw(R, rng):
    """Random real c near 1, p and x with x^2 at least 0.05 from every gamma_i^2 and every |gamma_i| > 0.05."""
    while True:
        cc = np.zeros(R.ne)
        cc[0] = 1.0
        cc[1:] = rng.normal(0, 0.25 / np.sqrt(R.ne), R.ne - 1)
        if MUT == "gamma0":
            g = np.linalg.eigvalsh(R.toeplitz(cc))
            cc[0] -= g[0]
        g = np.linalg.eigvalsh(R.toeplitz(cc))
        pp = rng.normal(0, 1, R.no)
        x = rng.uniform(0.2, 3.0)
        if np.min(np.abs(x ** 2 - g ** 2)) > 0.05 and (MUT == "gamma0" or np.min(np.abs(g)) > 0.05):
            return cc, pp, x, g


# ---------------------------------------------------------------- parts 1-4
rng = np.random.default_rng(1135)
for M in (1, 3, 5, 7):
    R = Real(M)
    N = R.N
    for t in range(3):
        cc, pp, x, g = draw(R, rng)
        tag = "M=%d #%d" % (M, t)
        Y0 = np.concatenate([pp, -pp, np.eye(R.ne)[0], cc]).astype(complex)
        J = R.jac(Y0, x)
        sc = np.max(np.abs(J))
        # part 1
        k1, gap1 = nullity(J)
        k2, gap2 = nullity(J @ J)
        U, s, Vh = np.linalg.svd(J)
        Z = Vh[R.n - k1:].T
        du = np.max(np.abs(Z[R.sl[0]] + Z[R.sl[1]])) if k1 else 0.0
        db = np.max(np.abs(Z[R.sl[2]])) if k1 else 0.0
        Kd = np.zeros((R.n, R.no + R.ne))
        Kd[R.sl[0], :R.no] = np.eye(R.no)
        Kd[R.sl[1], :R.no] = -np.eye(R.no)
        Kd[R.sl[3], R.no:] = np.eye(R.ne)
        span = np.linalg.matrix_rank(np.hstack([Z, Kd]), tol=1e-8) == 4 * N + 1 == k1
        rep(1, tag + " null(J), null(J^2) = 4N+1",
            k1 == 4 * N + 1 and k2 == 4 * N + 1 and gap1 > 1e-6 and gap2 > 1e-6 and du < 1e-9 and db < 1e-9 and span,
            "null %d, %d (4N+1 = %d), gaps %.1e, %.1e; |du| %.1e, |db| %.1e; spanned by the (nu,-nu,0,kappa): %s"
            % (k1, k2, 4 * N + 1, gap1, gap2, du, db, span))
        # part 2
        Cm = R.Cm(cc)
        sym = np.max(np.abs(Cm - Cm.T))
        d, A = np.linalg.eigh(Cm)
        gT = np.linalg.eigvalsh(R.toeplitz(cc))
        rep(2, tag + " [c .] symmetric, eigenvalues = gamma", sym < 1e-13 and np.max(np.abs(d - gT)) < 1e-12,
            "|C - C^T| %.1e; |d - gamma| %.1e" % (sym, np.max(np.abs(d - gT))))
        # part 3
        dirs, vals = [], []
        e3 = 0.0
        for j in range(R.no):
            a = A[:, j]
            u, v = (x * a, d[j] * a) if MUT == "exchange" else (d[j] * a, x * a)
            Y = np.concatenate([(u + v) / 2, (u - v) / 2, np.zeros(R.ne), np.zeros(R.ne)])
            e3 = max(e3, np.max(np.abs(J @ Y - lam(x, d[j]) * Y)) / sc)
            dirs.append(Y)
            vals.append(lam(x, d[j]))
        for k in range(R.ne):
            beta = np.eye(R.ne)[k]
            Kb = R.K(cc, pp, beta)
            Y = np.concatenate([-Kb / x, -Kb / x, beta, -R.Mee(cc, beta)])
            e3 = max(e3, np.max(np.abs(J @ Y + Y / x)) / sc)
            dirs.append(Y)
            vals.append(-1 / x)
        I = np.eye(R.no)
        Lu = 0.5 * (np.linalg.inv(x ** 2 * I - x * Cm) - np.linalg.inv(x ** 2 * I + x * Cm)) @ Cm

        def ell(Y):
            return x * (Y[R.sl[0]] + Y[R.sl[1]]) + 2 * R.K(cc, pp, Y[R.sl[2]])

        el = 0.0
        for _ in range(4):
            Y = rng.normal(0, 1, R.n)
            el = max(el, np.max(np.abs(ell(J @ Y) - Lu @ ell(Y))) / (sc * np.max(np.abs(ell(Y)))))
        lu = np.max(np.abs(np.sort(np.linalg.eigvals(Lu).real) - np.sort(lam(x, gT))))
        rep(3, tag + " J Y_u = lam Y_u, J Y_b = -Y_b/x, ell", e3 < 1e-11 and el < 1e-11 and lu < 1e-9 * sc,
            "eigen-equations %.1e; ell %.1e; eig Lambda_u - lam(gamma) %.1e" % (e3, el, lu))
        # part 4
        V = np.column_stack(dirs + [Kd[:, i] for i in range(Kd.shape[1])])
        vals += [0.0] * (R.no + R.ne)
        cond = np.linalg.cond(V)
        D = np.linalg.solve(V, J @ V)
        off = np.max(np.abs(D - np.diag(np.diag(D)))) / sc
        dg = np.max(np.abs(np.diag(D) - np.array(vals))) / sc
        ev = np.linalg.eigvals(J)
        lst = np.array(sorted(list(lam(x, gT)) + [-1 / x] * R.ne + [0.0] * (R.no + R.ne)))
        evs = np.sort_complex(ev)
        mis = np.max(np.abs(evs.real - lst)) / sc + np.max(np.abs(evs.imag)) / sc
        rep(4, tag + " basis, J diagonal, eig(J) = list", cond < 1e10 and off < 1e-9 and dg < 1e-9 and mis < 1e-7,
            "cond %.1e; off-diagonal %.1e; diagonal %.1e; eig(J) - list %.1e (scale %.2g)" % (cond, off, dg, mis, sc))

# ---------------------------------------------------------------- part 5
print("part 5: the mutated statements at their points", flush=True)
Wt_ = {}


def Wt(name, true_ok, mut_false, info=""):
    """true_ok: the true statement holds at the point (or its hypotheses fail); mut_false: the mutated one fails."""
    if MUT == "witname" and name == "meo1":
        return
    if MUT == "wit":
        mut_false = not true_ok
    Wt_[name] = bool(true_ok) and bool(mut_false)
    rep(5, name, Wt_[name], info)


class Cx:
    """The Lean definitions on complex coefficients a_k, k in Od M (odd, |k| <= M), and c_k, k in Ev M (even,
    |k| <= M + 1): Meo c a = [c a] on Od M, Mee c b = [c b] on Ev M."""

    def __init__(self, M):
        self.M = M
        self.od = [k for k in range(-M, M + 1) if k % 2]
        self.ev = [k for k in range(-M - 1, M + 2) if k % 2 == 0]

    def vo(self, d):
        return np.array([d.get(k, 0) for k in self.od], complex)

    def we(self, d):
        return np.array([d.get(k, 0) for k in self.ev], complex)

    def conv(self, c, a, src, dst):
        cd = dict(zip(self.ev, c))
        return np.array([sum(cd.get(k - j, 0) * aj for j, aj in zip(src, a)) for k in dst])

    def meo(self, c, a):
        return self.conv(c, a, self.od, self.od)

    def mee(self, c, b):
        return self.conv(c, b, self.ev, self.ev)

    def cmat(self, c):
        return np.column_stack([self.meo(c, e) for e in np.eye(len(self.od))])

    def gam(self, c):
        cd = dict(zip(self.ev, c))
        return np.linalg.eigvalsh(np.array([[cd.get(i - j, 0) for j in self.od] for i in self.od]))

    def K(self, c, p, b):
        return self.meo(self.mee(c, b), p)

    def jac(self, x, p, c, Y):
        dp, dm, db, dc = Y
        C = self.cmat(c)
        I = np.eye(len(self.od))
        r = self.K(c, p, db)
        s = 0.5 * self.meo(c, dp + dm)
        return (np.linalg.solve(x ** 2 * I - x * C, r + s), np.linalg.solve(x ** 2 * I + x * C, r - s), -db / x,
                self.mee(c, db) / x)

    def Yu(self, x, c, a):
        Ca = self.meo(c, a)
        return (0.5 * (Ca + x * a), 0.5 * (Ca - x * a), self.we({}), self.we({}))

    def Yb(self, x, p, c, b):
        Kb = self.K(c, p, b)
        return (-Kb / x, -Kb / x, b, -self.mee(c, b))

    def lamU(self, x, c):
        C = self.cmat(c)
        I = np.eye(len(self.od))
        return 0.5 * (np.linalg.inv(x ** 2 * I - x * C) - np.linalg.inv(x ** 2 * I + x * C)) @ C

    def cj(self, v, idx):
        dd = dict(zip(idx, v))
        return np.array([np.conj(dd[-k]) for k in idx])

    def real(self, v, idx):
        return np.allclose(self.cj(v, idx), v, atol=1e-13, rtol=0)

    def realY(self, Y):
        return all(self.real(v, i) for v, i in zip(Y, (self.od, self.od, self.ev, self.ev)))

    def cos_sin(self):
        """The real basis of realY: cos, sin of each harmonic in each field, as complex coefficient vectors."""
        cols = []
        for f, idx in ((0, self.od), (1, self.od), (2, self.ev), (3, self.ev)):
            for k in idx:
                if k >= 0:
                    for kind in ("c", "s") if k else ("c",):
                        dd = {k: 0.5, -k: 0.5} if kind == "c" else {k: -0.5j, -k: 0.5j}
                        if k == 0:
                            dd = {0: 1}
                        parts = [self.vo({}), self.vo({}), self.we({}), self.we({})]
                        parts[f] = (self.vo if f < 2 else self.we)(dd)
                        cols.append(np.concatenate(parts))
        return np.column_stack(cols)

    def JR(self, x, p, c):
        """The matrix of jacR in the cos/sin basis; its imaginary part is checked to vanish."""
        Bm = self.cos_sin()
        no, ne = len(self.od), len(self.ev)

        def unpack(v):
            return v[:no], v[no:2 * no], v[2 * no:2 * no + ne], v[2 * no + ne:]

        JB = np.column_stack([np.concatenate(self.jac(x, p, c, unpack(Bm[:, i]))) for i in range(Bm.shape[1])])
        Jr = np.linalg.solve(Bm, JB)
        assert np.max(np.abs(Jr.imag)) < 1e-12
        return Jr.real


def eq(u, v):
    return all(np.allclose(a, b, atol=1e-12, rtol=0) for a, b in zip(u, v))


def realdim(idx):
    """Real dimension of {a : a_{-k} = conj a_k} on C^idx, as the nullity of the real-linear map a -> cj a - a."""
    n = len(idx)
    pos = {k: i for i, k in enumerate(idx)}
    Rm = np.zeros((2 * n, 2 * n))
    for i, k in enumerate(idx):
        j = pos[-k]
        Rm[i, j], Rm[n + i, n + j] = 1, -1
    return 2 * n - np.linalg.matrix_rank(Rm - np.eye(2 * n))


X1 = Cx(1)
one = X1.we({0: 1})
cos1 = X1.vo({1: 1, -1: 1})
sin1 = X1.vo({1: -0.5j, -1: 0.5j})
c2 = X1.we({0: 1, 2: 1, -2: 1})
Z1o, Z1e = X1.vo({}), X1.we({})
# zt
a = b = np.array([1 + 0j])
ir, ic = float(np.dot(a.real, b.real) + np.dot(a.imag, b.imag)), np.vdot(a, b)
Wt("inner_re", ir == ic.real, ir != ic.imag, "%g against %g" % (ir, ic.imag))
Ca = X1.meo(one, cos1)
Wt("meo_mem", X1.real(Ca, X1.od), not X1.real(1j * Ca, X1.od), "i[c a] = %s" % (1j * Ca))
Wt("CR_apply", True, not np.allclose(Ca, Ca + cos1), "%s against %s" % (Ca, Ca + cos1))
s1, s2 = np.vdot(X1.meo(one, cos1), cos1).real, np.vdot(cos1, X1.meo(one, cos1)).real
Wt("CR_sym", abs(s1 - s2) < 1e-14, abs(s1 + s2) > 1, "%g against %g" % (s1, -s2))
Wt("finrank_VR", realdim(X1.od) == len(X1.od), realdim(X1.od) != len(X1.ev), "%d against %d" % (realdim(X1.od), len(X1.ev)))
g1 = X1.gam(one)
Wt("eig_real", np.allclose(np.linalg.eigvalsh(X1.cmat(one)), g1), not np.allclose(np.poly(g1), np.poly(-g1)),
   "gamma %s; (X - 1)^2 against (X + 1)^2" % g1)
x = 2.0
Y = (cos1, -cos1, Z1e, Z1e)
JY = X1.jac(x, Z1o, one, Y)
hyp = x != 0 and np.all(np.abs(x ** 2 - g1 ** 2) > 0) and np.all(g1 != 0)
ker = eq(JY, (Z1o, Z1o, Z1e, Z1e))
Wt("kernel_real", hyp and ker == (np.allclose(Y[0] + Y[1], 0) and np.allclose(Y[2], 0)),
   hyp and ker and not np.allclose(Y[0] - Y[1], 0), "J Y = 0: %s; dp - dm = %s" % (ker, Y[0] - Y[1]))
Wt("finrank_WR", realdim(X1.ev) == len(X1.ev), realdim(X1.ev) != len(X1.od), "%d against %d" % (realdim(X1.ev), len(X1.od)))
Wt("cj_c", np.allclose(X1.cj(one, X1.ev), one), not np.allclose(X1.cj(one, X1.ev), -one), "cj c = %s" % X1.cj(one, X1.ev))
Wt("cj_p", np.allclose(X1.cj(cos1, X1.od), cos1), not np.allclose(X1.cj(cos1, X1.od), -cos1),
   "cj p = %s" % X1.cj(cos1, X1.od))
Wt("Yu_mem", X1.realY(X1.Yu(1.0, one, cos1)), not X1.realY(X1.Yu(1j, one, cos1)), "dp at ix: %s" % X1.Yu(1j, one, cos1)[0])
Wt("Yb_mem", X1.realY(X1.Yb(1.0, cos1, one, one)), not X1.realY(X1.Yb(1j, cos1, one, one)),
   "dp at ix: %s" % X1.Yb(1j, cos1, one, one)[0])
Wt("K_mem", X1.realY((Z1o, Z1o, Z1e, one)), not X1.realY((Z1o, Z1o, Z1e, 1j * one)), "kappa i")


def psi(Xc, x, p, c, a, b, nu, ka):
    yu, yb = Xc.Yu(x, c, a), Xc.Yb(x, p, c, b)
    return tuple(u + v + w for u, v, w in zip(yu, yb, (nu, -nu, 0 * ka, ka)))


P = psi(X1, 2.0, Z1o, one, Z1o, Z1e, cos1, Z1e)
Wt("PsiL_apply", eq(P, (cos1, -cos1, Z1e, Z1e)), not eq(P, (cos1, cos1, Z1e, Z1e)), "dm %s" % P[1])
gc2 = X1.gam(c2)
k0 = X1.meo(c2, sin1)
Wt("meo_inj", np.allclose(gc2, [0, 2]) and np.allclose(k0, 0),
   np.any(np.abs(gc2) > 1e-12) and np.allclose(k0, 0) and not np.allclose(sin1, 0),
   "gamma %s; [c sin] = %s" % (gc2, k0))
P = psi(X1, 1.0, Z1o, c2, 2 * sin1, Z1e, -sin1, Z1e)
Wt("Psi_inj", np.min(np.abs(gc2)) < 1e-12,
   np.any(np.abs(gc2) > 1e-12) and eq(P, (Z1o, Z1o, Z1e, Z1e)) and np.all(np.abs(1 - gc2 ** 2) > 0),
   "Psi((2 sin, 0), (-sin, 0)) = %s" % (P,))
# zu
x = 0.0
A0 = x ** 2 * np.eye(2) - x * X1.cmat(one)
Wt("AB_units", x == 0, x != 1 and np.all(np.abs(x ** 2 - g1 ** 2) > 0) and np.linalg.matrix_rank(A0) < 2,
   "A = %s" % A0.tolist())
x = 2.0
la = X1.lamU(x, one) @ cos1
Wt("lamU_eig", np.allclose(la, lam(x, 1.0) * cos1), not np.allclose(la, lam(2 * x, 1.0) * cos1),
   "Lambda_u a = %s; lam(4, 1) = %g" % (la, lam(4.0, 1.0)))
Bv = X1.cos_sin()[:2, :2]
CRm = np.linalg.solve(Bv, X1.cmat(one) @ Bv)
cpr = np.poly(CRm.real)
Wt("charpoly_CR", np.allclose(cpr, np.poly(g1)), not np.allclose(cpr, np.poly(-g1)), "charpoly %s" % cpr)
Wt("eig_of_vec", True, np.allclose(X1.meo(one, Z1o), 5 * Z1o) and not np.any(np.isclose(g1, 5.0)),
   "a = 0, d = 5, gamma %s" % g1)
Wt("comp_mem", X1.real(one, X1.ev), not X1.real(1j * one, X1.ev), "dc i")
Wt("lam_ofReal", lam(2.0, 1.0) == lam(2 + 0j, 1 + 0j).real, lam(2.0, 1.0) != lam(1.0, 2.0),
   "%g against %g" % (lam(2.0, 1.0), lam(1.0, 2.0)))
Yu = X1.Yu(2.0, one, cos1)
JYu = X1.jac(2.0, Z1o, one, Yu)
Wt("Yu_eig", eq(JYu, tuple(lam(2.0, 1.0) * v for v in Yu)), not eq(JYu, tuple((lam(2.0, 1.0) + 1) * v for v in Yu)),
   "J Y_u dp %s" % JYu[0])
Yb = X1.Yb(2.0, Z1o, one, one)
JYb = X1.jac(2.0, Z1o, one, Yb)
Wt("Yb_eig", eq(JYb, tuple(-v / 2 for v in Yb)), not eq(JYb, tuple(v / 2 for v in Yb)), "J Y_b db %s" % JYb[2])
P1, Pm = X1.Yu(1.0, one, cos1), X1.Yu(-1.0, one, cos1)
Wt("Psi_u", eq(psi(X1, 1.0, Z1o, one, cos1, Z1e, Z1o, Z1e), P1), not eq(P1, Pm), "dp %s against %s" % (P1[0], Pm[0]))
B1, Bm1 = X1.Yb(1.0, cos1, one, one), X1.Yb(-1.0, cos1, one, one)
Wt("Psi_b", eq(psi(X1, 1.0, cos1, one, Z1o, one, Z1o, Z1e), B1), not eq(B1, Bm1), "dp %s against %s" % (B1[0], Bm1[0]))
P = psi(X1, 1.0, Z1o, one, Z1o, Z1e, cos1, Z1e)
Wt("Psi_k", eq(P, (cos1, -cos1, Z1e, Z1e)), not eq(P, (cos1, cos1, Z1e, Z1e)), "dm %s" % P[1])
fd = 2 * (realdim(X1.od) + realdim(X1.ev))
Wt("finrank_dom", fd == 2 * (len(X1.od) + len(X1.ev)), fd != 2 * (len(X1.od) + len(X1.ev)) + 1, "%d against %d" % (fd, fd + 1))
JR2 = X1.JR(2.0, Z1o, one)
k2, _ = nullity(JR2)
Bc = X1.cos_sin()
kd = np.column_stack([np.linalg.solve(Bc, np.concatenate(v)).real for v in
                      [(e, -e, Z1e, Z1e) for e in (cos1, 2 * sin1)] + [(Z1o, Z1o, Z1e, f) for f in
                                                                     (one, X1.we({2: 1, -2: 1}), X1.we({2: -1j, -2: 1j}))]])
kr = np.linalg.norm(JR2 @ kd) < 1e-12 and np.linalg.matrix_rank(kd) == 5
nYb = np.max(np.abs(np.concatenate(JYb)))
Wt("ker_jacR", k2 == 5 and kr, nYb > 0.1, "real kernel %d, spanned by the (nu,-nu,0,kappa): %s; |J Y_b(1)| %g"
   % (k2, kr, nYb))
Wt("finrank_ker", k2 == len(X1.od) + len(X1.ev), k2 != len(X1.od) + len(X1.ev) + 1, "%d against %d" % (k2, k2 + 1))
JR3 = X1.JR(1.0, Z1o, c2)
alg, _ = nullity(np.linalg.matrix_power(JR3, JR3.shape[0]), 1e-12)
Wt("rootMult_zero", np.min(np.abs(gc2)) < 1e-12,
   np.any(np.abs(gc2) > 1e-12) and np.all(np.abs(1 - gc2 ** 2) > 0) and alg != len(X1.od) + len(X1.ev),
   "algebraic multiplicity of 0: %d against %d" % (alg, len(X1.od) + len(X1.ev)))
Wt("dirs_real", eq(JYb, tuple(-v / 2 for v in Yb)), not eq(JYb, tuple(v / 2 for v in Yb)), "as Yb_eig")
evR = np.sort(np.linalg.eigvals(JR2).real)
smin = np.linalg.svd(JR2 - 0.5 * np.eye(JR2.shape[0]), compute_uv=False)[-1]
Wt("eigenbasis_real", np.allclose(evR, sorted([-0.5] * 3 + [0.0] * 5 + [1 / 6] * 2)), smin > 0.1,
   "eig %s; smallest singular value of J - 1/2: %.3g" % (np.round(evR, 6).tolist(), smin))
Wt("univ_Od1", X1.od == [-1, 1], X1.od != [-1], "Od 1 = %s" % X1.od)
ce, am = X1.we({2: 1}), X1.vo({-1: 1})
cd, ad = dict(zip(X1.ev, ce)), dict(zip(X1.od, am))
m1 = dict(zip(X1.od, X1.meo(ce, am)))[1]
Wt("meo1", m1 == cd[2] * ad[-1] + cd[0] * ad[1], m1 != cd[-2] * ad[-1] + cd[0] * ad[1],
   "[c a]_1 = %s against %s" % (m1, cd[-2] * ad[-1] + cd[0] * ad[1]))
Wt("vo1_ext", ad[-1] != 0, ad[1] == 0 and np.any(am != 0), "a = e^{-i theta}")
mo = X1.meo(one, cos1)
Wt("meo_one", np.allclose(mo, cos1), not np.allclose(mo, 2 * cos1), "%s against %s" % (mo, 2 * cos1))

names = []
for suf in ("zt", "zu"):
    for l in REVIEW[suf].split("\n"):
        mm = re.match(r"theorem wrong_(\S+)", l)
        if mm:
            names.append(mm.group(1))
same = sorted(names) == sorted(Wt_)
rep(5, "tested names = the files' breaks", same, "%d breaks, %d witnesses; missing %s, extra %s"
    % (len(names), len(Wt_), sorted(set(names) - set(Wt_)), sorted(set(Wt_) - set(names))))
parts = sorted({p for p, _ in fails})
print("%s (%d failures; parts %s); mutate=%s; %.1f s" % ("FAIL" if fails else "PASS", len(fails), parts, MUT or "none",
                                                          time.time() - T0))
sys.exit(1 if fails else 0)
