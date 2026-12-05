"""The states of #1196, their valley data and the node-or-march getter (reuses #1193's marcher and its results)."""
import json
import sys

import numpy as np
from scipy.integrate import solve_ivp

sys.path.insert(0, "/home/sprite/out1193/scripts")
import e1lib as L  # noqa: E402
from march import Marcher  # noqa: E402

W = "/home/sprite/w1196/hp/data/lowD_states/"
R1193 = "/home/sprite/out1193/results/"
STATES = {  # key: (file, stem of #1193's JSON, tilted, dh610's valley xi for the tilted chart)
    "D4": (W + "d4hm_p1_D4.0000_M128.npz", "d4hm_p1_D4.0000_M128", False, None),
    "D3.1": (W + "lowDhm_x0.000313-0.95_D3.1000_M320.npz", "lowDhm_x0.000313-0.95_D3.1000_M320", False, None),
    "D3.05": (W + "lowDhm_x0.000157-0.975_D3.0500_M384.npz", "lowDhm_x0.000157-0.975_D3.0500_M384", False, None),
    "D3.045": ("/home/sprite/out1193/data/raw_T82/lowDhm_x0.000157-0.975_D3.0450_M384.npz", "lowDhm_x0.000157-0.975_D3.0450_M384", False, None),
    "D3.0425": ("/home/sprite/out1193/data/raw_I1153/pilot/pilot_D3.0425_M320.npz", "pilot_D3.0425_M320", True, 0.014023),
    "D3.04": ("/home/sprite/out1193/data/raw_I1153/pilot/p5s_D3.0400_M320.npz", "p5s_D3.0400_M320", True, 0.013703),
}


def info(key):
    """valley x (marched, #1193 E2) or dh610's xi for the tilted chart, and the centre series' radius x_c (#1193 E1, DS)"""
    f, stem, tilted, xi = STATES[key]
    e1 = json.load(open(R1193 + "e1_%s.json" % stem))
    xc = e1["overlap"]["raw"]["x_c"]
    beta1 = e1["beta_p1"]
    e2 = json.load(open(R1193 + "e2/%s.json" % stem))
    xv, gv = e2.get("valley_x"), e2.get("valley_gap_grid")
    kind = "marched (#1193 E2)"
    if xv is None:
        xv, gv, kind = xi, None, "dh610 xi of the tilted chart (not an x)"
    return dict(xv=xv, gv=gv, xv_kind=kind, xc=xc, beta_p1=beta1, tilted=tilted)


def load(key):
    S = L.load(STATES[key][0])
    S["key"] = key
    S["mr"] = Marcher(S["D"], S["M"], S["Delta"])
    return S


def node_at(S, x, tol=1e-12):
    for nd in S["nodes"]:
        if abs(nd["x"] - x) < tol:
            return nd
    return None


def gap(nd):
    return float(np.min(nd["c"]) - nd["x"])


def march_to(S, x1, base):
    """fields at x1 from the stored node at x = base (DOP853, rtol 1e-12; #1193 section 6.4: reproduces the next stored node to <= 2.7e-10)"""
    nd0 = node_at(S, base)
    xs, Y, nf = S["mr"].march(nd0, x1)
    p, m, a, c = S["mr"].fields(Y[:, -1:])
    return dict(x=float(x1), p=p[:, 0], m=m[:, 0], a=a[:, 0], c=c[:, 0], base=base)


def march_to_gap(S, target, base, xmax):
    """march from the stored node at x = base towards xmax until min c - x falls to target (terminal event); returns the fields there, or
    None if the gap never falls to target before xmax (then the minimum gap met is in the dict under 'gap_min')"""
    mr = S["mr"]
    M = S["M"]
    nd0 = node_at(S, base)
    y0 = np.concatenate([nd0["p"], nd0["m"], nd0["a"], nd0["c"]])

    def ev(x, y):
        return np.min(y[3 * M:]) - x - target

    ev.terminal = True
    ev.direction = -1
    sol = solve_ivp(mr.rhs, (base, xmax), y0, method="DOP853", rtol=1e-12, atol=1e-14, events=ev, dense_output=False)
    if sol.status == 1:
        y = sol.y_events[0][0]
        x = float(sol.t_events[0][0])
        p, m, a, c = mr.fields(y[:, None])
        return dict(x=x, p=p[:, 0], m=m[:, 0], a=a[:, 0], c=c[:, 0], base=base)
    return None


def march_path(S, xs, base):
    """fields at the points xs (monotone from base)"""
    nd0 = node_at(S, base)
    xs = np.asarray(xs, float)
    _, Y, nf = S["mr"].march(nd0, xs[-1], xs=xs)
    M = S["M"]
    out = []
    for i, x in enumerate(xs):
        p, m, a, c = Y[:M, i], Y[M:2 * M, i], Y[2 * M:3 * M, i], Y[3 * M:, i]
        out.append(dict(x=float(x), p=p, m=m, a=a, c=c, base=base))
    return out
