#!/usr/bin/env python3
"""#542, instrument v2: null vectors of det M(lam) = 0 in double-double.

    python3 inst542dd.py selftest                  planted truth on synthetic matrices with a junk ladder (no kernel)
    python3 inst542dd.py run CASE OUTDIR [--stages=controls,planted,extras] [--threads=8]

Why v2. The Ruiz-scaled mode matrix S = Dr A Dc has about nine singular values below 1e-12 at every lam, falling
geometrically to about 3e-17 (the weak ladder). A float64 smallest-singular-triplet Newton (inst542.newton_null)
locks onto that ladder and cannot isolate a zero. In double-double the ladder is resolved: at a refined zero the
true singular value is below 1e-25, against the ladder's 3e-17 or more.

Per zero:
  stage A  zero of det M to about 1e-19: secant on ln det, complex step, in double-double
           (Real: hp's mode_det at lam0 + d, build and parallel LU; planted and synthetic: cdet of the exact model).
  stage B  at the f64 centre lam_c = fl(lam0 + d), the Taylor model M(lam_c + d) = M0 + d M1 + d^2 M2 (M0 in
           double-double; M1, M2 by central differences of builds at lam_c, lam_c +- 2^-18). Right and left inverse
           iteration by dd_solve on the real 2n block form of S, then Newton on d with s / t,
           s = u^H S y, t = u^H S' y, until |s / t| < 1e-27. The null vector y is that of the model's own zero.
  checks   sigma_true = |S y| / |y| (dd matvec), and the cosine of two independent inverse iterations.
  measures m1, m2, k*, r(M') as in inst542.py, with y the Ruiz-scaled null vector and x = Dc y.
"""
import json
import math
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import inst542 as I  # noqa: E402  (puts hp on sys.path)
import multidouble as md  # noqa: E402

MUT = os.environ.get("INST542_MUTATE", "")      # + ddfloat: replace the dd null vector by a float64 SVD vector; plainsecant: no global phase in stage A
NB = I.NB
SIG_OK = 1e-18       # sigma_true bound: at least 30x below the ladder's floor (3e-17)
GAP_OK = 1e-6        # 1 - |cos| of two independent inverse iterations
H = 2.0 ** -18       # central-difference step of the Taylor model


# ------------------------------------------------------------------ double-double elementwise (numpy, exact)
def two_sum(a, b):
    s = a + b
    bb = s - a
    return s, (a - (s - bb)) + (b - bb)


_SPLIT = 134217729.0


def two_prod(a, b):
    p = a * b
    ca = _SPLIT * a
    ah = ca - (ca - a)
    al = a - ah
    cb = _SPLIT * b
    bh = cb - (cb - b)
    bl = b - bh
    return p, ((ah * bh - p) + ah * bl + al * bh) + al * bl


def dd_addf(h, l, t):
    s, e = two_sum(h, t)
    e = e + l
    hi = s + e
    return hi, e - (hi - s)


def dd_add2(ah, al, bh, bl):
    s, e = two_sum(ah, bh)
    t, f = two_sum(al, bl)
    e = e + t
    hi = s + e
    lo = e - (hi - s)
    e = lo + f
    h2 = hi + e
    return h2, e - (h2 - hi)


def dd_mulf(h, l, f):
    p, e = two_prod(h, f)
    e = e + l * f
    hi = p + e
    return hi, e - (hi - p)


def cdd_scale(W, c):
    """complex dd matrix (rh, rl, ih, il) times a complex f64 scalar or broadcast array"""
    rh, rl, ih, il = W
    cr, ci = np.real(c), np.imag(c)
    a, b = dd_mulf(rh, rl, cr), dd_mulf(ih, il, ci)
    re = dd_add2(a[0], a[1], -b[0], -b[1])
    a, b = dd_mulf(rh, rl, ci), dd_mulf(ih, il, cr)
    im = dd_add2(a[0], a[1], b[0], b[1])
    return re[0], re[1], im[0], im[1]


def cdd_sub(A, B):
    r = dd_add2(A[0], A[1], -B[0], -B[1])
    i = dd_add2(A[2], A[3], -B[2], -B[3])
    return r[0], r[1], i[0], i[1]


def c128(A):
    return (A[0] + A[1]) + 1j * (A[2] + A[3])


_MCX = None


def modecount_cx():
    """the built extension; hp/modecount_cx (the crate's folder) is a namespace package on sys.path, so put build/ first"""
    global _MCX
    if _MCX is None:
        sys.path.insert(0, os.path.join(I.HP_USED, "modecount_cx", "build"))
        sys.modules.pop("modecount_cx", None)
        import modecount_cx as m
        if not hasattr(m, "cdet"):
            raise ImportError(f"modecount_cx at {getattr(m, '__path__', m)} has no cdet")
        _MCX = m
    return _MCX


def cdet(S):
    return modecount_cx().cdet(*(np.ascontiguousarray(a) for a in S))


# ------------------------------------------------------------------ the Taylor model and the dd solves
class Model:
    """S(d) = Dr (M0 + d M1 + d^2 M2) Dc, M0 in double-double (rh, rl, ih, il), M1 and M2 complex128"""

    def __init__(self, M0, M1, M2, Dr, Dc):
        sc = Dr[:, None] * Dc[None, :]
        self.S0 = tuple(a * sc for a in M0)
        self.S1 = M1 * sc
        self.S2 = None if M2 is None else M2 * sc
        self.n = M0[0].shape[0]

    def at(self, d):
        T = d * self.S1
        if self.S2 is not None:
            T = T + (d * d) * self.S2
        rh, rl = dd_addf(self.S0[0], self.S0[1], T.real)
        ih, il = dd_addf(self.S0[2], self.S0[3], T.imag)
        return rh, rl, ih, il

    def deriv(self, d):
        return self.S1 if self.S2 is None else self.S1 + (2 * d) * self.S2


def block(S, adj=False):
    rh, rl, ih, il = S
    if adj:
        Ah, Al = np.block([[rh.T, ih.T], [-ih.T, rh.T]]), np.block([[rl.T, il.T], [-il.T, rl.T]])
    else:
        Ah, Al = np.block([[rh, -ih], [ih, rh]]), np.block([[rl, -il], [il, rl]])
    return np.ascontiguousarray(Ah), np.ascontiguousarray(Al)


