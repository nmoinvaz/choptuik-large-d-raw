"""E1 helpers (#1193): stored states, series radii from coefficient decay, series sums at nodes.

Radius estimators on a sequence N_k > 0 (sup norm over the tau grid of a coefficient array):
  ds    Domb-Sykes: r_k = sqrt(N_k / N_(k-2)) = (1/rho)(1 + b/k) fitted linearly in 1/k on [klo, K]; 1/rho is the intercept.
        Two-step ratios, so a sign alternation of the singularity does not matter (the norm is of |Y_k|).
  ls3   log N_k = a + k log(1/rho) + (g-1) log k, least squares on [klo, K] (a root test with the algebraic factor kept).
  last  the last one-step ratio N_K / N_(K-1) (the plain ratio test).
All three are *estimators* of the nearest singularity's modulus; neither is a bound.
"""
import json
import numpy as np


def load(path):
    z = np.load(path, allow_pickle=False)
    meta = json.loads(str(z["meta"]))
    M = meta["M"]
    K = len(meta["nodes"])
    zz = z["zh"] + z["zl"]
    off = lambda b: 2 * M + 4 * M * b  # noqa: E731
    nodes = []
    for b in range(K):
        o = off(b)
        p, m, a, c = (zz[o + i * M:o + (i + 1) * M] for i in range(4))
        nodes.append(dict(x=meta["nodes"][b], p=p, m=m, a=a, c=c))
    return dict(D=meta["D"], M=M, p1=zz[:M], c0=zz[M:2 * M], mh=zz[off(K):off(K) + M], ah=zz[off(K) + M:off(K) + 2 * M],
                Delta=zz[-1], nodes=nodes, meta=meta)


def node_fields(nd):
    x = nd["x"]
    return {"U": nd["p"] + nd["m"], "V": (nd["p"] - nd["m"]) / x, "c": nd["c"], "X": 1 / nd["a"] ** 2 - 1}


def supnorm(Y):
    return np.max(np.abs(Y), axis=1)


def est_radius(N, klo, mutate=""):
    """Returns dict(ds, ls3, last, g_ds, g_ls3) for the radius rho of a sequence N[0..K] (scaled units)."""
    N = np.asarray(N, float)
    K = len(N) - 1
    k = np.arange(klo, K + 1)
    ok = np.all(N[k - 2] > 0) and np.all(N[k] > 0)
    if not ok or K - klo < 8:
        return dict(ds=np.nan, ls3=np.nan, last=np.nan, g_ds=np.nan, g_ls3=np.nan)
    r2 = np.sqrt(N[k] / N[k - 2])
    A = np.vstack([np.ones_like(k, float), 1.0 / k]).T
    if mutate == "ds_nokcorr":  # control: drop the 1/k term, i.e. the plain ratio
        inter, slope = np.mean(r2[-5:]), 0.0
    else:
        (inter, slope), *_ = np.linalg.lstsq(A, r2, rcond=None)
    B = np.vstack([np.ones_like(k, float), k.astype(float), np.log(k)]).T
    (a0, a1, a2), *_ = np.linalg.lstsq(B, np.log(N[k]), rcond=None)
    return dict(ds=1.0 / inter, ls3=float(np.exp(-a1)), last=float(N[K - 1] / N[K]), g_ds=1 + slope / inter, g_ls3=1 + a2)


def windows(N, fracs=(1 / 3, 1 / 2, 2 / 3), mutate=""):
    K = len(N) - 1
    out = []
    for f in fracs:
        out.append(est_radius(N, max(10, int(f * K)), mutate))
    return out


def eval_series(Y, t):
    """sum_k Y[k] t^k for t scalar (Horner)."""
    s = np.zeros(Y.shape[1], Y.dtype)
    for k in range(Y.shape[0] - 1, -1, -1):
        s = s * t + Y[k]
    return s


def term_profile(Y, t):
    """max over k of |Y_k| |t|^k, and the last term |Y_K| |t|^K, in sup norm"""
    k = np.arange(Y.shape[0])
    with np.errstate(over="ignore", under="ignore"):
        T = supnorm(Y) * np.abs(t) ** k
    return float(np.max(T)), float(T[-1])


def rel_err(a, b):
    return float(np.max(np.abs(a - b)) / np.max(np.abs(b)))
