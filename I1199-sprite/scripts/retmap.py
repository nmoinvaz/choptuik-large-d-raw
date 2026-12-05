"""Characteristic return map (#1202 steps 2-3). The ingoing radial null rays obey  dx/dtheta = (x - c(x, theta))/omega  (derivation and sympy check:
solver/lowd_sonic/derive_characteristics.py; theta = omega tau, omega = 2 pi / Delta, c = alpha / a). c has period pi in theta (p, m are odd under
theta -> theta + pi, a and c even), so the metric's self-similarity is theta -> theta + pi; hp's Delta is the period of the scalar field, and the
map over 2 pi is the square of the map over pi.

In the warped chart x = xi + h(theta) beta(xi) of #1153 on [0.01, 0.02] the ray is  d xi / d theta = [(x - c)/omega - h' beta] / (1 + h beta'),  and
outside it xi = x. c(xi, theta) comes from `retmap_data.py` (hp's equations marched from the stored nodes). Between grid points: cubic spline in
xi (all theta columns), trigonometric interpolation in theta (period pi, M points)."""
import json

import numpy as np
from scipy.integrate import solve_ivp

XA, XB = 0.01, 0.02


def beta(xi):
    u = (xi - XA) / (XB - XA)
    if 0.0 < u < 1.0:
        return 16 * u * u * (1 - u) ** 2, 32 * u * (1 - u) * (1 - 2 * u) / (XB - XA)
    return 0.0, 0.0


class Trig:
    """real function of period pi on the half grid theta_j = pi j / M"""

    def __init__(self, f):
        M = len(f)
        self.M = M
        F = np.fft.rfft(f) / M
        self.F = F
        k = np.arange(len(F))
        self.w = np.where((k == 0) | (k == M // 2), 1.0, 2.0) * (1.0 + 0j)
        self.w[M // 2] = 1.0
        self.k2 = 2.0 * k
        self.Fw = F * self.w

    def __call__(self, th):
        return float(np.real(np.sum(self.Fw * np.exp(1j * self.k2 * th))))


class CField:
    def __init__(self, xi, C, h, hp, om, mutate=""):
        self.xi = np.asarray(xi)
        self.C = np.asarray(C)
        self.M = self.C.shape[1]
        self.om = om
        self.h = Trig(h) if np.any(h) else None
        self.hp = Trig(hp) if np.any(hp) else None
        from scipy.interpolate import CubicSpline
        cs = CubicSpline(self.xi, self.C, axis=0)
        self.c3, self.c2, self.c1, self.c0 = cs.c  # each (n-1, M)
        self.mutate = mutate
        # trig interpolation of c at theta from the row at xi: precompute weights lazily
        k = np.arange(self.M // 2 + 1)
        self.k2 = 2.0 * k
        self.w = np.where((k == 0) | (k == self.M // 2), 1.0, 2.0)

    def row(self, xi):
        i = min(max(int(np.searchsorted(self.xi, xi) - 1), 0), len(self.xi) - 2)
        t = xi - self.xi[i]
        return ((self.c3[i] * t + self.c2[i]) * t + self.c1[i]) * t + self.c0[i]

    def c(self, xi, th):
        F = np.fft.rfft(self.row(xi))  # unnormalized
        return float(np.real(np.sum(self.w * F * np.exp(1j * self.k2 * th))) / self.M)

    def x_of(self, xi, th):
        be, dbe = beta(xi)
        if self.h is None or be == 0.0:
            return xi, 1.0, 0.0
        return xi + self.h(th) * be, 1.0 + self.h(th) * dbe, self.hp(th) * be

    def rhs(self, th, y):
        xi = y[0]
        x, xx, xt = self.x_of(xi, th)
        c = self.c(xi, th)
        s = (x - c) / self.om
        if self.mutate == "sign":
            s = -s
        elif self.mutate == "omega":
            s = s / 1.1
        return [(s - xt) / xx]

    def xi_of_x(self, x, th):
        if self.h is None or not (XA < x < XB):
            return x
        lo, hi = XA, XB
        for _ in range(80):  # x_xi > 0 on the segment: bisection on a monotone map
            mid = 0.5 * (lo + hi)
            if self.x_of(mid, th)[0] < x:
                lo = mid
            else:
                hi = mid
        return 0.5 * (lo + hi)


def orbit(F, x0, th0, direction, periods=(np.pi, 2 * np.pi), rtol=1e-10, atol=1e-13):
    """x at th0 + direction * period for each period; nan where the ray left the grid (axis: xi < xi_min; horizon side) before"""
    xi0 = F.xi_of_x(x0, th0)
    P = max(periods)
    lo, hi = F.xi[0] * 1.0000001, F.xi[-1] * 0.9999999

    def ev_lo(th, y):
        return y[0] - lo

    def ev_hi(th, y):
        return hi - y[0]

    ev_lo.terminal = ev_hi.terminal = True
    t_eval = [th0 + direction * p for p in periods]
    sol = solve_ivp(F.rhs, (th0, th0 + direction * P), [xi0], method="DOP853", rtol=rtol, atol=atol, events=(ev_lo, ev_hi), t_eval=t_eval)
    ys = np.asarray(sol.y)
    ny = ys.shape[1] if ys.ndim == 2 else 0
    out = []
    for i, p in enumerate(periods):
        out.append(F.x_of(ys[0, i], t_eval[i])[0] if i < ny else np.nan)
    hit = None
    if sol.status == 1:
        te = sol.t_events[0] if len(sol.t_events[0]) else sol.t_events[1]
        hit = ("axis" if len(sol.t_events[0]) else "horizon", float(te[-1] - th0))
    return out, hit


def scan(F, x0s, phases, directions=(1, -1), periods=(np.pi, 2 * np.pi)):
    """drift x(th0 + d P) - x0 for each x0, phase, direction, period: array (ndir, nphase, nx, nper), and hit info"""
    nd, npz, nx, npp = len(directions), len(phases), len(x0s), len(periods)
    R = np.full((nd, npz, nx, npp), np.nan)
    hits = {}
    for a, d in enumerate(directions):
        for b, th0 in enumerate(phases):
            for i, x0 in enumerate(x0s):
                xs, hit = orbit(F, x0, th0, d, periods)
                R[a, b, i, :] = np.array(xs) - x0
                if hit:
                    hits[(a, b, i)] = hit
    return R, hits
