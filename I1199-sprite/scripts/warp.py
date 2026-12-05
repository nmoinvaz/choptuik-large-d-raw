"""Taylor discs in the warped (tilted) chart of #1153 (#1199).

The chart (notes/LOW_D_CONTINUE.md section 3; hp/i1153/pilot.py `tilt_chart`, `beta`): on the segment [xa, xb] = [0.01, 0.02]

    x = xi + h(theta) beta(xi),   beta = 16 u^2 (1 - u)^2,  u = (xi - xa)/(xb - xa)
    h' = A (phi - <phi>),  phi = exp(kappa (cos 2 (theta - theta_v) - 1)),  h = spectral integral of h' (zero mean)

beta and beta' vanish at both nodes, so node states are the same in both charts. With x_xi = 1 + h beta', x_theta = h' beta
(theta derivatives at fixed xi):

    c_xi = x_xi G / x,   a_xi = x_xi H / (2 x)
    p_xi = x_xi (R_p - omega x p_th) / (x (x - c - omega x_theta)),   R_p = G p - c p + (n/2) c (p + m)
    m_xi = x_xi (R_m - omega x m_th) / (x (x + c - omega x_theta)),   R_m = -G m + c m - (n/2) c (p + m)

(derived from hp's x-chart equations by p_x = p_xi / x_xi, p_th|x = p_th|xi - p_xi x_theta / x_xi; checked in derive_chart.py.)
Taylor recursion in the scaled variable xi = xi_a + lam s: X(s) = x(xi_a + lam s) is a quartic per grid angle, so every
division by x and by x -+ c - omega x_theta is a series division per angle. h = 0 gives hp's x-chart recursion
(`disc.coeffs` of #1196) bit for bit apart from rounding (checked in chain_check.py).
"""
import sys

import numpy as np

sys.path.insert(0, "/home/sprite/out1193/scripts")
sys.path.insert(0, "/home/sprite/w1199/solver/factored")
import e1lib as L  # noqa: E402,F401
from fseries import dmat_odd  # noqa: E402

XA, XB = 0.01, 0.02  # the tilted segment

_DM = {}


def dmat(M, dtype=np.float64):
    key = (M, np.dtype(dtype).name)
    if key not in _DM:
        _DM[key] = dmat_odd(M).astype(dtype)
    return _DM[key]


# ------------------------------------------------------------------------------------------------ the chart


def tilt_chart(c_a, M, xa, A, kappa, iv=None):
    """h and h' on the half grid theta_j = pi j / M and the valley index iv (hp/i1153/pilot.py tilt_chart, copied)"""
    th = np.pi * np.arange(2 * M) / M
    if iv is None:
        iv = int(np.argmin(c_a - xa))
    phi = np.exp(kappa * (np.cos(2 * (th - th[iv])) - 1))
    hp_ = A * (phi - phi.mean())
    k = np.fft.fftfreq(2 * M, d=1.0 / (2 * M))
    k[M] = 0.0
    hk = np.fft.fft(hp_)
    with np.errstate(divide="ignore", invalid="ignore"):
        h = np.real(np.fft.ifft(np.where(k != 0, hk / (1j * k), 0.0)))
    return h[:M], hp_[:M], iv


def make_tilt(S, A=None, kappa=None, iv=None):
    """tilt of a state: a stored tilted state keeps its own A, kappa, iv (meta); an x-chart state gets hp's recipe at the node xa"""
    meta = S["meta"]
    M = S["M"]
    A = meta.get("A", 1.45e-3) if A is None else A
    kappa = meta.get("kappa", 5.5) if kappa is None else kappa
    iv = meta.get("iv") if iv is None else iv
    nd = [n for n in S["nodes"] if abs(n["x"] - XA) < 1e-12][0]
    h, hp_, iv = tilt_chart(nd["c"], M, XA, A, kappa, iv)
    return dict(h=h, hp=hp_, A=A, kappa=kappa, iv=iv, xa=XA, xb=XB)


def beta(xi):
    u = (xi - XA) / (XB - XA)
    inside = (u > 0) & (u < 1)
    return np.where(inside, 16 * u * u * (1 - u) ** 2, 0.0)


def dbeta(xi):
    u = (xi - XA) / (XB - XA)
    inside = (u > 0) & (u < 1)
    return np.where(inside, 32 * u * (1 - u) * (1 - 2 * u) / (XB - XA), 0.0)


def beta_series(xi_a, lam):
    """coefficients of beta(xi_a + lam s) in s (degree 4); the polynomial continued, as the chart is used inside (XA, XB) only"""
    L_ = XB - XA
    ua = (xi_a - XA) / L_
    eps = lam / L_
    qa, q1, q2 = ua * (1 - ua), (1 - 2 * ua) * eps, -eps ** 2
    return np.array([16 * qa * qa, 32 * qa * q1, 16 * (q1 * q1 + 2 * qa * q2), 32 * q1 * q2, 16 * q2 * q2])