def invit(Ah, Al, vh, vl, iters):
    """inverse iteration by dd_solve; each iterate scaled by a power of two (exact)"""
    for _ in range(iters):
        xh, xl = md.dd_solve(Ah, Al, vh, vl)
        sc = 2.0 ** (-round(math.log2(float(np.linalg.norm(xh)))))
        vh, vl = xh * sc, xl * sc
    return vh, vl


def tocomplex(vh, n):
    return vh[:n] + 1j * vh[n:]


def null_vector(mdl, d0, rng, log, nstep=6, tol=1e-13):
    """the model's own zero near d0 and its null vector (see the module docstring)"""
    n = mdl.n
    d = complex(d0)
    t0 = time.time()
    if getattr(mdl, "exact", False) and MUT != "ddfloat":
        # the matrix was built at the secant's zero (rounded to f64, within 1e-16 of it): sigma there is t * 1e-16, far
        # below the junk ladder, so inverse iteration on that one matrix isolates the zero. No model, no Newton.
        Ah, Al = block(mdl.at(0j))
        yh, yl = invit(Ah, Al, rng.standard_normal(2 * n), np.zeros(2 * n), 4)
        rh, rl = md.dd_matvec(Ah, Al, yh, yl)
        sig = float(np.linalg.norm(rh + rl) / np.linalg.norm(yh))
        zh, zl = invit(Ah, Al, rng.standard_normal(2 * n), np.zeros(2 * n), 4)
        y, z = tocomplex(yh, n), tocomplex(zh, n)
        gap = 1.0 - abs(np.vdot(y, z)) / (np.linalg.norm(y) * np.linalg.norm(z))
        log(f"    exact: |S y|/|y| {sig:.2e}, two-start 1 - cos {gap:.1e}  ({time.time() - t0:.0f} s)")
        return dict(status="ok", d=d, y=y / np.linalg.norm(y), sigma_true=sig, gap_dev=float(gap), steps=0, hist=[])
    if MUT == "ddfloat":                        # float64 negative control: SVD of the f64 matrix at d
        S = c128(mdl.at(d))
        U, s, Vh = np.linalg.svd(S)
        y = Vh[-1].conj()
        return dict(status="ddfloat", d=d, y=y, sigma_true=float(s[-1]), gap_dev=float("nan"), steps=0, hist=[])
    Ah, Al = block(mdl.at(d))
    yh, yl = invit(Ah, Al, rng.standard_normal(2 * n), np.zeros(2 * n), 3)
    Bh, Bl = block(mdl.at(d), adj=True)
    uh, ul = invit(Bh, Bl, rng.standard_normal(2 * n), np.zeros(2 * n), 3)
    hist = []
    status = "max_steps"
    for k in range(nstep):
        Ah, Al = block(mdl.at(d))
        rh, rl = md.dd_matvec(Ah, Al, yh, yl)
        y, u = tocomplex(yh, n), tocomplex(uh, n)
        r = tocomplex(rh + rl, n)
        ny, nu = np.linalg.norm(y), np.linalg.norm(u)
        s = np.vdot(u, r) / (ny * nu)
        t = np.vdot(u, mdl.deriv(d) @ y) / (ny * nu)
        step = -s / t
        hist.append(dict(k=k, d=[d.real, d.imag], s=[s.real, s.imag], t=[t.real, t.imag], sig=float(np.linalg.norm(r) / ny)))
        log(f"    newton {k}: |S y|/|y| {np.linalg.norm(r) / ny:.2e}  |s/t| {abs(step):.2e}  ({time.time() - t0:.0f} s)")
        d = d + step
        if abs(step) < tol:
            status = "ok"
            break
        Ah, Al = block(mdl.at(d))
        yh, yl = invit(Ah, Al, yh, yl, 1)
        Bh, Bl = block(mdl.at(d), adj=True)
        uh, ul = invit(Bh, Bl, uh, ul, 1)
    Ah, Al = block(mdl.at(d))
    yh, yl = invit(Ah, Al, yh, yl, 2)
    rh, rl = md.dd_matvec(Ah, Al, yh, yl)
    sig = float(np.linalg.norm(rh + rl) / np.linalg.norm(yh))
    zh, zl = invit(Ah, Al, rng.standard_normal(2 * n), np.zeros(2 * n), 3)
    y, z = tocomplex(yh, n), tocomplex(zh, n)
    gap = 1.0 - abs(np.vdot(y, z)) / (np.linalg.norm(y) * np.linalg.norm(z))
    y = y / np.linalg.norm(y)
    return dict(status=status, d=d, y=y, sigma_true=sig, gap_dev=float(gap), steps=len(hist), hist=hist)


# ------------------------------------------------------------------ stage A: the secant on ln det
def secant(evalLa, step, log, tol=1e-9, maxit=16, dmax=0.3, stall=3):
    """complex secant on F(d) = det(d) / det(0), from d0 = 0 and d1 = step. Returns the evaluated d of smallest ln|det|:
    the zero to the matrix's own noise. Stops on a step below tol * |d| ('ok'), on `stall` iterations that do not lower
    the best ln|det| by 0.5 ('floor'), or at maxit."""
    t0 = time.time()
    L0, a0 = evalLa(0j)
    d0, F0 = 0j, 1 + 0j
    d1 = complex(step)
    L1, a1 = evalLa(d1)
    F1 = np.exp(L1 - L0 + 1j * (a1 - a0))
    hist = [dict(d=[0.0, 0.0], L=L0, a=a0), dict(d=[d1.real, d1.imag], L=L1, a=a1)]
    status, bad, best = "max_iter", 0, min(L0, L1)
    for it in range(maxit):
        if F1 == F0:
            status = "flat"
            break
        d2 = d1 - F1 * (d1 - d0) / (F1 - F0)
        if abs(d2) > dmax:
            status = "far"
            break
        L2, a2 = evalLa(d2)
        F2 = np.exp(L2 - L0 + 1j * (a2 - a0))
        hist.append(dict(d=[d2.real, d2.imag], L=L2, a=a2))
        log(f"    secant {it}: d {d2.real:+.12e} {d2.imag:+.12e}i  |step| {abs(d2 - d1):.2e}  ln|det/det0| {L2 - L0:+.2f}  "
            f"({time.time() - t0:.0f} s)")
        small = abs(d2 - d1) <= tol * max(abs(d2), 1e-6)
        bad = 0 if L2 < best - 0.5 else bad + 1
        best = min(best, L2)
        d0, F0, d1, F1 = d1, F1, d2, F2
        if small:
            status = "ok"
            break
        if bad >= stall:
            status = "floor"
            break
    j = min(range(len(hist)), key=lambda i: hist[i]["L"])
    return complex(*hist[j]["d"]), status, hist


