"""#1204 steps 1 and 2: pulse height, widths and rescaled-profile collapse on stored low-D states (criteria.md of this folder).

State layout, marching equations and the half grid: see I1193-sprite/scripts/e1lib.py and march.py (copied, paths made arguments).
Fields on the half grid theta_j = pi j / M: p, m odd and antiperiodic over pi, a and c periodic over pi.
"""
import json
import os
import sys
import warnings

import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize

CODE = os.environ.get("CODE1204", os.path.expanduser("~/Source/choptuik-1204"))
sys.path.insert(0, os.path.join(CODE, "solver", "factored"))
from fseries import dmat_odd  # noqa: E402

XMIN, XMAX, NX = 0.0025, 0.3, 1800
XGRID = np.geomspace(XMIN, XMAX, NX)
LNX = np.log(XGRID)
FIELDS = ("absp", "absm", "am1", "e")
COMPS = {"absp": ("p",), "absm": ("m",), "am1": ("a",), "e": ("p", "m")}
T = 0.01


def load(path):
    z = np.load(path, allow_pickle=False)
    meta = json.loads(str(z["meta"]))
    M = meta["M"]
    K = len(meta["nodes"])
    zz = z["zh"] + z["zl"]
    nodes = []
    for b in range(K):
        o = 2 * M + 4 * M * b
        p, m, a, c = (zz[o + i * M:o + (i + 1) * M] for i in range(4))
        nodes.append(dict(x=meta["nodes"][b], p=p, m=m, a=a, c=c))
    return dict(D=meta["D"], M=M, Delta=float(zz[-1]), nodes=nodes, meta=meta)


class Marcher:
    def __init__(self, D, M, Delta, flip=False):
        self.n, self.M = D - 2.0, M
        self.om = (-1 if flip else 1) * 2 * np.pi / Delta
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


def sample_state(path, flip=False, xs=XGRID):
    """March each segment of the stored nodes in [XMIN, XMAX]; returns arrays p, m, a on xs x half grid, the per-segment
    relative error against the stored next node (check C1) and the number of rejected-stage warnings."""
    S = load(path)
    M, nd = S["M"], S["nodes"]
    mr = Marcher(S["D"], M, S["Delta"], flip)
    P, Mm, A = (np.full((len(xs), M), np.nan) for _ in range(3))
    seg = []
    nwarn = 0
    for i in range(len(nd) - 1):
        x0, x1 = nd[i]["x"], nd[i + 1]["x"]
        if x0 < XMIN * 0.999 or x1 > XMAX * 1.001:
            continue
        sel = np.where((xs >= x0) & ((xs < x1) | ((xs <= x1) & (x1 >= XMAX * 0.999))))[0]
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


def coefs(F, odd):
    """Fourier coefficients (cos/sin amplitudes folded into complex k = 0..M weights) of half-grid rows F (n x M) whose full
    period is concat(F, -F) (odd, antiperiodic) or concat(F, F) (even)"""
    M = F.shape[1]
    full = np.concatenate([F, -F if odd else F], axis=1)
    C = np.fft.rfft(full, axis=1) / (2 * M)
    if odd:
        C[:, 0::2] = 0.0
    else:
        C[:, 1::2] = 0.0
    w = np.full(M + 1, 2.0)
    w[0] = w[M] = 1.0
    return C * w


