"""Multi-part (double-double n = 2, quad-double n = 4) version of warp.py's Taylor recursion, on multidouble's array operations (#1199).

A value is an ndarray of shape (n, ...): n float64 parts, normalized. The recursion is warp.coeffs_w line by line. The stored states are
double-double (hi + lo words): `load_dd` keeps both words. Dm is built from mpmath cotangents (80 digits), as hp's double-double solver does,
not from the float64 matrix of the f64 code.

dd: 32 digits, 7 ns per element operation. qd: 62 digits, 1.2 us per element operation on this machine (multidouble.qd_op), so qd is
used for single discs only.
"""
import json
import sys

import mpmath as mp
import multidouble as md
import numpy as np

sys.path.insert(0, "/home/sprite/out1199/scripts")
import warp as W  # noqa: E402

mp.mp.dps = 80


class Arith:
    def __init__(self, n):
        assert n in (2, 4)
        self.n = n
        self._two_pi = self.from_mp(2 * mp.pi)

    # ---- construction
    def f(self, x):
        x = np.asarray(x, np.float64)
        out = np.zeros((self.n,) + x.shape)
        out[0] = x
        return out

    def from_mp(self, v):
        """a scalar (or list/array) of mpmath numbers"""
        arr = np.array(md.parts_from_mp(list(np.atleast_1d(np.array(v, dtype=object).ravel())), self.n), dtype=np.float64)
        arr = np.asarray(arr)
        if arr.shape[0] != self.n:
            arr = arr.T
        return arr[:, 0] if np.ndim(v) == 0 else arr

    def from_hl(self, hi, lo):
        out = np.zeros((self.n,) + np.shape(hi))
        out[0], out[1] = hi, lo
        return out

    def zeros(self, *shape):
        return np.zeros((self.n,) + shape)

    def pad(self, X):
        """a dd value (2, ...) as an n-part value"""
        if X.shape[0] == self.n:
            return X
        out = np.zeros((self.n,) + X.shape[1:])
        out[:X.shape[0]] = X
        return out

    # ---- arithmetic
    def op(self, o, A, B):
        shape = np.broadcast_shapes(A.shape[1:], B.shape[1:])
        nd = len(shape)
        A = A.reshape((self.n,) + (1,) * (nd - (A.ndim - 1)) + A.shape[1:])
        B = B.reshape((self.n,) + (1,) * (nd - (B.ndim - 1)) + B.shape[1:])
        a = np.ascontiguousarray(np.broadcast_to(A, (self.n,) + shape).reshape(self.n, -1))
        b = np.ascontiguousarray(np.broadcast_to(B, (self.n,) + shape).reshape(self.n, -1))
        if self.n == 2:
            r = md.dd_op(o, a[0], a[1], b[0], b[1])
        else:
            r = md.qd_op(o, a[0], a[1], a[2], a[3], b[0], b[1], b[2], b[3])
        return np.stack(r).reshape((self.n,) + shape)

    def add(self, A, B):
        return self.op(0, A, B)

    def mul(self, A, B):
        return self.op(1, A, B)

    def div(self, A, B):
        return self.op(2, A, B)

    def sub(self, A, B):
        return self.op(3, A, B)

    def neg(self, A):
        return -A

    def sum(self, A, axis):
        """tree sum along axis (axis >= 1; axis 0 is the part axis)"""
        A = np.moveaxis(A, axis, 1)
        while A.shape[1] > 1:
            m = A.shape[1] // 2
            s = self.add(A[:, :m], A[:, m:2 * m])
            if A.shape[1] % 2:
                s = np.concatenate([s, A[:, 2 * m:]], axis=1)
            A = s
        return A[:, 0]

    def matvec(self, Dm, v):
        if self.n == 2:
            h, l = md.dd_matvec(Dm[0], Dm[1], np.ascontiguousarray(v[0]), np.ascontiguousarray(v[1]))
            return np.stack([h, l])
        return self.sum(self.mul(Dm, v[:, None, :]), 2)

    def to_f64(self, A):
        return A.sum(axis=0) if self.n == 2 else A[0] + A[1]

    def tof(self, A):
        """leading part as float64 (hi + lo rounded)"""
        return A[0] + A[1]