def _gn(ds, Fs, w, z, a, b, iters=100):
    """Levenberg-Marquardt on the complex model F(d) = (d - z) exp(a d + b), residuals weighted by 1 / |F|"""
    p = np.array([z, a, b], complex)

    def resid(q):
        e = np.exp(q[1] * ds + q[2])
        return w * ((ds - q[0]) * e - Fs), e
    r, e = resid(p)
    f = float(np.sum(np.abs(r) ** 2))
    mu = 1e-3
    for _ in range(iters):
        J = np.stack([-e * w, (ds - p[0]) * ds * e * w, (ds - p[0]) * e * w], 1)
        Jr = np.block([[J.real, -J.imag], [J.imag, J.real]])
        rr = np.concatenate([r.real, r.imag])
        Hm, g = Jr.T @ Jr, Jr.T @ rr
        moved = False
        while mu < 1e12:
            dl = np.linalg.solve(Hm + mu * np.diag(np.diag(Hm) + 1e-30), -g)
            q = p + dl[:3] + 1j * dl[3:]
            r2, e2 = resid(q)
            f2 = float(np.sum(np.abs(r2) ** 2))
            if np.isfinite(f2) and f2 < f:
                p, r, e, f, mu, moved = q, r2, e2, f2, max(mu / 3, 1e-12), True
                break
            mu *= 4
        if not moved or np.abs(dl).max() < 1e-14:
            break
    return p[0], p[1], p[2], math.sqrt(f / len(ds))


def fit_polexp(ds, Fs, rad=0.12, grid=0.01, ntop=6):
    """fit F(d) = (d - z) exp(a d + b) to the complex samples: ln|F| on a grid of z (linear least squares for a and the real
    part of b), then the complex fit from the best grid points. Returns (z, a, b, rms relative residual)."""
    ds, Fs = np.asarray(ds, complex), np.asarray(Fs, complex)
    w = 1.0 / np.abs(Fs)
    lf = np.log(np.abs(Fs))
    c0 = ds[int(np.argmin(np.abs(Fs)))]
    A = np.stack([ds.real, -ds.imag, np.ones(len(ds))], 1)
    g = np.arange(-rad, rad + 1e-12, grid)
    cand = []
    for zr in g:
        for zi in g:
            z0 = c0 + complex(zr, zi)
            y = lf - np.log(np.abs(ds - z0) + 1e-300)
            c, *_ = np.linalg.lstsq(A, y, rcond=None)
            cand.append((float(np.linalg.norm(A @ c - y)), z0, complex(c[0], c[1]), float(c[2])))
    cand.sort(key=lambda t: t[0])
    best = None
    for _, z0, a0, br in cand[:ntop]:
        o = _gn(ds, Fs, w, z0, a0, complex(br, -np.angle(-z0)))
        if best is None or o[3] < best[3]:
            best = o
    return best


def locate(evalLa, step, log, ring=0.04, nring=8, rounds=6, tol_glob=2e-3, dmax=0.3, local_first=False):
    """stage A. The determinant is (d - z*) times a smooth background of the form exp(a d + ...) with |a| about 50, so a plain
    secant started 0.05 off does not converge (it follows the background down). Global phase: F = det(d) / det(0) on a ring
    of `nring` points and the centre, then the fit F = (d - z) exp(a d + b) and one new determinant at the fitted z, until
    z moves by less than tol_glob; then the plain secant from z. `local_first`: try the plain secant first (a start known
    to 1e-4)."""
    if MUT == "plainsecant":
        return secant(evalLa, step, log)
    if local_first:
        d, status, hist = secant(evalLa, step, log, maxit=8)
        if status == "ok":
            return d, status, hist
        log(f"    local secant {status}; global phase")
    t0 = time.time()
    hist = []

    def ev(d):
        L, a = evalLa(d)
        hist.append(dict(d=[d.real, d.imag], L=L, a=a))
    ev(0j)
    for k in range(nring):
        ev(ring * np.exp(2j * np.pi * k / nring))
    z = None
    for it in range(rounds):
        L0, a0 = hist[0]["L"], hist[0]["a"]
        ds = np.array([complex(*h["d"]) for h in hist])
        Fs = np.array([np.exp(h["L"] - L0 + 1j * (h["a"] - a0)) for h in hist])
        zn, a, b, res = fit_polexp(ds, Fs)
        if abs(zn) > dmax:
            zn = dmax * zn / abs(zn)
        log(f"    global {it}: zero at d = {zn:+.6f}, a = {a:.1f}, residual {res:.1e}, {len(hist)} dets ({time.time() - t0:.0f} s)")
        done = z is not None and abs(zn - z) < tol_glob
        z = zn
        if done:
            break
        ev(z)
    d, status, h2 = secant(lambda e: evalLa(z + e), step, log)
    hist += [dict(d=[z.real + h["d"][0], z.imag + h["d"][1]], L=h["L"], a=h["a"]) for h in h2]
    return z + d, status, hist


