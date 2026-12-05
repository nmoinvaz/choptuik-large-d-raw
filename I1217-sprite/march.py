"""#1217 marcher: one segment of hp's equations (x chart, or the tilted valley chart) for the background and a set of tangent columns.

Equations (hp/src/model.rs header; solver/dss.py docstring; I1153-mac/probes/p2_tilt_segment.py for the chart), n = D - 2, G = (n-1) c (a^2 - 1):
  x = xi + h(theta) beta(xi);  X_xi = 1 + h beta',  X_th = h' beta
  c_xi = X_xi G / X,   a_xi = X_xi H / (2 X),   H = a (p^2 + m^2) + (n-1)(a - a^3)
  p_xi = X_xi Rp / (X (X - c - omega X_th)),   Rp = -omega X p_th + G p - c p + (n/2) c (p + m)
  m_xi = X_xi Rm / (X (X + c - omega X_th)),   Rm = -omega X m_th - G m + c m - (n/2) c (p + m)
The tangent columns obey the analytic linearization of these (written out in `rhs`). Real arithmetic; d/dtheta by FFT on N' points of the full
period (N' <= N = 2M; the stored fields are truncated spectrally to N'). No tilt (A = 0): X = xi, the x chart.
"""
import numpy as np
from scipy.integrate import solve_ivp

import lib1217 as L


def trunc(f, Np):
    """spectral truncation of a real periodic array (..., N) to Np points"""
    N = f.shape[-1]
    if Np == N:
        return f.copy()
    F = np.fft.rfft(f, axis=-1)[..., :Np // 2 + 1]
    F = F.copy()
    F[..., -1] = F[..., -1].real  # the new Nyquist
    return np.fft.irfft(F, n=Np, axis=-1) * (Np / N)


def tilt_profile(M, xa, c_a, A, kappa, iv):
    """h and h' = dh/dtheta on the full grid of 2M points (pilot.py tilt_chart on the half grid, extended with period pi)"""
    N = 2 * M
    th = np.pi * np.arange(N) / M
    phi = np.exp(kappa * (np.cos(2 * (th - th[iv])) - 1))
    hp_ = A * (phi - phi.mean())
    k = np.fft.fftfreq(N, d=1.0 / N)
    k[N // 2] = 0.0
    hk = np.fft.fft(hp_)
    with np.errstate(divide="ignore", invalid="ignore"):
        h = np.real(np.fft.ifft(np.where(k != 0, hk / (1j * k), 0.0)))
    return h, hp_


class Segment:
    def __init__(self, omega, n, xa, xb, Np, h=None, hp_=None, mutate=""):
        self.omega, self.n, self.xa, self.xb, self.Np, self.mutate = omega, n, xa, xb, Np, mutate
        self.L = xb - xa
        self.h = np.zeros(Np) if h is None else h
        self.hp = np.zeros(Np) if hp_ is None else hp_
        k = np.fft.rfftfreq(Np, d=1.0 / Np)
        k[-1] = 0.0
        self.ik = 1j * k
        self.fev = 0
        self.margin = np.inf

    def dth(self, f):
        return np.fft.irfft(self.ik * np.fft.rfft(f, axis=-1), n=self.Np, axis=-1)

    def rhs_bg_tan(self, xi, y, B):
        self.fev += 1
        Np, n, om = self.Np, self.n, self.omega
        Y = y.reshape(B, 4, Np)
        p, m, a, c = Y[0]
        s = (xi - self.xa) / self.L
        beta, dbeta = 16 * s * s * (1 - s) ** 2, 32 * s * (1 - s) * (1 - 2 * s) / self.L
        X = xi + self.h * beta
        Xxi = 1 + self.h * dbeta
        chart = om * self.hp * beta
        if self.mutate == "nochart":
            chart = 0.0 * chart
        G = (n - 1) * c * (a * a - 1)
        H = a * (p * p + m * m) + (n - 1) * (a - a ** 3)
        cp, cm = X - c - chart, X + c - chart
        self.margin = min(self.margin, float((-cp).min()))
        pth, mth = self.dth(p), self.dth(m)
        pterm = c * p / X if self.mutate != "dropcp" else 0.0 * p
        Rp = -om * X * pth + G * p - pterm * X + 0.5 * n * c * (p + m)
        Rm = -om * X * mth - G * m + c * m - 0.5 * n * c * (p + m)
        out = np.empty_like(Y)
        f = Xxi / X
        out[0, 0] = f * Rp / cp
        out[0, 1] = f * Rm / cm
        out[0, 2] = f * H / 2
        out[0, 3] = f * G
        if B > 1:
            q, r, sa, t = Y[1:, 0], Y[1:, 1], Y[1:, 2], Y[1:, 3]
            dG = (n - 1) * (t * (a * a - 1) + 2 * c * a * sa)
            dH = sa * (p * p + m * m) + 2 * a * (p * q + m * r) + (n - 1) * (1 - 3 * a * a) * sa
            qth, rth = self.dth(q), self.dth(r)
            pm = p + m
            dpm = q + r
            dRp = -om * X * qth + dG * p + G * q - (t * p + c * q) + 0.5 * n * (t * pm + c * dpm)
            dRm = -om * X * rth - dG * m - G * r + (t * m + c * r) - 0.5 * n * (t * pm + c * dpm)
            tdrop = 0.0 if self.mutate == "dropdc" else 1.0
            out[1:, 0] = f * (dRp / cp + tdrop * Rp * t / cp ** 2)
            out[1:, 1] = f * (dRm / cm - Rm * t / cm ** 2)
            out[1:, 2] = f * dH / 2
            out[1:, 3] = f * dG
        return out.reshape(-1)

    def run(self, bg0, V0, rtol=1e-11, atol_rel=1e-13, max_step=np.inf):
        """bg0 (4, Np), V0 (d, 4, Np) -> (bg_end, V_end, info)"""
        d = V0.shape[0]
        B = 1 + d
        y0 = np.concatenate([bg0.reshape(1, -1), V0.reshape(d, -1)], axis=0)
        scale = np.concatenate([[np.abs(bg0).max()], np.abs(V0).reshape(d, -1).max(axis=1)])
        atol = (atol_rel * np.maximum(scale, 1e-300))[:, None] * np.ones((1, 4 * self.Np))
        atol[0] = 1e-14 * max(1.0, np.abs(bg0).max())
        self.fev = 0
        self.margin = np.inf
        sol = solve_ivp(lambda xi, y: self.rhs_bg_tan(xi, y, B), (self.xa, self.xb), y0.reshape(-1), method="DOP853", rtol=rtol,
                        atol=atol.reshape(-1), max_step=max_step)
        yb = sol.y[:, -1].reshape(B, 4, self.Np)
        return yb[0], yb[1:], dict(status=int(sol.status), steps=int(len(sol.t) - 1), fev=self.fev, margin=self.margin,
                                   finite=bool(np.all(np.isfinite(yb))))
