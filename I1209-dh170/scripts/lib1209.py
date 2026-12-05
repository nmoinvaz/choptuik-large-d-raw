"""#1209 reader: the centre unknowns of a stored state, min over theta of c0, the centre series' radius, the fits and the verdict rules of criteria.md.

State layout (zh + zl): p1 (M), c0 (M), then K nodes of 4M (p, m, a, c), then mh, ah; the last entry is Delta. theta_j = pi j / M, c0 has period pi.
mutate: "gridmin" (grid minimum), "swapmax" (maximum), "wrongslice" (c0 read from the p1 slice), "shiftD" (D labels +0.002 in the fits), "radone" (one-step ratio).
"""
import json
import os
import sys

import numpy as np
from scipy.optimize import minimize_scalar

CODE = os.environ.get("CODE1209", os.path.expanduser("~/Source/choptuik-large-d"))
sys.path.insert(0, os.path.join(CODE, "solver"))
from dss import DSS  # noqa: E402

WINDOW = (3.020, 3.031)
KC = 16
RK = range(8, 15)


def read_state(path, mutate=""):
    z = np.load(path, allow_pickle=False)
    meta = json.loads(str(z["meta"]))
    M = meta["M"]
    zz = z["zh"] + z["zl"]
    p1 = zz[:M]
    c0 = zz[:M].copy() if mutate == "wrongslice" else zz[M:2 * M]
    cn0 = zz[2 * M + 3 * M:2 * M + 4 * M]
    return dict(D=meta["D"], M=M, Delta=float(zz[-1]), p1=p1, c0=c0, c_node0=cn0, x0=meta["nodes"][0], meta=meta)


LAYOUT_TOL = 1e-12


def centre(S):
    """DSS.centre_series on the stored p1 and c0 (odd, even extensions): (P, M, A, C) as lists over k of (1, 2M) arrays"""
    D = DSS(n=S["D"] - 2.0, N=2 * S["M"], Kc=KC)
    om = np.array([2 * np.pi / S["Delta"]])
    return D.centre_series(D.odd(S["p1"])[None], D.even(S["c0"])[None], om)


def layout_check(S, ser=None):
    """c(x0) = Sum_(k <= 16) C_k x0^k: the stored node-0 c against the centre series of the stored p1 and c0 (Amendment 2); (ok, worst difference, tolerance)"""
    M = S["M"]
    C = (ser if ser is not None else centre(S))[3]
    c = sum(C[k][0][:M] * S["x0"] ** k for k in range(KC + 1))
    d = float(np.abs(S["c_node0"] - c).max())
    return bool(d <= LAYOUT_TOL), d, LAYOUT_TOL


def trig_eval(c0, u):
    """the trigonometric interpolant of the M samples c0_j = f(u_j), u_j = 2 pi j / M (u = 2 theta), at the points u"""
    M = len(c0)
    F = np.fft.rfft(c0)
    k = np.arange(len(F))
    w = np.full(len(F), 2.0)
    w[0] = 1.0
    if M % 2 == 0:
        w[-1] = 1.0
    u = np.atleast_1d(u)
    return np.real(np.exp(1j * np.outer(u, k)) @ (w * F)) / M


