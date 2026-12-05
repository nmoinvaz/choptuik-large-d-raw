"""g(D) below the sonic closing from the converged tilted-chart states (#1153): the valley segment marched in float64 in the
tilted variable xi, x = xi + h(theta) beta(xi), the equations of the docstring of raw I1153-mac/probes/p2_tilt_segment.py
(re-derived here from hp/src/model.rs by u_x = u_xi / x_xi, u_th|x = u_th|xi - x_th u_x; own code).

    tilt_g.py STATE.npz [...] --out results/g/g_below.jsonl [--A 1.45e-3] [--kappa 5.5] [--mutate none|nochart|shiftD]

g = min over (xi, theta) of c - x, with x = xi + h beta evaluated per theta.  "grid": over the 2M grid angles only (what hp's
`gap_min` records, on hp's plan); "cont": c - x interpolated between the grid angles by zero-padded trigonometric interpolation
(the same as above the closing), parabola-refined in xi.  margin = min (c - x + omega x_th) (must stay > 0).
End mismatch: the marched node state against the stored next node (a check, relative to each field's largest value).
Controls: --mutate=nochart drops omega x_th from both transport coefficients (must not reproduce the node); --mutate=shiftD
runs the equations at D + 1e-4 (must fail the end check).
"""
import argparse
import json
import os
import time
import warnings

import numpy as np
from scipy.integrate import solve_ivp

warnings.filterwarnings("ignore", category=RuntimeWarning)


def load_state(path):
    z = np.load(path, allow_pickle=False)
    meta = json.loads(str(z["meta"]))
    zz = (z["zh"].astype(np.longdouble) + z["zl"].astype(np.longdouble)).astype(np.float64)
    return zz, meta