def xfield(tilt, xi):
    """x, x_xi, x_theta (arrays over theta) at xi"""
    if tilt is None:
        raise ValueError("no tilt")
    be, dbe = beta(xi), dbeta(xi)
    return xi + tilt["h"] * be, 1 + tilt["h"] * dbe, tilt["hp"] * be


def gaps(nd, tilt, om):
    """g = min_theta (c - x) and the p-coefficient margin g_p = min_theta (c - x + omega x_theta) on the curve xi = nd['x']"""
    if tilt is None:
        d = nd["c"] - nd["x"]
        return float(d.min()), float(d.min())
    x, _, xt = xfield(tilt, nd["x"])
    d = nd["c"] - x
    return float(d.min()), float((d + om * xt).min())


# ------------------------------------------------------------------------------------------------ Taylor recursion


def cs(A, B, k, lo=0):
    if k < lo:
        return 0.0 * A[0]
    return np.einsum("jm,jm->m", A[lo:k + 1], B[k - np.arange(lo, k + 1)])


def coeffs_w(D, Delta, nd, K, lam, tilt=None, mutate="", dtype=np.float64):
    """Taylor coefficients 0..K of (p, m, a, c) about xi_a = nd['x'] in s = (xi - xi_a)/lam, (K+1, M) each.
    tilt None or h = 0: hp's x-chart. mutate (controls): 'nochart' (omega x_theta dropped), 'noxs' (x_xi = 1), 'hflip' (h -> -h in x
    only), 'wsum' ((k+1-i) weight dropped in the division sum), 'nh' (n/2 -> n)."""
    M = len(nd["p"])
    n = dtype(D - 2.0)
    n1 = n - 1
    nh = n if mutate == "nh" else n * dtype(0.5)
    om = dtype(2 * np.pi) / dtype(Delta)
    Dm = dmat(M, dtype)
    x0 = dtype(nd["x"])
    lam = dtype(lam)
    zM = np.zeros(M, dtype)
    if tilt is None:
        hh, hq = zM, zM
    else:
        hh, hq = np.asarray(tilt["h"], dtype), np.asarray(tilt["hp"], dtype)
    be = beta_series(float(x0), float(lam)).astype(dtype)
    hx = -hh if mutate == "hflip" else hh
    Xc = [hx * be[i] for i in range(5)]
    Xc[0] = Xc[0] + x0
    Xc[1] = Xc[1] + lam
    XS = [(i + 1) * Xc[i + 1] for i in range(4)]
    if mutate == "noxs":
        XS = [lam * np.ones(M, dtype), zM, zM, zM]
    Cx = [om * hq * be[i] for i in range(5)]  # omega x_theta series
    if mutate == "nochart":
        Cx = [zM] * 5
    z = lambda: np.zeros((K + 2, M), dtype)  # noqa: E731
    p, m, a, c = z(), z(), z(), z()
    p[0], m[0], a[0], c[0] = (np.asarray(nd[q], dtype) for q in ("p", "m", "a", "c"))
    a2, q2, g, h, pth, mth, Ww, Wm = (z() for _ in range(8))
    for k in range(K):
        a2[k] = cs(a, a, k)
        q2[k] = cs(p, p, k) + cs(m, m, k)
        g[k] = (cs(c, a2, k) - c[k]) * n1
        h[k] = cs(a, q2, k) + (a[k] - cs(a, a2, k)) * n1
        pth[k] = om * (Dm @ p[k])
        mth[k] = om * (Dm @ m[k])
        xp = sum(Xc[i] * pth[k - i] for i in range(min(k, 4) + 1))
        xm = sum(Xc[i] * mth[k - i] for i in range(min(k, 4) + 1))
        cp = cs(c, p, k)
        cm = cs(c, m, k)
        cpm = cp + cm
        Qp = (cs(g, p, k) - xp) - cp + nh * cpm
        Qm = (cm - xm) - cs(g, m, k) - nh * cpm
        # U = X - c - omega x_theta, V = X + c - omega x_theta (series), W = X U, Wm = X V
        Uk = [(Xc[i] if i <= 4 else 0.0) - c[i] - (Cx[i] if i <= 4 else 0.0) for i in range(k + 1)]
        Vk = [(Xc[i] if i <= 4 else 0.0) + c[i] - (Cx[i] if i <= 4 else 0.0) for i in range(k + 1)]
        Ww[k] = sum(Xc[i] * Uk[k - i] for i in range(min(k, 4) + 1))
        Wm[k] = sum(Xc[i] * Vk[k - i] for i in range(min(k, 4) + 1))
        # right-hand sides sum_i XS[i] Q[k-i] need Q at the lower orders: keep the history
        if k == 0:
            QP, QM, GG, HH = [], [], [], []
        QP.append(Qp)
        QM.append(Qm)
        GG.append(g[k])
        HH.append(0.5 * h[k])
        rhs_p = sum(XS[i] * QP[k - i] for i in range(min(k, 3) + 1))
        rhs_m = sum(XS[i] * QM[k - i] for i in range(min(k, 3) + 1))
        rhs_c = sum(XS[i] * GG[k - i] for i in range(min(k, 3) + 1))
        rhs_a = sum(XS[i] * HH[k - i] for i in range(min(k, 3) + 1))
        sc = sum(Xc[i] * (k + 1 - i) * c[k + 1 - i] for i in range(1, min(k, 4) + 1)) if k >= 1 else 0.0
        sa = sum(Xc[i] * (k + 1 - i) * a[k + 1 - i] for i in range(1, min(k, 4) + 1)) if k >= 1 else 0.0
        c[k + 1] = (rhs_c - sc) / (Xc[0] * (k + 1))
        a[k + 1] = (rhs_a - sa) / (Xc[0] * (k + 1))
        if k >= 1:
            idx = np.arange(1, k + 1)
            wgt = (np.ones(k) if mutate == "wsum" else (k + 1 - idx)).astype(dtype)
            sp = np.einsum("j,jm,jm->m", wgt, Ww[idx], p[k + 1 - idx])
            sm = np.einsum("j,jm,jm->m", wgt, Wm[idx], m[k + 1 - idx])
        else:
            sp = sm = 0.0
        p[k + 1] = (rhs_p - sp) / (Ww[0] * (k + 1))
        m[k + 1] = (rhs_m - sm) / (Wm[0] * (k + 1))
    return p[:K + 1], m[:K + 1], a[:K + 1], c[:K + 1]