_DM = {}


def dmat_mp(A, M):
    """folded d/dtheta for odd fields (fseries.dmat_odd) with exact (80-digit) cotangents, as n-part values (n, M, M)"""
    key = (A.n, M)
    if key in _DM:
        return _DM[key]
    N = 2 * M
    cot = {}
    for d in range(-(2 * M), M + 1):
        if d % N != 0:
            cot[d] = 1 / mp.tan(d * mp.pi / N)
    # D[i,j] = sum over jj in (j, j+M) with sign (+, -) of 0.5 (-1)^(i-jj) cot((i-jj) pi/N), jj != i
    Dm = [[mp.mpf(0)] * M for _ in range(M)]
    for i in range(M):
        for j in range(M):
            v = mp.mpf(0)
            for jj, sgn in ((j, 1), (j + M, -1)):
                if jj != i:
                    v += sgn * mp.mpf(1) / 2 * (-1) ** (i - jj) * cot[i - jj]
            Dm[i][j] = v
    flat = [Dm[i][j] for i in range(M) for j in range(M)]
    parts = np.array(md.parts_from_mp(flat, A.n), dtype=np.float64)
    if parts.shape[0] != A.n:
        parts = parts.T
    _DM[key] = np.ascontiguousarray(parts.reshape(A.n, M, M))
    return _DM[key]


def load_dd(path):
    """state with both words: nodes' p, m, a, c as (2, M) dd values, Delta as (2,)"""
    z = np.load(path, allow_pickle=False)
    meta = json.loads(str(z["meta"]))
    M, K = meta["M"], len(meta["nodes"])
    zh, zl = z["zh"], z["zl"]
    nodes = []
    for b in range(K):
        o = 2 * M + 4 * M * b
        d = dict(x=meta["nodes"][b])
        for i, q in enumerate("pmac"):
            d[q] = np.stack([zh[o + i * M:o + (i + 1) * M], zl[o + i * M:o + (i + 1) * M]])
        nodes.append(d)
    return dict(D=meta["D"], M=M, Delta=np.array([zh[-1], zl[-1]]), nodes=nodes, meta=meta)


def cs(A, X, Y, k, lo=0):
    """sum_{j=lo}^k X[j] Y[k-j] pointwise in theta; X, Y of shape (n, >k, M)"""
    if k < lo:
        return A.zeros(X.shape[2])
    idx = k - np.arange(lo, k + 1)
    return A.sum(A.mul(X[:, lo:k + 1], Y[:, idx]), 1)


def beta_series_mp(A, xi_a, lam):
    """beta(xi_a + lam s) in s, degree 4: n-part values. xi_a: float64 (a node or plan point); lam: n-part"""
    XA, XB = A.f(W.XA), A.f(W.XB)
    Lg = A.sub(XB, XA)
    xa = A.f(xi_a)
    ua = A.div(A.sub(xa, XA), Lg)
    eps = A.div(lam, Lg)
    one = A.f(1.0)
    qa = A.mul(ua, A.sub(one, ua))
    q1 = A.mul(A.sub(one, A.mul(A.f(2.0), ua)), eps)
    q2 = A.neg(A.mul(eps, eps))
    b0 = A.mul(A.f(16.0), A.mul(qa, qa))
    b1 = A.mul(A.f(32.0), A.mul(qa, q1))
    b2 = A.mul(A.f(16.0), A.add(A.mul(q1, q1), A.mul(A.f(2.0), A.mul(qa, q2))))
    b3 = A.mul(A.f(32.0), A.mul(q1, q2))
    b4 = A.mul(A.f(16.0), A.mul(q2, q2))
    return [b0, b1, b2, b3, b4]


