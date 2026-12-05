"""g(D) above the sonic closing from stored states: march the x equations of hp/src/model.rs between stored nodes in float64
and take g = min over x and theta of (c - x).  Own implementation (the equations of the model.rs header), not I1193's march.py.

    march_g.py STATE.npz [STATE.npz ...] --out results/g_above.jsonl [--mutate dD] [--x0 0.005] [--x1 0.05]

Two minima are recorded per state: "grid" (smallest c - x over the M theta grid points and the x samples) and "cont"
(c interpolated between grid points by zero-padded trigonometric interpolation, as hp/sonic_valley.py does), each with a
parabolic refinement in x through three samples.  End mismatch: the marched node state against the stored next node (the
check); --mutate dD runs the equations at D + dD (the control: the mismatch must exceed 1e-6).

A state is the npz of hp: zh + zl = [p1 (M), c0 (M), nodes (4M each: p, m, a, c), mh (M), ah (M), Delta]; meta['nodes'].
"""
import argparse
import json
import os
import sys
import time

import numpy as np
import warnings
warnings.filterwarnings("ignore", category=RuntimeWarning)
from scipy.integrate import solve_ivp


def dmat_odd(M):
    """folded d/dtheta of an odd field on the half grid of N = 2M points (the matrix of hp/python/hpkernel/driver.py), vectorized"""
    N = 2 * M
    i = np.arange(M)[:, None]
    j = np.arange(M)[None, :]
    D = np.zeros((M, M))
    for jj, sgn in ((j, 1.0), (j + M, -1.0)):
        d = i - jj
        with np.errstate(divide="ignore", invalid="ignore"):
            v = np.where(d != 0, sgn * 0.5 * (-1.0) ** (d % 2) / np.tan(d * np.pi / N), 0.0)
        D += v
    return D


def load_state(path):
    z = np.load(path, allow_pickle=False)
    meta = json.loads(str(z["meta"]))
    M = meta["M"]
    zz = z["zh"].astype(np.longdouble) + z["zl"].astype(np.longdouble)
    zz = zz.astype(np.float64)
    nodes = meta["nodes"]
    K = len(nodes)
    out = []
    for b in range(K):
        o = 2 * M + 4 * M * b
        out.append(dict(x=nodes[b], p=zz[o:o + M], m=zz[o + M:o + 2 * M], a=zz[o + 2 * M:o + 3 * M], c=zz[o + 3 * M:o + 4 * M]))
    return dict(D=float(meta["D"]), M=M, Delta=float(zz[-1]), nodes=out, meta=meta)