class Pulse:
    """Fields on XGRID x half grid, with an exact Fourier evaluator in theta and a cubic spline in ln x."""

    def __init__(self, D, M, p, m, a):
        self.D, self.M = D, M
        self.k = np.arange(M + 1)
        self.coef = {"p": coefs(p, True), "m": coefs(m, True), "a": coefs(a, False)}
        self.sp = {c: CubicSpline(LNX, self.coef[c], axis=0) for c in self.coef}
        self.thc = np.linspace(0.0, np.pi / 2, 2 * M + 1)

    def _cx(self, c, x):
        return self.sp[c](np.log(x))

    def comp_grid(self, c, xs, ths):
        E = np.exp(1j * np.outer(self.k, ths))
        return np.real(np.atleast_2d(self._cx(c, np.atleast_1d(xs))) @ E)

    def comp_pt(self, c, x, th):
        x, th = np.broadcast_arrays(np.atleast_1d(np.asarray(x, float)), np.atleast_1d(np.asarray(th, float)))
        return np.real(np.einsum("nk,nk->n", self._cx(c, x), np.exp(1j * th[:, None] * self.k[None, :])))

    @staticmethod
    def combine(name, c):
        if name == "absp":
            return np.abs(c["p"])
        if name == "absm":
            return np.abs(c["m"])
        if name == "am1":
            return c["a"] - 1.0
        return c["p"] ** 2 + c["m"] ** 2

    def field_pt(self, name, x, th):
        return self.combine(name, {c: self.comp_pt(c, x, th) for c in COMPS[name]})

    def field_grid(self, name, xs, ths):
        return self.combine(name, {c: self.comp_grid(c, xs, ths) for c in COMPS[name]})

    def coarse(self, name):
        E = np.exp(1j * np.outer(self.k, self.thc))
        return self.combine(name, {c: np.real(self.coef[c] @ E) for c in COMPS[name]})

    def slice_x(self, name, th, xs):
        E = np.exp(1j * self.k * th)
        c = {}
        for q in COMPS[name]:
            v = np.real(self.coef[q] @ E)
            c[q] = CubicSpline(LNX, v)(np.log(xs))
        return self.combine(name, c)

    def slice_th(self, name, x, ths):
        return self.field_grid(name, [x], ths)[0]


def _interval(s, f, i0, level):
    """contiguous index interval around i0 with f >= level; returns (lo, hi) crossing positions in s (linear), open flags"""
    n = len(f)
    i = i0
    while i > 0 and f[i - 1] >= level:
        i -= 1
    j = i0
    while j < n - 1 and f[j + 1] >= level:
        j += 1
    olo, ohi = i == 0, j == n - 1
    lo = s[0] if olo else s[i - 1] + (level - f[i - 1]) / (f[i] - f[i - 1]) * (s[i] - s[i - 1])
    hi = s[-1] if ohi else s[j] + (level - f[j]) / (f[j + 1] - f[j]) * (s[j + 1] - s[j])
    return lo, hi, i, j, olo or ohi


def _moment(s, f, i, j, level):
    g = np.maximum(f[i:j + 1] - level, 0.0)
    ss = s[i:j + 1]
    z = np.trapezoid(g, ss)
    if z <= 0:
        return float("nan")
    mu = np.trapezoid(g * ss, ss) / z
    return float(np.sqrt(np.trapezoid(g * (ss - mu) ** 2, ss) / z))


def measure(P, name, nth=None):
    """peak, height, FWHM and second-moment widths, baseline (criteria.md, pipeline 4-5)"""
    G = P.coarse(name)
    i, j = np.unravel_index(np.argmax(G), G.shape)
    x0 = np.array([LNX[i], P.thc[j]])
    dl, dt = LNX[1] - LNX[0], P.thc[1] - P.thc[0]
    simplex = np.array([x0, x0 + [dl, 0], x0 + [0, dt]])
    res = minimize(lambda v: -P.field_pt(name, np.exp(v[0]), v[1])[0], x0, method="Nelder-Mead",
                   options=dict(xatol=1e-9, fatol=1e-14, initial_simplex=simplex, maxiter=2000))
    xpk, thpk = float(np.exp(res.x[0])), float(res.x[1])
    h = float(P.field_pt(name, xpk, thpk)[0])
    out = dict(h=h, x_pk=xpk, th_pk=thpk, edge=bool(i in (0, NX - 1)))
    ths = thpk + np.linspace(-np.pi / 2, np.pi / 2, 16 * P.M + 1)
    fth = P.slice_th(name, xpk, ths)
    ic_th = int(np.argmin(np.abs(ths - thpk)))
    # baseline for variant S: minimum over a full period at x_pk
    b = float(fth.min())
    out["b"] = b
    xs = np.exp(np.linspace(LNX[0], LNX[-1], 20000))
    fx = P.slice_x(name, thpk, xs)
    ic_x = int(np.argmin(np.abs(xs - xpk)))
    for sfx, level in (("", h / 2), ("_S", b + (h - b) / 2)):
        lo, hi, a, bb, op = _interval(ths, fth, ic_th, level)
        out.update({"w_th" + sfx: float(hi - lo), "sig_th" + sfx: _moment(ths, fth, a, bb, level), "open_th" + sfx: bool(op)})
        lo, hi, a, bb, op = _interval(xs, fx, ic_x, level)
        out.update({"w_x" + sfx: float(hi - lo), "sig_x" + sfx: _moment(xs, fx, a, bb, level), "open_x" + sfx: bool(op)})
        out["open" + sfx] = bool(out["open_th" + sfx] or out["open_x" + sfx] or out["edge"])
    return out