def exact_tilt(A, tilt, M):
    """The same chart with h and h' evaluated in n-part precision from their closed forms (hp builds h' = A (phi - <phi>) and h by a float64 FFT, so the
    float64 h, h' carry rounding noise of 1e-16 relative in every harmonic up to M, which the recursion takes as part of the equations):
        phi = exp(kappa (cos 2 (theta - theta_v) - 1)) = e^{-kappa} sum_m I_m(kappa) e^{2 i m (theta - theta_v)},
        h'(theta) = A (phi - <phi>),   h(theta) = A e^{-kappa} sum_{m>=1} (I_m(kappa)/m) sin(2 m (theta - theta_v)),  <phi> = e^{-kappa} I_0(kappa)."""
    kap = mp.mpf(tilt["kappa"])
    Am = mp.mpf(tilt["A"])
    th_v = mp.pi * tilt["iv"] / M
    Im = [mp.besseli(m, kap) for m in range(0, 80)]
    ek = mp.e ** (-kap)
    hvals, hpvals = [], []
    for j in range(M):
        th = mp.pi * j / M
        phi = mp.e ** (kap * (mp.cos(2 * (th - th_v)) - 1))
        hpvals.append(Am * (phi - ek * Im[0]))
        hvals.append(Am * ek * sum(Im[m] / m * mp.sin(2 * m * (th - th_v)) for m in range(1, 80)))
    out = dict(tilt)
    for key, vals in (("h_mp", hvals), ("hp_mp", hpvals)):
        parts = np.array(md.parts_from_mp(vals, A.n), dtype=np.float64)
        out[key] = np.ascontiguousarray(parts.reshape(A.n, M))
    return out