def cont_min(c, pad=32):
    """(min, index) of an even field on the half grid by zero-padded trigonometric interpolation (as hp/sonic_valley.py)"""
    M = len(c)
    C = np.fft.rfft(c)
    Np = M * pad
    Cp = np.zeros(Np // 2 + 1, complex)
    Cp[:len(C)] = C
    if M % 2 == 0:
        Cp[M // 2] *= 0.5
    f = np.fft.irfft(Cp, n=Np) * pad
    j = int(np.argmin(f))
    fm, f0, fp = f[j - 1], f[j], f[(j + 1) % Np]
    den = fm - 2 * f0 + fp
    dj = 0.5 * (fm - fp) / den if den > 0 else 0.0
    return float(f0 - 0.25 * (fm - fp) * dj), (j + dj) / pad


class Marcher:
    def __init__(self, D, M, Delta, mutate_dD=0.0):
        self.n = (D + mutate_dD) - 2.0
        self.M = M
        self.om = 2 * np.pi / Delta
        self.Dm = dmat_odd(M)

    def rhs(self, x, y):
        M, n, om = self.M, self.n, self.om
        p, m, a, c = y[:M], y[M:2 * M], y[2 * M:3 * M], y[3 * M:]
        G = (n - 1) * c * (a * a - 1)
        s = 0.5 * n * c * (p + m)
        dp = (-om * x * (self.Dm @ p) + G * p - c * p + s) / (x * (x - c))
        dm = (-om * x * (self.Dm @ m) - G * m + c * m - s) / (x * (x + c))
        da = (a * (p * p + m * m) + (n - 1) * (a - a ** 3)) / (2 * x)
        dc = G / x
        return np.concatenate([dp, dm, da, dc])


def march_segment(mr, nd0, nd1, dx, rtol=1e-12, atol=1e-14):
    x0, x1 = nd0["x"], nd1["x"]
    ns = max(int(np.ceil((x1 - x0) / dx)), 3)
    xs = np.linspace(x0, x1, ns + 1)
    y0 = np.concatenate([nd0["p"], nd0["m"], nd0["a"], nd0["c"]])
    t0 = time.time()
    sol = solve_ivp(mr.rhs, (x0, x1), y0, method="DOP853", t_eval=xs, rtol=rtol, atol=atol)
    if not sol.success or sol.y.shape[1] != len(xs):
        return dict(finite=False, msg=sol.message, nfev=int(sol.nfev))
    M = mr.M
    C = sol.y[3 * M:, :]
    gap_g = C - xs[None, :]
    gx = gap_g.min(axis=0)
    gi = gap_g.argmin(axis=0)
    cm = np.array([cont_min(C[:, k])[0] for k in range(len(xs))]) - xs
    out = dict(finite=bool(np.all(np.isfinite(sol.y))), nfev=int(sol.nfev), seconds=time.time() - t0)
    for name, v in (("grid", gx), ("cont", cm)):
        k = int(np.argmin(v))
        val, xv = float(v[k]), float(xs[k])
        if 0 < k < len(xs) - 1:  # parabola through three samples in x
            fm, f0, fp = v[k - 1], v[k], v[k + 1]
            den = fm - 2 * f0 + fp
            if den > 0:
                dk = 0.5 * (fm - fp) / den
                val, xv = float(f0 - 0.25 * (fm - fp) * dk), float(xs[k] + dk * (xs[1] - xs[0]))
        out[name] = val
        out[name + "_x"] = xv
    out["grid_i"] = int(gi[int(np.argmin(gx))])
    end = sol.y[:, -1]
    ref = np.concatenate([nd1["p"], nd1["m"], nd1["a"], nd1["c"]])
    out["end_mismatch_rel"] = float(np.max(np.abs(end - ref)) / max(np.max(np.abs(ref)), 1e-300))
    out["end_mismatch_abs"] = float(np.max(np.abs(end - ref)))
    return out


def one_state(path, x0, x1, dx_valley, mutate):
    s = load_state(path)
    mr = Marcher(s["D"], s["M"], s["Delta"], mutate)
    nodes = s["nodes"]
    xs_nodes = [nd["x"] for nd in nodes]
    res = []
    for b in range(len(nodes) - 1):
        if nodes[b]["x"] < x0 - 1e-12 or nodes[b + 1]["x"] > x1 + 1e-12:
            continue
        dx = dx_valley if nodes[b]["x"] >= 0.0099 else 0.0005
        r = march_segment(mr, nodes[b], nodes[b + 1], dx)
        r.update(seg=b, x0=nodes[b]["x"], x1=nodes[b + 1]["x"])
        res.append(r)
    node_gaps = [float(np.min(nd["c"]) - nd["x"]) for nd in nodes]
    ok = [r for r in res if r.get("finite")]
    best = min(ok, key=lambda r: r["cont"]) if ok else None
    out = dict(state=os.path.basename(path), D=s["D"], M=s["M"], Delta=s["Delta"], mutate_dD=mutate,
               segments=res, node_gap_min=min(node_gaps[1:-1]))
    if best:
        out.update(g_grid=min(r["grid"] for r in ok), g_cont=best["cont"], x_cont=best["cont_x"], seg_best=best["seg"],
                   end_mismatch_rel_max=max(r["end_mismatch_rel"] for r in ok), all_finite=len(ok) == len(res))
    return out


def _w(args):
    return one_state(*args)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("states", nargs="+")
    ap.add_argument("--out", required=True)
    ap.add_argument("--mutate", type=float, default=0.0)
    ap.add_argument("--x0", type=float, default=0.005)
    ap.add_argument("--x1", type=float, default=0.05)
    ap.add_argument("--dx", type=float, default=1e-5)
    ap.add_argument("--procs", type=int, default=1)
    a = ap.parse_args()
    jobs = [(p, a.x0, a.x1, a.dx, a.mutate) for p in a.states]
    if a.procs > 1:
        import multiprocessing as mp
        with mp.get_context("spawn").Pool(a.procs) as pool:
            it = pool.imap_unordered(_w, jobs)
            with open(a.out, "a") as f:
                for r in it:
                    f.write(json.dumps(r) + "\n")
                    f.flush()
                    print(r["state"], "D", r["D"], "g_grid", r.get("g_grid"), "g_cont", r.get("g_cont"), "mismatch", r.get("end_mismatch_rel_max"), flush=True)
    else:
        with open(a.out, "a") as f:
            for j in jobs:
                r = _w(j)
                f.write(json.dumps(r) + "\n")
                f.flush()
                print(r["state"], "D", r["D"], "g_grid", r.get("g_grid"), "g_cont", r.get("g_cont"), "mismatch", r.get("end_mismatch_rel_max"), flush=True)