def window(m, kind, mutate="", var="R"):
    """(ws_x, ws_th, xi range, eta range, validity half extent) of a measurement for the width kind 'fwhm' or 'sig' and variant R or S"""
    L = 1.0 if kind == "fwhm" else 2.0
    sfx = "" if var == "R" else "_S"
    wx, wt = (m["w_x" + sfx], m["w_th" + sfx]) if kind == "fwhm" else (m["sig_x" + sfx], m["sig_th" + sfx])
    if mutate == "swapw":
        wx, wt = wt, wx
    if mutate == "nowidth":
        wx, wt = 0.01, 0.5
    lo = -min(L, 0.98 * (m["x_pk"] - XMIN) / wx)
    hi = min(L, 0.98 * (XMAX - m["x_pk"]) / wx)
    em = min(L, 0.49 * np.pi / wt)
    return wx, wt, lo, hi, em


def profile(P, name, m, wx, wt, xi, eta, variant):
    R = P.field_grid(name, m["x_pk"] + wx * xi, m["th_pk"] + wt * eta)
    if variant == "S":
        return (R - m["b"]) / (m["h"] - m["b"])
    return R / m["h"]


def pair(Pa, ma, Pb, mb, name, kind, mutate=""):
    """sup and rms of the rescaled difference on the common window, 41 x 41, for variant R (widths at h/2) and S (widths of f - b);
    each with its own validity"""
    L = 1.0 if kind == "fwhm" else 2.0
    out = dict(valid=False, validS=False)
    for v in ("R", "S"):
        xa, ta, loa, hia, ema = window(ma, kind, mutate, v)
        xb, tb, lob, hib, emb = window(mb, kind, mutate, v)
        lo, hi, em = max(loa, lob), min(hia, hib), min(ema, emb)
        sfx = "" if v == "R" else "_S"
        ok = bool(lo <= -0.5 * L and hi >= 0.5 * L and em >= 0.5 * L and hi > lo and not ma["open" + sfx] and not mb["open" + sfx])
        out["valid" if v == "R" else "validS"] = ok
        if not ok:
            continue
        xi, eta = np.linspace(lo, hi, 41), np.linspace(-em, em, 41)
        d = profile(Pa, name, ma, xa, ta, xi, eta, v) - profile(Pb, name, mb, xb, tb, xi, eta, v)
        out["sup" + v], out["rms" + v] = float(np.abs(d).max()), float(np.sqrt(np.mean(d * d)))
        if v == "R":
            out.update(lo=float(lo), hi=float(hi), em=float(em))
    return out


def chain(pulses, Ds, name, kind="fwhm", mutate="", meas=None):
    """pairs of successive D (descending), measurements, and the r_k of each pair"""
    order = np.argsort(Ds)[::-1]
    if meas is None:
        meas = [measure(pulses[i], name) for i in range(len(pulses))]
    pairs = []
    for a, b in zip(order[:-1], order[1:]):
        ea, eb = Ds[a] - 3.0, Ds[b] - 3.0
        pr = pair(pulses[a], meas[a], pulses[b], meas[b], name, kind, mutate)
        pr.update(Da=float(Ds[a]), Db=float(Ds[b]), emid=float(np.sqrt(ea * eb)), lnr=float(np.log(ea / eb)))
        if pr["valid"]:
            pr["rR"] = pr["supR"] / pr["lnr"]
        if pr["validS"]:
            pr["rS"] = pr["supS"] / pr["lnr"]
        pairs.append(pr)
    return meas, pairs