def coeffs_mp(A, D, Delta, nd, K, lam, tilt=None, mutate=""):
    """Taylor coefficients 0..K of (p, m, a, c) about xi_a = nd['x'] in s = (xi - xi_a)/lam (lam: n-part scalar), each (n, K+1, M).
    nd: x float64, p, m, a, c (n, M). tilt None: x chart; else dict(h, hp) float64 arrays (hp's values, taken as exact)."""
    n = A.n
    M = nd["p"].shape[1]
    Delta = A.pad(Delta)
    nd = dict(nd, **{q: A.pad(nd[q]) for q in "pmac"})
    n_ = A.f(D - 2.0)
    n1 = A.f(D - 3.0)
    nh = A.f(0.5 * (D - 2.0))
    if mutate == "nh":
        nh = n_
    om = A.div(A._two_pi, Delta)
    Dm = dmat_mp(A, M)
    x0 = A.f(nd["x"])
    zM = A.zeros(M)
    if tilt is None:
        hh, hq = zM, zM
    else:
        hh = A.pad(tilt["h_mp"]) if "h_mp" in tilt else A.f(tilt["h"])
        hq = A.pad(tilt["hp_mp"]) if "hp_mp" in tilt else A.f(tilt["hp"])
    be = beta_series_mp(A, nd["x"], lam)
    Xc = [A.mul(hh, be[i]) for i in range(5)]
    Xc[0] = A.add(Xc[0], x0)
    Xc[1] = A.add(Xc[1], lam)
    XS = [A.mul(A.f(float(i + 1)), Xc[i + 1]) for i in range(4)]
    Cx = [A.mul(A.mul(om, hq), be[i]) for i in range(5)]  # omega x_theta series
    if mutate == "nochart":
        Cx = [zM] * 5
    z = lambda: np.zeros((n, K + 2, M))  # noqa: E731
    p, m, a, c = z(), z(), z(), z()
    p[:, 0], m[:, 0], a[:, 0], c[:, 0] = nd["p"], nd["m"], nd["a"], nd["c"]
    a2, q2, g, h, Ww, Wm = (z() for _ in range(6))
    QP, QM, GG, HH = [], [], [], []
    half = A.f(0.5)
    pth = z()
    mth = z()
    for k in range(K):
        a2[:, k] = cs(A, a, a, k)
        q2[:, k] = A.add(cs(A, p, p, k), cs(A, m, m, k))
        g[:, k] = A.mul(A.sub(cs(A, c, a2, k), c[:, k]), n1)
        h[:, k] = A.add(cs(A, a, q2, k), A.mul(A.sub(a[:, k], cs(A, a, a2, k)), n1))
        pth[:, k] = A.mul(om, A.matvec(Dm, p[:, k]))
        mth[:, k] = A.mul(om, A.matvec(Dm, m[:, k]))
        xp = zM
        xm = zM
        for i in range(min(k, 4) + 1):
            xp = A.add(xp, A.mul(Xc[i], pth[:, k - i]))
            xm = A.add(xm, A.mul(Xc[i], mth[:, k - i]))
        cp = cs(A, c, p, k)
        cm = cs(A, c, m, k)
        cpm = A.add(cp, cm)
        Qp = A.add(A.sub(A.sub(cs(A, g, p, k), xp), cp), A.mul(nh, cpm))
        Qm = A.sub(A.sub(A.sub(cm, xm), cs(A, g, m, k)), A.mul(nh, cpm))
        # U = X - c - omega x_theta; V = X + c - omega x_theta (series, orders <= k); W = X U, Wm = X V
        wk = zM
        wmk = zM
        for i in range(min(k, 4) + 1):
            j = k - i
            Uj = A.sub(A.sub(Xc[j] if j <= 4 else zM, c[:, j]), Cx[j] if j <= 4 else zM)
            Vj = A.sub(A.add(Xc[j] if j <= 4 else zM, c[:, j]), Cx[j] if j <= 4 else zM)
            wk = A.add(wk, A.mul(Xc[i], Uj))
            wmk = A.add(wmk, A.mul(Xc[i], Vj))
        Ww[:, k] = wk
        Wm[:, k] = wmk
        QP.append(Qp)
        QM.append(Qm)
        GG.append(g[:, k])
        HH.append(A.mul(half, h[:, k]))
        rhs_p, rhs_m, rhs_c, rhs_a = zM, zM, zM, zM
        for i in range(min(k, 3) + 1):
            rhs_p = A.add(rhs_p, A.mul(XS[i], QP[k - i]))
            rhs_m = A.add(rhs_m, A.mul(XS[i], QM[k - i]))
            rhs_c = A.add(rhs_c, A.mul(XS[i], GG[k - i]))
            rhs_a = A.add(rhs_a, A.mul(XS[i], HH[k - i]))
        sc, sa = zM, zM
        for i in range(1, min(k, 4) + 1):
            f = A.mul(Xc[i], A.f(float(k + 1 - i)))
            sc = A.add(sc, A.mul(f, c[:, k + 1 - i]))
            sa = A.add(sa, A.mul(f, a[:, k + 1 - i]))
        kk = A.f(float(k + 1))
        c[:, k + 1] = A.div(A.sub(rhs_c, sc), A.mul(Xc[0], kk))
        a[:, k + 1] = A.div(A.sub(rhs_a, sa), A.mul(Xc[0], kk))
        if k >= 1:
            idx = np.arange(1, k + 1)
            wgt = A.f((k + 1 - idx).astype(np.float64))[:, :, None]
            sp = A.sum(A.mul(A.mul(wgt, Ww[:, idx]), p[:, k + 1 - idx]), 1)
            sm = A.sum(A.mul(A.mul(wgt, Wm[:, idx]), m[:, k + 1 - idx]), 1)
        else:
            sp = sm = zM
        p[:, k + 1] = A.div(A.sub(rhs_p, sp), A.mul(Ww[:, 0], kk))
        m[:, k + 1] = A.div(A.sub(rhs_m, sm), A.mul(Wm[:, 0], kk))
    return p[:, :K + 1], m[:, :K + 1], a[:, :K + 1], c[:, :K + 1]


def sum_series(A, Y, sgn):
    """sum_k Y[:, k] sgn^k, sgn = +1 or -1 (exact signs)"""
    if sgn > 0:
        return A.sum(Y, 1)
    s = np.where(np.arange(Y.shape[1]) % 2 == 1, -1.0, 1.0)
    return A.sum(Y * s[None, :, None], 1)


def step_mp(A, D, Delta, nd, xi1, K, tilt=None, mutate=""):
    """one Taylor step from nd (at nd['x']) to xi1 (float64 plan values; h = xi1 - xi0 exact in n parts)"""
    h = A.sub(A.f(xi1), A.f(nd["x"]))
    lam = np.abs(h)  # the parts of |h|: all parts flip sign together
    lam = h if h[0] > 0 else -h
    P = coeffs_mp(A, D, Delta, nd, K, lam, tilt, mutate)
    sgn = 1.0 if h[0] > 0 else -1.0
    new = [sum_series(A, Y, sgn) for Y in P]
    return dict(x=xi1, p=new[0], m=new[1], a=new[2], c=new[3]), P