# ------------------------------------------------------------------ providers
class RealDD(I.Real):
    """the stored state's mode matrices in double-double, built at f64 lam and cached on disk"""

    def build(self, lam):
        lam = complex(lam)
        f = os.path.join(self.cache, f"{self.tag}_{lam.real!r}_{lam.imag!r}_dd.npy")
        if os.path.exists(f):
            return np.load(f)
        t = time.time()
        rh, rl, ih, il = self.st.c.mode_matrix(self.st.zh, self.st.zl, lam.real, lam.imag)
        b = np.stack([np.asarray(rh), np.asarray(rl), np.asarray(ih), np.asarray(il)])
        self.nb += 1
        self.t_build += time.time() - t
        np.save(f, b)
        return b

    def A(self, lam):
        b = self.build(lam)
        return (b[0] + b[1]) + 1j * (b[2] + b[3])

    def A0dd(self):
        return tuple(self.build(self.lam_ref))

    def model(self, lam_c):
        """the matrix at the f64 lam_c, exact in double-double; no Taylor model (the junk ladder of the real state reaches
        1e-22 and below, finer than any model in lambda: #542, the first two pilot launches)"""
        lam_c = complex(lam_c)
        mdl = Model(tuple(self.build(lam_c)), np.zeros((self.N, self.N), complex), None, self.Dr, self.Dc)
        mdl.exact = True
        return mdl

    def stageA(self, lam0, step0, log, local_first=False):
        st = self.st
        lam0 = complex(lam0)

        def ev(d):
            lr, lr_lo = two_sum(lam0.real, d.real)
            li, li_lo = two_sum(lam0.imag, d.imag)
            L, a, _, _ = st.c.mode_det(st.zh, st.zl, lr, li, lr_lo, li_lo)
            return L, a
        d, status, hist = locate(ev, step0, log, local_first=local_first)
        lr, er = two_sum(lam0.real, d.real)
        li, ei = two_sum(lam0.imag, d.imag)
        return complex(lr, li), complex(er, ei), status, hist


class SynthDD:
    """synthetic matrix of the real layout with a junk ladder: 8 decoupled 2x2 blocks [[1, 1], [1, 1 + eps]] on random
    index pairs (singular values eps / 2.4 from 4e-10 down to 4e-17, exact in double-double), the rest 2 I + 0.3 G"""

    def __init__(self, M, seed, kf=15, njunk=8):
        rng = np.random.default_rng(seed)
        n = NB * M
        self.M, self.kf, self.N = M, kf, n
        self.lam_ref = complex(I.LAM_REF)
        G = 2 * np.eye(n) + 0.3 * (rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))) / math.sqrt(2 * n)
        idx = rng.permutation(n)[:2 * njunk].reshape(njunk, 2)
        self.junk = idx
        rl = np.zeros((n, n))
        for a, b in idx:
            G[[a, b], :] = 0
            G[:, [a, b]] = 0
        eps = np.logspace(-9, -16.4, njunk)
        self.eps = eps
        rh = G.real.copy()
        ih = G.imag.copy()
        for (a, b), e in zip(idx, eps):
            rh[a, a] = rh[a, b] = rh[b, a] = 1.0
            s, lo = two_sum(1.0, e)
            rh[b, b], rl[b, b] = s, lo
        self.dd = (rh, rl, ih, np.zeros((n, n)))
        self.Dr, self.Dc = I.ruiz_scalings(c128(self.dd))
        self.Dcb = I.block_scaling(self.Dc, M)
        self.nb, self.t_build = 0, 0.0
        self.path = f"synth_M{M}_s{seed}"

    def A(self, lam):
        return c128(self.dd)

    def A0dd(self):
        return self.dd

    def zbase(self):
        return np.zeros(self.N)


class PlantedDD:
    """B(lam) = A0 - lam W with W = rho u fc^T (u = A0 x in double-double, fc = conj(x / x^H x)), det B = det A0 (1 - lam s),
    s = rho sum fc_j x_j: one zero at lam_p = 1 / s with the null vector exactly x"""

    def __init__(self, base, lam_p, x, persist=True):
        import mpmath as mp
        self.base, self.M, self.kf, self.N = base, base.M, base.kf, base.N
        self.Dr, self.Dc, self.Dcb, self.path = base.Dr, base.Dc, base.Dcb, base.path
        self.lam_ref, self.persist = base.lam_ref, persist
        self.nb, self.t_build = 0, 0.0
        self.A0 = base.A0dd()
        if not persist:
            return
        n = self.N
        xr, xi = np.ascontiguousarray(x.real), np.ascontiguousarray(x.imag)
        z = np.zeros(n)

        def mv(Ah, Al, vh):
            return md.dd_matvec(np.ascontiguousarray(Ah), np.ascontiguousarray(Al), vh, z)
        a1, a2 = mv(self.A0[0], self.A0[1], xr), mv(self.A0[2], self.A0[3], xi)
        b1, b2 = mv(self.A0[0], self.A0[1], xi), mv(self.A0[2], self.A0[3], xr)
        ur = dd_add2(a1[0], a1[1], -a2[0], -a2[1])
        ui = dd_add2(b1[0], b1[1], b2[0], b2[1])
        y = (x / np.vdot(x, x))
        fc = (1.0 / complex(lam_p)) * y.conj()
        self.W = cdd_scale((ur[0][:, None], ur[1][:, None], ui[0][:, None], ui[1][:, None]), fc[None, :])
        self.W = tuple(np.ascontiguousarray(a) for a in self.W)
        mp.mp.dps = 60
        s = mp.mpc(0)
        for fj, xj in zip(fc, x):
            s += mp.mpc(float(fj.real), float(fj.imag)) * mp.mpc(float(xj.real), float(xj.imag))
        self.lam_p_mp = 1 / s
        self.lam_p = complex(self.lam_p_mp)
        self.mp = mp

    def zero_split(self, offset=0.0):
        """(lam_c, d): the planted zero as an f64 centre and the exact remainder, plus an offset"""
        lc = complex(self.lam_p_mp)
        rem = self.lam_p_mp - self.mp.mpc(lc.real, lc.imag)
        return lc, complex(float(rem.real), float(rem.imag)) + offset

    def A(self, lam):
        return self.base.A(lam)

    def model(self, lam_c):
        lam_c = complex(lam_c)
        if not self.persist:
            return Model(self.A0, np.zeros((self.N, self.N), complex), None, self.Dr, self.Dc)
        M0 = cdd_sub(self.A0, cdd_scale(self.W, lam_c))
        return Model(M0, -c128(self.W), None, self.Dr, self.Dc)

    def stageA(self, lam0, step0, log, local_first=False):
        lam0 = complex(lam0)
        sc = self.Dr[:, None] * self.Dc[None, :]
        bg = getattr(self, "bg", None)

        def ev(d):                                  # exact in dd at the f64 lam0 + d; the f64 M1 is not used here
            S = cdd_sub(self.A0, cdd_scale(self.W, lam0 + d))
            L, a, _, _ = cdet(tuple(np.ascontiguousarray(x * sc) for x in S))
            if bg is not None:                      # a smooth background e^{g(lam)}, as the real determinant has
                g = bg[0] * (lam0 + d) + 0.5 * bg[1] * (lam0 + d) ** 2
                L, a = L + g.real, a + g.imag
            return L, a
        d, status, hist = locate(ev, step0, log, local_first=local_first)
        return lam0 + d, 0j, status, hist