def outcome(pairs, key="rR", t=T):
    """criteria.md outcome rule on the last three valid pairs (descending D order, so the last three listed)"""
    vk = "valid" if key == "rR" else "validS"
    last = [p for p in pairs[-3:] if p[vk]]
    allv = [p for p in pairs if p[vk] and p[key] > 0]
    if len(last) < 2 or len(allv) < 3:
        return "UNRESOLVED", None
    q = None
    if len(allv) >= 3:
        s = np.polyfit(np.log([p["emid"] for p in allv]), np.log([max(p[key], 1e-12) for p in allv]), 1)[0]
        q = float(s)
    r = [p[key] for p in last]
    if all(x < t for x in r):
        return "COLLAPSE", q
    if all(x >= t for x in r) and q <= 0.2:
        return "DRIFT", q
    return "CONVERGING", q


def accept_pair_of_chains(pH, pL, oH, oL, t=T, key="rR"):
    """criteria.md resolution rule: same class, and every r_k (all five pairs) agrees between H and L within max(T/2, 30%);
    a pair valid in one chain and not in the other fails it"""
    vk = "valid" if key == "rR" else "validS"
    if oH[0] != oL[0]:
        return False, "class differs (H %s, L %s)" % (oH[0], oL[0])
    for a, b in zip(pH, pL):
        if a[vk] != b[vk]:
            return False, "validity differs at %.4f-%.4f: H %s L %s" % (a["Da"], a["Db"], a[vk], b[vk])
        if a[vk] and abs(a[key] - b[key]) > max(t / 2, 0.3 * a[key]):
            return False, "r differs at %.4f-%.4f: H %.4g L %.4g" % (a["Da"], a["Db"], a[key], b[key])
    return True, "ok"


def laws(Ds, meas, keys=("h", "x_pk", "th_pk", "w_x", "w_th", "sig_x", "sig_th")):
    """slope s of log y against log(D - 3) over all D, the fits dropping the first or the last D (end spread), local slopes"""
    Ds = np.asarray(Ds, float)
    o = np.argsort(Ds)[::-1]
    le = np.log(Ds[o] - 3.0)
    out = {}
    for kq in keys:
        y = np.array([meas[i][kq] for i in o], float)
        if not np.all(np.isfinite(y)) or np.any(y <= 0):
            out[kq] = None
            continue
        ly = np.log(y)
        sl = lambda sel: float(np.polyfit(le[sel], ly[sel], 1)[0])  # noqa: E731
        n = len(y)
        s_all = sl(np.arange(n))
        ends = [sl(np.arange(1, n)), sl(np.arange(n - 1))]
        loc = [float((ly[i + 1] - ly[i]) / (le[i + 1] - le[i])) for i in range(n - 1)]
        out[kq] = dict(s=s_all, end_spread=float(max(ends) - min(ends)), local=loc,
                       power_law=bool(max(loc[-4:]) - min(loc[-4:]) <= 0.1))
    return out


def march_point(path, x, flip=False):
    """p, m, a on the half grid at one x, marched from the node at or below x (C2)"""
    S = load(path)
    M, nd = S["M"], S["nodes"]
    mr = Marcher(S["D"], M, S["Delta"], flip)
    i = max(j for j in range(len(nd) - 1) if nd[j]["x"] <= x)
    y0 = np.concatenate([nd[i]["p"], nd[i]["m"], nd[i]["a"], nd[i]["c"]])
    with np.errstate(all="ignore"):
        sol = solve_ivp(mr.rhs, (nd[i]["x"], x), y0, method="DOP853", rtol=1e-12, atol=1e-14)
    Y = sol.y[:, -1]
    return Y[:M], Y[M:2 * M], Y[2 * M:3 * M]


def fourier_pt(F, odd, th):
    return float(np.real(coefs(F[None, :], odd)[0] @ np.exp(1j * th * np.arange(F.shape[0] + 1))))
