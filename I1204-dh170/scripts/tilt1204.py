"""#1204 Stage 3 reader (criteria.md, Stage 3): samples a stored state on XGRID x half grid like lib1204.sample_state, with the valley segment
[0.01, 0.02] marched on I1153's tilted chart x = xi + h(theta) beta(xi) (hp/i1153/pilot.py tilt_chart; the equations are those of
solver/lowd_sonic/band.py with its warp replaced by this chart).

mutate="nowarp": omega x_theta dropped from the two denominators (R1's control). mutate="noinvert": the field at constant x read at xi = x (R2's control).
corrupt=(x_node, f): p, m, a of that node multiplied by f(theta) before marching. vtol=(rtol, atol): the valley march's tolerances (R3's control).
"""
import os
import sys
import warnings

import numpy as np
from scipy.integrate import solve_ivp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib1204 as L  # noqa: E402

VALLEY = (0.01, 0.02)


def tilt_chart(c_a, M, xa, A, kappa, iv=None):
    """h and h' = dh/dtheta on the half grid and the valley index (copy of hp/i1153/pilot.py tilt_chart)"""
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


def beta(xi, xa, xb):
    s = (xi - xa) / (xb - xa)
    return 16 * s * s * (1 - s) ** 2


def dbeta(xi, xa, xb):
    s = (xi - xa) / (xb - xa)
    return 32 * s * (1 - s) * (1 - 2 * s) / (xb - xa)


class WarpMarcher:
    def __init__(self, D, M, Delta, h, hp, xa, xb, mutate=""):
        self.n, self.M, self.om = D - 2.0, M, 2 * np.pi / Delta
        self.Dm = L.dmat_odd(M)
        self.h, self.hp, self.xa, self.xb, self.mutate = h, hp, xa, xb, mutate

    def gaps(self, xi, c):
        b = beta(xi, self.xa, self.xb)
        x = xi + b * self.h
        xt = b * self.hp
        if self.mutate == "nowarp":
            return c - x, c + x, x
        return c - x + self.om * xt, c + x - self.om * xt, x

    def rhs(self, xi, y):
        M, n, om = self.M, self.n, self.om
        p, m, a, c = y[:M], y[M:2 * M], y[2 * M:3 * M], y[3 * M:]
        gp, gm, x = self.gaps(xi, c)
        hz = 1.0 + dbeta(xi, self.xa, self.xb) * self.h
        G = (n - 1) * c * (a * a - 1)
        s = 0.5 * n * c * (p + m)
        Rp = G * p - c * p + s
        Rm = -G * m + c * m - s
        dp = -hz * (Rp - om * x * (self.Dm @ p)) / (x * gp)
        dm = hz * (Rm - om * x * (self.Dm @ m)) / (x * gm)
        da = hz * (a * (p * p + m * m) + (n - 1) * (a - a ** 3)) / (2 * x)
        dc = hz * G / x
        return np.concatenate([dp, dm, da, dc])


def invert(h, x0, xa, xb):
    """xi_j with xi + beta(xi) h_j = x0 (the map is increasing: h_xi > 0), by bisection"""
    lo, hi = np.full_like(h, xa), np.full_like(h, xb)
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        up = mid + beta(mid, xa, xb) * h - x0 < 0
        lo, hi = np.where(up, mid, lo), np.where(up, hi, mid)
    return 0.5 * (lo + hi)


def valley_march(S, i, te, mutate="", tol=(1e-12, 1e-14)):
    """the fields at constant x = te (each in (xa, xb)) from node i to node i + 1 on the tilted chart; returns P, Mm, A (len(te) x M), the end node's
    error as in sample_state, the smallest denominator min(c - x + omega x_theta, c + x - omega x_theta) over the steps, and the step count"""
    M, nd, meta = S["M"], S["nodes"], S["meta"]
    xa, xb = VALLEY
    h, hp, _ = tilt_chart(nd[i]["c"], M, xa, meta.get("A", 1.45e-3), meta.get("kappa", 5.5), meta.get("iv"))
    wm = WarpMarcher(S["D"], M, S["Delta"], h, hp, xa, xb, mutate)
    y0 = np.concatenate([nd[i]["p"], nd[i]["m"], nd[i]["a"], nd[i]["c"]])
    with warnings.catch_warnings(record=True) as w, np.errstate(all="ignore"):
        warnings.simplefilter("always")
        sol = solve_ivp(wm.rhs, (xa, xb), y0, method="DOP853", rtol=tol[0], atol=tol[1], dense_output=True)
        nwarn = len(w)
    out = dict(nwarn=nwarn, nsteps=int(len(sol.t) - 1))
    if not sol.success or not np.all(np.isfinite(sol.y)):
        out.update(err=float("inf"), margin=float("nan"))
        return None, None, None, out
    n1 = nd[i + 1]
    Y = sol.y[:, -1]
    out["err"] = float(max(np.abs(Y[:M] - n1["p"]).max(), np.abs(Y[M:2 * M] - n1["m"]).max(), np.abs(Y[2 * M:3 * M] - n1["a"]).max())
                       / max(np.abs(n1["p"]).max(), np.abs(n1["m"]).max(), 1.0))
    # margin: the true denominators (the warp term is kept even when the control drops it)
    mg = np.inf
    ref = WarpMarcher(S["D"], M, S["Delta"], h, hp, xa, xb, "")
    for t, y in zip(sol.t, sol.y.T):
        gp, gm, _ = ref.gaps(t, y[3 * M:])
        mg = min(mg, float(gp.min()), float(gm.min()))
    out["margin"] = mg
    P, Mm, A = (np.full((len(te), M), np.nan) for _ in range(3))
    j = np.arange(M)
    for k, x0 in enumerate(te):
        xi = np.full(M, x0) if mutate == "noinvert" else invert(h, x0, xa, xb)
        Yk = sol.sol(xi)
        P[k], Mm[k], A[k] = Yk[j, j], Yk[M + j, j], Yk[2 * M + j, j]
    return P, Mm, A, out