def min_c0(c0, mutate=""):
    """(m, theta_min, m_grid): the minimum over theta of the interpolant, theta in [0, pi)"""
    M = len(c0)
    mgrid = float(c0.min())
    if mutate == "gridmin":
        return mgrid, np.pi * int(np.argmin(c0)) / M, mgrid
    if mutate == "swapmax":
        return float(c0.max()), np.pi * int(np.argmax(c0)) / M, mgrid
    n = 16 * M
    F = np.fft.rfft(c0)
    G = np.zeros(n // 2 + 1, dtype=complex)
    G[:len(F)] = F
    if M % 2 == 0:
        G[M // 2] *= 0.5
    fine = np.fft.irfft(G, n=n) * (n / M)
    l = int(np.argmin(fine))
    h = 2 * np.pi / n
    u0 = 2 * np.pi * l / n
    r = minimize_scalar(lambda u: float(trig_eval(c0, u)[0]), bounds=(u0 - h, u0 + h), method="bounded", options=dict(xatol=1e-13))
    u = float(r.x) % (2 * np.pi)
    return float(r.fun), u / 2, mgrid


def series_R(S, mutate="", ser=None):
    """(R, window range, n_k): n_k = max(sup|p_k|, sup|m_k|) of DSS.centre_series(odd(p1), even(c0), omega); R_k = (n_k / n_(k+2))^(1/2), k = 8 to 14, the median"""
    P, Mm, _, _ = ser if ser is not None else centre(S)
    nk = np.array([max(np.abs(P[k][0]).max(), np.abs(Mm[k][0]).max()) for k in range(KC + 1)])
    return radius_from_norms(nk, mutate)


def series_RC(S, mutate="", ser=None):
    """(R_C, window range, n_k) from n_k = sup|C_k|, even k = 8, 10, 12, 14 (C_k = 0 for odd k)"""
    C = (ser if ser is not None else centre(S))[3]
    nk = np.array([np.abs(C[k][0]).max() for k in range(KC + 1)])
    return radius_from_norms(nk, mutate, ks=(8, 10, 12, 14))


def radius_from_norms(nk, mutate="", ks=RK):
    with np.errstate(all="ignore"):
        if mutate == "radone":
            Rk = np.array([nk[k] / nk[k + 1] for k in ks])
        else:
            Rk = np.array([(nk[k] / nk[k + 2]) ** 0.5 for k in ks])
    if not np.all(np.isfinite(Rk)):
        return float("nan"), float("nan"), nk
    return float(np.median(Rk)), float(Rk.max() - Rk.min()), nk


# ---- fits ----
def variants(D, m, windows=(4, 5, 6, 8), mutate=""):
    """the fit-choice variants of criteria.md on points ascending in D: list of dict(family, w, D0, m30)"""
    D = np.asarray(D, float) + (0.002 if mutate == "shiftD" else 0.0)
    m = np.asarray(m, float)
    out = []
    for w in windows:
        if w > len(D):
            continue
        d, y = D[:w], m[:w]
        # lin: m = s D + b
        s, b = np.polyfit(d, y, 1)
        out.append(dict(family="lin", w=w, D0=(-b / s if s > 0 and -b / s < d[0] else None), m30=float(s * 3.030 + b)))
        s, b = np.polyfit(d, y * y, 1)
        v = s * 3.030 + b
        out.append(dict(family="sqrt", w=w, D0=(-b / s if s > 0 and -b / s < d[0] else None), m30=float(np.sqrt(v)) if v > 0 else 0.0))
        if w >= 4:
            u = d - d[0]
            g, bt, al = np.polyfit(u, y, 2)
            roots = np.roots([g, bt, al]) if abs(g) > 0 else (np.array([-al / bt]) if bt != 0 else np.array([]))
            roots = [float(r.real) for r in np.atleast_1d(roots) if abs(r.imag) < 1e-12 and r.real < 0]
            out.append(dict(family="quad", w=w, D0=(d[0] + max(roots)) if roots else None, m30=float(g * (3.030 - d[0]) ** 2 + bt * (3.030 - d[0]) + al)))
    return out


def in_window(D0):
    return D0 is not None and WINDOW[0] <= D0 < WINDOW[1]


def chart_like(V, m_low):
    return not any(in_window(v["D0"]) for v in V) and all(v["m30"] >= 0.5 * m_low for v in V)


def phys_like(V):
    return len(V) > 0 and all(in_window(v["D0"]) for v in V)


def classify(Dp, mp_, Vp, Vs, ms_low, dM):
    """the verdict of criteria.md (with Amendment 1): returns (class, reasons list). Dp, mp_ ascending; Vp, Vs the 12 and 9 variants; dM the M-pair differences {D: relative}"""
    why = []
    steps = np.diff(mp_[:6])
    inc = bool(np.all(steps > 0))
    for i, st in enumerate(steps):
        Dn = Dp[i + 1]
        pairs = [v for dd, v in dM.items() if abs(dd - Dn) < 1e-9]
        if pairs and st <= pairs[0] * mp_[i + 1]:
            inc = False
            why.append("step into D %.5f (%.3e) not above its M-pair difference" % (Dn, st))
    p, c = phys_like(Vp), chart_like(Vp, mp_[0])
    sec_chart = chart_like(Vs, ms_low) if Vs else False
    cls = "PHYSICAL" if (inc and p and not sec_chart) else "CHARTS" if c else "UNDECIDED"
    if not inc:
        why.append("m does not rise with D over the lowest 6")
    if p and sec_chart:
        why.append("the secondary series gives CHART'S")
    cap = any(v > 1e-3 for v in dM.values())
    if cap and cls != "UNDECIDED":
        sec = "PHYSICAL" if phys_like(Vs) else "CHARTS" if (Vs and chart_like(Vs, ms_low)) else "mixed"
        if sec != cls:
            why.append("M-pair difference above 1e-3 and the secondary is %s: capped" % sec)
            cls = "UNDECIDED"
    return cls, why