# ------------------------------------------------------------------ one zero
def evaluate_dd(prov, fines, lam0, rng, log=print, step0=1e-4 * (0.6 + 0.8j), start=None, rounds_max=4, local_first=False):
    """stage A from lam0 (or the given (lam_c, d0) split `start`), stage B, measures and r(M')"""
    t0 = time.time()
    info = dict(stageA="skipped", nA=0)
    if start is None:
        lc, d0, st, hist = prov.stageA(lam0, step0, log, local_first)
        info.update(stageA=st, nA=len(hist))
        if st != "ok":
            log(f"    stage A: {st}")
    else:
        lc, d0 = start
    rounds = []
    for rnd in range(rounds_max):
        mdl = prov.model(lc)
        nv = null_vector(mdl, d0, rng, log)
        rounds.append(dict(lc=[lc.real, lc.imag], d=[nv["d"].real, nv["d"].imag], sigma=nv["sigma_true"], status=nv["status"]))
        log(f"    round {rnd}: centre {lc:.12f}, model zero at d = {nv['d']:.3e}, sigma_true {nv['sigma_true']:.1e}, "
            f"gap {nv['gap_dev']:.1e}, {nv['status']}")
        if abs(nv["d"]) < 1e-9 or nv["status"] == "ddfloat" or rnd + 1 == rounds_max:
            break
        lr, er = two_sum(lc.real, nv["d"].real)
        li, ei = two_sum(lc.imag, nv["d"].imag)
        lc, d0 = complex(lr, li), complex(er, ei)
    y = nv["y"]
    x = prov.Dc * y
    lam = lc + nv["d"]
    out = dict(lam=lam, lam_c=lc, d=nv["d"], sigma=nv["sigma_true"], gap_dev=nv["gap_dev"], status=nv["status"],
               steps=nv["steps"], stageA=info["stageA"], nA=info["nA"], nrounds=len(rounds), rounds=rounds, y=y, x=x,
               hist=nv["hist"])
    out.update(I.measures(y, prov.M, prov.kf))
    out.update({k + "_blk": v for k, v in I.measures(x / prov.Dcb, prov.M, prov.kf).items()})
    out.update({k + "_phys": v for k, v in I.measures(x, prov.M, prov.kf).items()})
    for Mp, fine in fines.items():
        r, res, b, keep = I.r_at(fine, lc, x, prov.M, rng)
        out[f"r{Mp}"], out[f"res{Mp}"], out[f"rbase{Mp}"], out[f"keep{Mp}"] = r, res, b, keep
    out["t_s"] = time.time() - t0
    return out