def sample_tilted(path, mutate="", corrupt=None, xs=L.XGRID, tilt=True, vtol=(1e-12, 1e-14)):
    """as lib1204.sample_state, the valley segment on the tilted chart (tilt=True). seg entries carry err and, for the valley, margin and nsteps."""
    S = L.load(path)
    M, nd = S["M"], S["nodes"]
    if corrupt is not None:
        xn, f = corrupt
        th = np.pi * np.arange(M) / M
        for node in nd:
            if abs(node["x"] - xn) < 1e-12:
                for key in ("p", "m", "a"):
                    node[key] = node[key] * f(th)
    mr = L.Marcher(S["D"], M, S["Delta"])
    P, Mm, A = (np.full((len(xs), M), np.nan) for _ in range(3))
    seg = []
    nwarn = 0
    for i in range(len(nd) - 1):
        x0, x1 = nd[i]["x"], nd[i + 1]["x"]
        if x0 < L.XMIN * 0.999 or x1 > L.XMAX * 1.001:
            continue
        sel = np.where((xs >= x0) & ((xs < x1) | ((xs <= x1) & (x1 >= L.XMAX * 0.999))))[0]
        if tilt and abs(x0 - VALLEY[0]) < 1e-12 and abs(x1 - VALLEY[1]) < 1e-12:
            inside = sel[(xs[sel] > x0) & (xs[sel] < x1)]
            Pv, Mv, Av, info = valley_march(S, i, xs[inside], mutate if mutate in ("nowarp", "noinvert") else "", vtol)
            nwarn += info["nwarn"]
            seg.append(dict(x0=x0, x1=x1, err=info["err"], margin=info["margin"], nsteps=info["nsteps"], valley=True))
            if Pv is not None:
                P[inside], Mm[inside], A[inside] = Pv, Mv, Av
                for j in sel:  # the node itself (x equal to x0 to rounding)
                    if j not in inside:
                        P[j], Mm[j], A[j] = nd[i]["p"], nd[i]["m"], nd[i]["a"]
            continue
        te = xs[sel]
        if len(te) == 0 or te[-1] < x1:
            te = np.concatenate([te, [x1]])
        y0 = np.concatenate([nd[i]["p"], nd[i]["m"], nd[i]["a"], nd[i]["c"]])
        with warnings.catch_warnings(record=True) as w, np.errstate(all="ignore"):
            warnings.simplefilter("always")
            sol = solve_ivp(mr.rhs, (x0, x1), y0, method="DOP853", t_eval=te, rtol=1e-12, atol=1e-14)
            nwarn += len(w)
        if not sol.success or sol.y.shape[1] != len(te) or not np.all(np.isfinite(sol.y)):
            seg.append(dict(x0=x0, x1=x1, err=float("inf")))
            continue
        Y = sol.y
        for t, j in enumerate(sel):
            P[j], Mm[j], A[j] = Y[:M, t], Y[M:2 * M, t], Y[2 * M:3 * M, t]
        n1 = nd[i + 1]
        err = max(np.abs(Y[:M, -1] - n1["p"]).max(), np.abs(Y[M:2 * M, -1] - n1["m"]).max(),
                  np.abs(Y[2 * M:3 * M, -1] - n1["a"]).max()) / max(np.abs(n1["p"]).max(), np.abs(n1["m"]).max(), 1.0)
        seg.append(dict(x0=x0, x1=x1, err=float(err)))
    return dict(D=S["D"], M=M, Delta=S["Delta"], p=P, m=Mm, a=A, seg=seg, nwarn=nwarn)