def cont_min_full(f, pad=16):
    """min of a periodic field on the full grid (N samples of one period 2 pi) by zero-padded trigonometric interpolation"""
    N = len(f)
    F = np.fft.rfft(f)
    Np = N * pad
    Fp = np.zeros(Np // 2 + 1, complex)
    Fp[:len(F)] = F
    if N % 2 == 0:
        Fp[N // 2] *= 0.5
    g = np.fft.irfft(Fp, n=Np) * pad
    j = int(np.argmin(g))
    fm, f0, fp = g[j - 1], g[j], g[(j + 1) % Np]
    den = fm - 2 * f0 + fp
    dj = 0.5 * (fm - fp) / den if den > 0 else 0.0
    return float(f0 - 0.25 * (fm - fp) * dj)


def run(path, A, kappa, mutate, rtol=1e-12, dxi=1e-5):
    zz, meta = load_state(path)
    M, nodes, D = meta["M"], list(meta["nodes"]), meta["D"]
    segs = meta["segs"]
    b = max(range(len(nodes) - 1), key=lambda i: len(segs[i]))  # the valley's segment: the densest plan segment
    xa, xb = nodes[b], nodes[b + 1]
    Dm = D + (1e-4 if mutate == "shiftD" else 0.0)
    n, Delta = Dm - 2.0, float(zz[-1])
    om = 2 * np.pi / Delta
    N = 2 * M
    th = np.pi * np.arange(N) / M
    k = np.fft.fftfreq(N, d=1.0 / N)
    k[N // 2] = 0.0

    def dth(f):
        return np.real(np.fft.ifft(1j * k * np.fft.fft(f)))

    def node(i):
        o = 2 * M + 4 * M * i
        p, m_, a, c = zz[o:o + 4 * M].reshape(4, M)
        return np.concatenate([p, -p]), np.concatenate([m_, -m_]), np.concatenate([a, a]), np.concatenate([c, c])

    p0, m0, a0, c0 = node(b)
    p1, m1, a1, c1 = node(b + 1)
    iv = int(np.argmin(c0[:M] - xa))
    thv = th[iv]
    phi = np.exp(kappa * (np.cos(2 * (th - thv)) - 1))
    hp_ = A * (phi - phi.mean())
    with np.errstate(divide="ignore", invalid="ignore"):
        h = np.real(np.fft.ifft(np.where(k != 0, np.fft.fft(hp_) / (1j * k), 0.0)))
    L = xb - xa

    def geom(xi):
        s = (xi - xa) / L
        beta, dbeta = 16 * s * s * (1 - s) ** 2, 32 * s * (1 - s) * (1 - 2 * s) / L
        return beta, dbeta

    def rhs(xi, y):
        p, m_, a, c = y.reshape(4, N)
        beta, dbeta = geom(xi)
        x = xi + h * beta
        xxi, xth = 1 + h * dbeta, hp_ * beta
        G = (n - 1) * (c * a * a - c)
        H = a * (p * p + m_ * m_) + (n - 1) * (a - a ** 3)
        chart = 0.0 if mutate == "nochart" else om * xth
        cp, cm = x - c - chart, x + c - chart
        dp = xxi * (-om * x * dth(p) + G * p - c * p + 0.5 * n * c * (p + m_)) / (x * cp)
        dm = xxi * (-om * x * dth(m_) - G * m_ + c * m_ - 0.5 * n * c * (p + m_)) / (x * cm)
        return np.concatenate([dp, dm, xxi * H / (2 * x), xxi * G / x])

    y0 = np.concatenate([p0, m0, a0, c0])
    xis = np.linspace(xa, xb, int(round(L / dxi)) + 1)
    t0 = time.time()
    sol = solve_ivp(rhs, (xa, xb), y0, method="DOP853", t_eval=xis, rtol=rtol, atol=1e-3 * rtol)
    rec = dict(state=os.path.basename(path), D=D, M=M, A=A, kappa=kappa, mutate=mutate, segment=[xa, xb], theta_v=float(thv),
               nfev=int(sol.nfev), status=int(sol.status), seconds=round(time.time() - t0, 1))
    if sol.y.shape[1] != len(xis) or not np.all(np.isfinite(sol.y)):
        rec.update(finite=False, msg=sol.message)
        return rec
    gx, gc, mg = [], [], []
    for xi, y in zip(xis, sol.y.T):
        p, m_, a, c = y.reshape(4, N)
        beta, _ = geom(xi)
        f = c - (xi + h * beta)
        gx.append(f.min())
        gc.append(cont_min_full(f))
        mg.append(np.min(f + om * hp_ * beta))
    gx, gc, mg = np.array(gx), np.array(gc), np.array(mg)
    for name, v in (("grid", gx), ("cont", gc)):
        kk = int(np.argmin(v))
        val, xiv = float(v[kk]), float(xis[kk])
        if 0 < kk < len(xis) - 1:
            fm, f0, fp = v[kk - 1], v[kk], v[kk + 1]
            den = fm - 2 * f0 + fp
            if den > 0:
                dk = 0.5 * (fm - fp) / den
                val, xiv = float(f0 - 0.25 * (fm - fp) * dk), float(xis[kk] + dk * (xis[1] - xis[0]))
        rec[name], rec[name + "_xi"] = val, xiv
    yb = sol.y[:, -1].reshape(4, N)
    rel = {nm: float(np.abs(got - want).max() / np.abs(want).max()) for nm, got, want in zip("pmac", yb, (p1, m1, a1, c1))}
    rec.update(finite=True, margin_min=float(mg.min()), end_rel=rel, end_rel_max=max(rel.values()),
               hmax=float(np.abs(h).max()), n_xi=len(xis))
    return rec


def _w(args):
    return run(*args)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("states", nargs="+")
    ap.add_argument("--out", required=True)
    ap.add_argument("--A", type=float, default=1.45e-3)
    ap.add_argument("--kappa", type=float, default=5.5)
    ap.add_argument("--mutate", default="none")
    ap.add_argument("--procs", type=int, default=1)
    a = ap.parse_args()
    jobs = [(p, a.A, a.kappa, a.mutate) for p in a.states]
    if a.procs > 1:
        import multiprocessing as mp
        with mp.get_context("spawn").Pool(a.procs) as pool, open(a.out, "a") as f:
            for r in pool.imap_unordered(_w, jobs):
                f.write(json.dumps(r) + "\n")
                f.flush()
                print(r["state"], r.get("grid"), r.get("cont"), r.get("margin_min"), r.get("end_rel_max"), r["seconds"], flush=True)
    else:
        with open(a.out, "a") as f:
            for j in jobs:
                r = _w(j)
                f.write(json.dumps(r) + "\n")
                f.flush()
                print(r["state"], r.get("grid"), r.get("cont"), r.get("margin_min"), r.get("end_rel_max"), r["seconds"], flush=True)