# ------------------------------------------------------------------ selftest
def selftest(M0=16, M1=24, kf=15, log=lambda *a: None):
    fails = []

    def check(name, ok, msg=""):
        print(("PASS " if ok else "FAIL ") + name + ("  " + msg if msg else ""), flush=True)
        if not ok:
            fails.append(name)

    rng = np.random.default_rng(20261202)
    t0 = time.time()
    b0, b1 = SynthDD(M0, 1, kf), SynthDD(M1, 2, kf)

    # the measures on known spectra (the same checks as inst542.selftest)
    lo_ = I.band_vector(M0, 1, 6, rng)
    hi_ = I.band_vector(M0, M0 // 2 + 1, M0 - 1, rng)
    mlo, mhi = I.measures(lo_, M0, 20), I.measures(hi_, M0, 20)
    check("low band: m2 = 0, k* <= 6", mlo["m2"] < 1e-24 and mlo["kstar"] <= 6, f"m2 {mlo['m2']:.1e} k* {mlo['kstar']}")
    check("high band: m2 = 1, k* > M/2", mhi["m2"] > 1 - 1e-12 and mhi["kstar"] > M0 // 2, f"m2 {mhi['m2']:.12f} k* {mhi['kstar']}")
    p1 = np.zeros(NB * M0, complex)
    for k, want, nm in ((15, True, "m1 sees p1's harmonic 15"), (7, False, "m1 ignores p1's harmonic 7")):
        ck = np.zeros(M0 + 1, complex)
        ck[k] = 1.0
        p1[:M0] = I.synth(ck, M0)
        m1 = I.measures(p1, M0, 20)["m1"]
        check(nm, (m1 > 1 - 1e-12) if want else (m1 < 1e-24), f"{m1:.1e}")
    sv = np.linalg.svd(c128(b0.dd) * b0.Dr[:, None] * b0.Dc[None, :], compute_uv=False)
    check("synthetic junk ladder: at least 6 scaled singular values below 1e-8", int((sv < 1e-8).sum()) >= 6,
          f"{int((sv < 1e-8).sum())} below 1e-8, smallest {sv[-1]:.1e} (float64)")

    # stage A on a determinant (d - z*) e^{a d + c d^2 / 2 + e d^3 / 6}, a about 50: 20 random zeros 0.05 off, a plain secant fails
    def mkdet(zs, a1, c1, e1):
        g = lambda t: (t - zs) * np.exp(a1 * t + 0.5 * c1 * t * t + e1 * t ** 3 / 6)

        def sdet(d):
            v = g(d) / g(0j)
            return (float(np.log(abs(v))) if v != 0 else -np.inf), float(np.angle(v))
        return sdet
    srng = np.random.default_rng(7)
    nbad, worst = 0, 0.0
    for _ in range(20):
        zs = 0.05 * np.exp(2j * np.pi * srng.random()) * (0.6 + 0.8 * srng.random())
        a1 = 50 * (0.8 + 0.4 * srng.random()) * np.exp(1j * (srng.random() - 0.5)); c1 = 150 * (0.5 + srng.random()) * np.exp(2j * srng.random())
        e1 = 3000 * np.exp(2j * np.pi * srng.random())

        d, st, _ = locate(mkdet(zs, a1, c1, e1), 1e-4 * (0.6 + 0.8j), log)
        bad = st != "ok" or abs(d - zs) > 1e-12
        nbad += bad
        worst = max(worst, abs(d - zs))
    check("stage A finds 20 of 20 zeros of a determinant with an e^{50 d} background from 0.05 off", nbad == 0,
          f"{nbad} failed, worst |dz| {worst:.1e}")
    # local_first: a start 1e-5 off converges with the plain secant alone; a start 0.05 off falls back to the global phase
    msgs = []
    for zs, want_glob in ((1e-5 * (0.6 + 0.8j), False), (0.03 + 0.04j, True)):
        d, st, _ = locate(mkdet(zs, 50 + 3j, 150 * (1 + 0.3j), 3000j), 1e-4 * (0.6 + 0.8j), msgs.append, local_first=True)
        used = any("global" in m for m in msgs)
        check(f"locate with local_first, zero {abs(zs):.0e} away: {'global phase' if want_glob else 'plain secant only'}",
              st == "ok" and abs(d - zs) < 1e-12 and used == want_glob, f"|dz| {abs(d - zs):.1e}, status {st}")
        msgs.clear()

    def planted(lam_p, x, persist_fine=True):
        pa = PlantedDD(b0, lam_p, x)
        pa.bg = (50 + 3j, 150 * (1 + 0.3j))
        pf = I.Planted(b1, pa.lam_p, I.resample(x, M0, M1), persist=persist_fine)
        return pa, pf

    lam_p = 0.9 + 1.3j
    x = I.band_vector(M0, 1, 8, rng)
    pa, pf = planted(lam_p, x)
    check("planted zero is 1/s", abs(pa.lam_p - lam_p) < 1e-12, f"{abs(pa.lam_p - lam_p):.1e}")

    # float64 negative control: the posted smallest-singular-triplet Newton on the same planted matrix
    ip = I.Planted(b0, pa.lam_p, x)
    nv = I.newton_null(ip, pa.lam_p + 0.03 + 0.04j, nmax=8, log=log)
    ok64 = abs(nv["lam"] - pa.lam_p) < 1e-6 and I.cosine(nv["x"], x) > 1 - 1e-6
    check("float64 sigma_min Newton does NOT recover the planted zero (negative control)", not ok64,
          f"|dlam| {abs(nv['lam'] - pa.lam_p):.1e}, 1 - cos {1 - I.cosine(nv['x'], x):.1e}, {nv['status']}")

    # stage A + B from 0.05 off
    ev = evaluate_dd(pa, {}, pa.lam_p + 0.03 + 0.04j, rng, log=log)
    check("dd path finds the planted zero from 0.05 off", abs(ev["lam"] - pa.lam_p) < 1e-14, f"{abs(ev['lam'] - pa.lam_p):.1e} "
          f"stage A {ev['stageA']}, {ev['nA']} dets")
    check("null vector is the planted x", I.cosine(ev["x"], x) > 1 - 1e-12, f"1 - cos {1 - I.cosine(ev['x'], x):.1e}")
    check("sigma_true and the two-start cosine", ev["sigma"] < 1e-25 and ev["gap_dev"] < 1e-12,
          f"sigma {ev['sigma']:.1e}, 1 - cos {ev['gap_dev']:.1e}")
    # stage B alone from the stage-A accuracy, and from 1e-12 off (must fail)
    lc, d0 = pa.zero_split(3e-19 * (1 + 1j))
    e2 = evaluate_dd(pa, {}, None, rng, log=log, start=(lc, d0))
    check("stage B from 3e-19 off", abs(e2["lam"] - pa.lam_p) < 1e-14 and I.cosine(e2["x"], x) > 1 - 1e-12,
          f"1 - cos {1 - I.cosine(e2['x'], x):.1e}, sigma {e2['sigma']:.1e}")
    lc, d0 = pa.zero_split(1e-12 * (1 + 1j))
    e3 = evaluate_dd(pa, {}, None, rng, log=log, start=(lc, d0))
    check("stage B from 1e-12 off (the model is linear, so Newton converges)", e3["sigma"] < SIG_OK and I.cosine(e3["x"], x) > 1 - 1e-12
          and abs(e3["lam"] - pa.lam_p) < 1e-14, f"sigma {e3['sigma']:.1e}, 1 - cos {1 - I.cosine(e3['x'], x):.1e}, "
          f"{e3['status']}, {e3['nrounds']} rounds")

    # verdicts: controls, C1, C2, C3, C5 (planted, resolved by stage B from stage A)
    def run(lam_p, x, persist_fine=True):
        pa, pf = planted(lam_p, x, persist_fine)
        return evaluate_dd(pa, {"28": pf}, pa.lam_p + 0.03 + 0.04j, rng, log=log)

    ctrl = [run(l, I.band_vector(M0, 1, 4, rng)) for l in (0.5 + 0.2j, 1.5 - 0.4j, 2.0 + 0.1j)]
    xlo, xhi = I.band_vector(M0, 1, 8, rng), I.band_vector(M0, M0 // 2 + 1, M0 - 1, rng)
    cases = {"C1 low": run(0.9 + 1.3j, xlo), "C2 high": run(0.7 + 1.1j, xhi),
             "C3 low, as C2's slot": run(0.7 + 1.1j, xlo), "C3 high, as C1's slot": run(0.9 + 1.3j, xhi),
             "C5 low, absent at the fine grid": run(0.9 + 1.3j, xlo, persist_fine=False)}
    for c in list(cases.values()) + ctrl:
        c["r64"] = c["r28"]
    allok = all(c["sigma"] < SIG_OK and c["gap_dev"] < GAP_OK for c in list(cases.values()) + ctrl)
    check("every planted null vector converged (sigma, two-start cosine)", allok)
    for sfx, name in (("_blk", "block scale"), ("", "Ruiz scale (posted)")):
        b = I.bars(ctrl, sfx)
        v = {k: I.verdict(row, b, sfx) for k, row in cases.items()}
        print(f"  [{name}] bars m1 {b['m1']:.1e} m2 {b['m2']:.1e} r {b['r64']:.1e}; "
              + "; ".join(f"{k}: {v[k][0]} ({', '.join(f'{q:.0e}' for q in v[k][1])})" for k in v))
        if sfx == "":
            check("controls resolved", all(I.verdict(c, b, sfx)[0] == "resolved" for c in ctrl))
            check("C1 low band: resolved", v["C1 low"][0] == "resolved")
            check("C2 high band: artifact", v["C2 high"][0] == "artifact")
            check("C3 flips C1 -> artifact", v["C3 high, as C1's slot"][0] == "artifact")
            check("C3 flips C2 -> resolved", v["C3 low, as C2's slot"][0] == "resolved")
            check("C5 absent at the fine grid: artifact", v["C5 low, absent at the fine grid"][0] == "artifact")
    print(f"selftest: {time.time() - t0:.0f} s; " + ("all checks pass" if not fails else f"FAILED: {', '.join(fails)}"))
    return 1 if fails else 0


# ------------------------------------------------------------------ the run on stored states
I.COLS = ["D", "M", "kf", "state", "name", "kind", "lam_re", "lam_im", "dlam_known", "newton", "sigma_true", "gap_dev",
          "stageA", "nA", "steps", "m1", "m2", "kstar", "m1_blk", "m2_blk", "kstar_blk", "m1_phys", "m2_phys", "kstar_phys",
          "r40", "r64", "keep40", "keep64", "q_m1", "q_m2", "q_r64", "verdict", "verdict_blk", "verdict_phys", "t_s", "note"]


def make_row(spec, base, name, kind, ev, known=None, bs=None, note=""):
    row = dict(D=spec["D"], M=base.M, kf=base.kf, state=os.path.basename(base.path), name=name, kind=kind,
               lam_re=ev["lam"].real, lam_im=ev["lam"].imag, newton=ev["status"], sigma_true=ev["sigma"],
               gap_dev=ev["gap_dev"], stageA=ev["stageA"], nA=ev["nA"], steps=ev["steps"], t_s=ev["t_s"], note=note)
    if known is not None:
        row["dlam_known"] = abs(ev["lam"] - known)
    for k in ("m1", "m2", "kstar", "m1_blk", "m2_blk", "kstar_blk", "m1_phys", "m2_phys", "kstar_phys", "r40", "r64",
              "keep40", "keep64"):
        if k in ev:
            row[k] = ev[k]
    if bs is not None:
        for sfx, nm in (("", "verdict"), ("_blk", "verdict_blk"), ("_phys", "verdict_phys")):
            v, q = I.verdict(ev, bs[sfx], sfx)
            row[nm] = v
            if sfx == "":
                row["q_m1"], row["q_m2"], row["q_r64"] = q
    return row


def check_model(base, lam_c, log):
    """the matrix built at lam_c against hp's own mode_det at lam_c: the two determinants of one matrix must agree to 1e-3
    in ln|det| and 1e-6 in arg (bars fixed before this run), and the matrix built at lam_c + 1e-4 must NOT (the check
    can fail). The determinants are the same function of the same matrix, so this tests the builds, the cache and cdet."""
    mdl = base.model(lam_c)
    st = base.st
    t = time.time()
    sc = float(np.sum(np.log(base.Dr)) + np.sum(np.log(base.Dc)))
    L0, a0, _, _ = cdet(mdl.at(0j))
    Lh0, ah0, _, _ = st.c.mode_det(st.zh, st.zl, lam_c.real, lam_c.imag)
    off = (L0 - Lh0) - sc
    da0 = (a0 - ah0 + math.pi) % (2 * math.pi) - math.pi
    ok = abs(off) < 1e-3 and abs(da0) < 1e-6
    log(f"model check at lam_c {lam_c}: cdet of the built matrix vs hp mode_det, ln|det| {off:+.1e} (bar 1e-3), arg {da0:+.1e} "
        f"(bar 1e-6): {'ok' if ok else 'FAILED'}")
    other = base.model(lam_c + 1e-4)
    L1, a1, _, _ = cdet(other.at(0j))
    off1 = (L1 - Lh0) - sc
    fires = abs(off1) > 1e-3
    log(f"  control, the matrix built at lam_c + 1e-4: ln|det| differs by {off1:+.1e}: {'fires' if fires else 'DOES NOT FIRE'}; "
        f"{time.time() - t:.0f} s")
    return ok and fires


def run(spec_path, outdir, stages, threads=8):
    spec = json.load(open(spec_path))
    cache = os.path.expanduser(spec.get("cache", "~/Source/i542_cache"))
    out = I.Out(outdir)
    t0 = time.time()
    log = lambda *a: print(time.strftime("%H:%M:%S", time.gmtime()), *a, flush=True)
    log(f"spec {spec_path}: D {spec['D']} M {spec['M']} kf {spec['kf']} stages {stages}")
    M = spec["M"]
    base = RealDD(spec["states"][str(M)], spec["kf"], M, cache, threads, log=log, fmax=spec.get("fmax", 1e-15))
    fines = {str(m): RealDD(spec["states"][str(m)], spec["kf"], m, cache, threads, log=log, fmax=spec.get("fmax", 1e-15)) for m in spec["fine"]}
    import modecount_common as mc
    log(f"hp dir {I.HP_USED}; modecount_common {mc.__file__}; modecount_cx {modecount_cx().__file__}")
    log(f"providers ready: {len(fines) + 1} Ruiz scalings, {base.nb + sum(f.nb for f in fines.values())} builds, "
        f"hpkernel {getattr(sys.modules.get('hpkernel'), '__file__', '?')}")
    rng = np.random.default_rng(spec.get("seed", 542))
    known = dict(phys=spec["lam_phys"], gauge=base.st.lam_g, tau=0.0)
    off = 0.03 + 0.04j
    ctrl_ev = []
    if "controls" in stages:
        if spec.get("model_check", True):
            ok = check_model(base, complex(known["phys"]), log)
            if not ok:
                log("STOP: the Taylor model does not reproduce hp's mode_det")
                return 4
        for nm in ("phys", "gauge", "tau"):
            log(f"control {nm}: known {known[nm]:.6f}, start {known[nm] + off}")
            ev = evaluate_dd(base, fines, known[nm] + off, rng, log=log)
            dl = abs(ev["lam"] - known[nm])
            ok = (ev["status"] == "ok" and ev["stageA"] == "ok" and dl < 1e-3 and ev["sigma"] < SIG_OK
                  and ev["gap_dev"] < GAP_OK)
            note = ""
            if nm == "tau":
                dz = I.dtheta(base.zbase(), M)
                cs = I.cosine(ev["x"], dz)
                note = f"cos with dz/dtheta {cs:.9f}"
                ok = ok and cs > 1 - 1e-3
            row = make_row(spec, base, f"control_{nm}", "control", ev, known[nm], None, note)
            row["verdict"] = "control" if ok else "CONTROL FAILED"
            out.add(row, dict(ev, **row))
            out.vec(f"{spec['D']:.4f}_M{M}_control_{nm}", ev["x"])
            log(f"  {row['verdict']}: lam {ev['lam']:.12f} dlam {dl:.1e} sigma_true {ev['sigma']:.1e} gap {ev['gap_dev']:.1e} "
                f"m1 {ev['m1']:.2e} m2 {ev['m2']:.2e} k* {ev['kstar']} r40 {ev.get('r40', float('nan')):.2e} "
                f"r64 {ev.get('r64', float('nan')):.2e} {note}; {time.time() - t0:.0f} s")
            ctrl_ev.append(ev)
            if not ok:
                log(f"STOP: control {nm} not found as expected (P1): the instrument is not trusted")
                return 2
    bs = {sfx: I.bars(ctrl_ev, sfx) for sfx in ("", "_blk", "_phys")}
    if ctrl_ev:
        log("bars (m1, m2, r64): " + "; ".join(f"{sfx or 'posted'}: {b['m1']:.2e} {b['m2']:.2e} {b['r64']:.2e}"
                                              for sfx, b in bs.items()))
    if "planted" in stages:
        lp = complex(*spec.get("planted_lam", [0.9, 1.3]))
        lp2 = lp + 0.4 - 0.2j
        xlo = I.band_vector(M, 1, 8, rng)
        xhi = I.band_vector(M, M // 2 + 1, M - 1, rng)
        cases = [("C1_low", lp, xlo, True), ("C2_high", lp2, xhi, True), ("C3_high_in_C1_slot", lp, xhi, True),
                 ("C3_low_in_C2_slot", lp2, xlo, True), ("C5_low_absent_fine", lp, xlo, False)]
        want = dict(C1_low="resolved", C2_high="artifact", C3_high_in_C1_slot="artifact", C3_low_in_C2_slot="resolved",
                    C5_low_absent_fine="artifact")
        got = {}
        mode = spec.get("planted_stageA", "skip")        # "skip": stage B from 3e-19 off; "model": cdet secant from 0.05 off
        for nm, lam_p, x, persist_fine in cases:
            pb = PlantedDD(base, lam_p, x)
            pf = {k: I.Planted(f, pb.lam_p, I.resample(x, M, f.M), persist=persist_fine) for k, f in fines.items()}
            if mode == "model":
                ev = evaluate_dd(pb, pf, pb.lam_p + off, rng, log=log)
            else:
                ev = evaluate_dd(pb, pf, None, rng, log=log, start=pb.zero_split(3e-19 * (1 + 1j)))
            row = make_row(spec, base, nm, "planted", ev, pb.lam_p, bs, f"planted {want[nm]} expected; stage A {mode}")
            out.add(row, dict(ev, **row))
            got[nm] = row["verdict"]
            log(f"  {nm}: found {ev['lam']:.12f} (dlam {abs(ev['lam'] - pb.lam_p):.1e}) cos {I.cosine(ev['x'], x):.12f} -> "
                f"{row['verdict']} (blk {row['verdict_blk']}, phys {row['verdict_phys']}); q {row['q_m1']:.1e} {row['q_m2']:.1e} "
                f"{row['q_r64']:.1e}; sigma_true {ev['sigma']:.1e}")
        bad = [k for k in want if got[k] != want[k]]
        if bad:
            log(f"STOP: planted truth failed (P5): {bad}; the posted verdicts are {got}")
            return 3
        log("planted C1, C2, C3 and C5 as expected (posted scaling)")
    if "extras" in stages:
        for i, e in enumerate(spec["extras"]):
            lam0 = complex(e["lam"][0], e["lam"][1])
            log(f"extra {e.get('name', i)}: start {lam0}")
            ev = evaluate_dd(base, fines, lam0, rng, log=log, local_first=True)
            row = make_row(spec, base, e.get("name", f"extra{i}"), "extra", ev, lam0, bs, f"stored {e.get('src', '')}")
            out.add(row, dict(ev, **row))
            out.vec(f"{spec['D']:.4f}_M{M}_{e.get('name', i)}", ev["x"])
            log(f"  lam {ev['lam']:.12f} (moved {abs(ev['lam'] - lam0):.1e}, {ev['status']}, A {ev['stageA']}) sigma_true "
                f"{ev['sigma']:.1e} gap {ev['gap_dev']:.1e} -> {row['verdict']} (blk {row['verdict_blk']}, phys "
                f"{row['verdict_phys']}); m1 {ev['m1']:.2e} m2 {ev['m2']:.2e} k* {ev['kstar']} r40 "
                f"{ev.get('r40', float('nan')):.2e} r64 {ev.get('r64', float('nan')):.2e}; {time.time() - t0:.0f} s")
    log(f"done, {time.time() - t0:.0f} s")
    return 0


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "mutants":
        import subprocess
        bad = 0
        for m in ("ddfloat", "parity", "scramble", "wrongkf", "plainsecant"):
            r = subprocess.run([sys.executable, "-I", os.path.abspath(__file__), "selftest"], env=dict(os.environ, INST542_MUTATE=m),
                               capture_output=True, text=True)
            fails = [l for l in r.stdout.splitlines() if l.startswith("FAIL")]
            print(f"mutation {m}: selftest exit {r.returncode}, {len(fails)} FAIL lines" + ("" if r.returncode else "  <-- NOT DETECTED"))
            for l in fails[:3]:
                print("   ", l[:160])
            bad += r.returncode == 0
        sys.exit(1 if bad else 0)
    if len(sys.argv) > 1 and sys.argv[1] == "selftest":
        sys.exit(selftest())
    if len(sys.argv) > 3 and sys.argv[1] == "run":
        st, th = "controls,planted,extras", 8
        for a in sys.argv[4:]:
            if a.startswith("--stages="):
                st = a.split("=", 1)[1]
            if a.startswith("--threads="):
                th = int(a.split("=", 1)[1])
        sys.exit(run(sys.argv[2], sys.argv[3], st.split(","), th))
    sys.exit("usage: inst542dd.py selftest | run SPEC.json OUTDIR [--stages=controls,planted,extras] [--threads=8]")