def horner(Y, t):
    s = np.zeros(Y.shape[1:], np.result_type(Y.dtype, np.asarray(t).dtype))
    for k in range(Y.shape[0] - 1, -1, -1):
        s = s * t + Y[k]
    return s


def step_w(D, Delta, nd, xi1, kt, tilt=None, mutate="", dtype=np.float64):
    """one Taylor step of order kt from nd (at nd['x'] = xi) to xi1"""
    h = xi1 - nd["x"]
    P = coeffs_w(D, Delta, nd, kt, abs(h), tilt, mutate, dtype)
    sgn = 1.0 if h > 0 else -1.0
    new = [horner(Y, sgn) for Y in P]
    return dict(x=xi1, p=new[0], m=new[1], a=new[2], c=new[3]), P


# ------------------------------------------------------------------------------------------------ DOP853 marcher in xi


class WMarcher:
    """hp's equations marched in xi on the warped curves (scipy DOP853, method of lines on the half grid). tilt None: x chart."""

    def __init__(self, D, M, Delta, tilt, mutate=""):
        self.n = D - 2.0
        self.M = M
        self.om = 2 * np.pi / Delta
        self.Dm = dmat_odd(M)
        self.tilt = tilt
        self.mutate = mutate

    def rhs(self, xi, y):
        M, n, om = self.M, self.n, self.om
        p, m, a, c = y[:M], y[M:2 * M], y[2 * M:3 * M], y[3 * M:]
        if self.tilt is None:
            x, xx, xt = xi, 1.0, 0.0
        else:
            h = -self.tilt["h"] if self.mutate == "hflip" else self.tilt["h"]
            be, dbe = beta(xi), dbeta(xi)
            x, xx, xt = xi + h * be, (1.0 if self.mutate == "noxs" else 1 + h * dbe), self.tilt["hp"] * be
            if self.mutate == "nochart":
                xt = 0.0
        G = (n - 1) * c * (a * a - 1)
        s = 0.5 * n * c * (p + m)
        dp = xx * (-om * x * (self.Dm @ p) + G * p - c * p + s) / (x * (x - c - om * xt))
        dm = xx * (-om * x * (self.Dm @ m) - G * m + c * m - s) / (x * (x + c - om * xt))
        da = xx * (a * (p * p + m * m) + (n - 1) * (a - a ** 3)) / (2 * x)
        dc = xx * G / x
        return np.concatenate([dp, dm, da, dc])

    def march(self, nd0, xi1, xs=None, rtol=1e-12, atol=1e-14, events=None):
        from scipy.integrate import solve_ivp
        y0 = np.concatenate([nd0["p"], nd0["m"], nd0["a"], nd0["c"]])
        sol = solve_ivp(self.rhs, (nd0["x"], xi1), y0, method="DOP853", t_eval=xs, rtol=rtol, atol=atol, events=events)
        return sol

    def node(self, xi, y):
        M = self.M
        return dict(x=float(xi), p=y[:M].copy(), m=y[M:2 * M].copy(), a=y[2 * M:3 * M].copy(), c=y[3 * M:].copy())
