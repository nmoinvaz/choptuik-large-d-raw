"""#1214: the sizes of the terms of the field equations at the four peaks of #1204, on the stored straight-chart HX states.
python terms.py [--shift]  -> terms.log, terms.json.   --shift is the planted control (peak moved by pi/2 in theta).
Equations (hp/src/model.rs lines 7-10): x(x-c)p_x = -om x p_th + G p - c p + s;  x(x+c)m_x = -om x m_th - G m + c m - s;
2 x a_x = a e - eps a (a^2-1);  x c_x = G = eps c (a^2-1);  s = (n/2) c (p+m);  n = D - 2.
Reuses lib1204 (raw I1204-dh170 at e148d8ad, copied to raw/scripts) for the state layout and the marcher."""
import json
import os
import sys
import warnings

import numpy as np
from scipy.integrate import solve_ivp

os.environ.setdefault("CODE1204", os.path.expanduser("~/w1214"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "raw", "scripts"))
import lib1204 as L  # noqa: E402

SHIFT = "--shift" in sys.argv
ST = os.path.join(os.path.dirname(os.path.abspath(__file__)), "states")
STATES = [(3.2, "lowDhm_x0.000625-0.9_D3.2000_M192.npz"), (3.15, "lowDhm_x0.000625-0.9_D3.1500_M256.npz"),
          (3.1, "lowDhm_x0.000313-0.95_D3.1000_M320.npz"), (3.075, "lowDhm_x0.000313-0.95_D3.0750_M320.npz"),
          (3.05, "lowDhm_x0.000157-0.975_D3.0500_M384.npz"), (3.045, "lowDhm_x0.000157-0.975_D3.0450_M384.npz")]
J = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "raw", "scripts", "stage3.json")))["res"]["H"]
FIELDS = ["absp", "absm", "am1", "e"]
XS = L.XGRID
log = []


def say(s=""):
    print(s, flush=True)
    log.append(s)


def march(path):
    """fields p, m, a, c on XS x half grid, and the worst segment end error"""
    S = L.load(path)
    M, nd = S["M"], S["nodes"]
    mr = L.Marcher(S["D"], M, S["Delta"])
    out = {k: np.full((len(XS), M), np.nan) for k in "pmac"}
    worst = 0.0
    for i in range(len(nd) - 1):
        x0, x1 = nd[i]["x"], nd[i + 1]["x"]
        if x0 < L.XMIN * 0.999 or x1 > L.XMAX * 1.001:
            continue
        sel = np.where((XS >= x0) & ((XS < x1) | ((XS <= x1) & (x1 >= L.XMAX * 0.999))))[0]
        te = XS[sel]
        if len(te) == 0 or te[-1] < x1:
            te = np.concatenate([te, [x1]])
        y0 = np.concatenate([nd[i]["p"], nd[i]["m"], nd[i]["a"], nd[i]["c"]])
        with warnings.catch_warnings(), np.errstate(all="ignore"):
            warnings.simplefilter("ignore")
            sol = solve_ivp(mr.rhs, (x0, x1), y0, method="DOP853", t_eval=te, rtol=1e-12, atol=1e-14)
        assert sol.success
        Y = sol.y
        for t, j in enumerate(sel):
            for q, k in enumerate("pmac"):
                out[k][j] = Y[q * M:(q + 1) * M, t]
        n1 = nd[i + 1]
        err = max(np.abs(Y[q * M:(q + 1) * M, -1] - n1[k]).max() for q, k in enumerate("pmac")) / max(np.abs(n1["p"]).max(), np.abs(n1["m"]).max(), 1.0)
        worst = max(worst, err)
    # centre data c0(theta) = c(tau, 0)
    z = np.load(path, allow_pickle=False)
    zz = z["zh"] + z["zl"]
    return S, out, worst, zz[M:2 * M]


def fourier(F, odd):
    return L.coefs(F, odd)


def ev(C, k, th, der=0):
    """value (der 0) or theta-derivative (der 1) of the Fourier series with coefficient rows C (n x (M+1)) at theta th"""
    w = np.exp(1j * k * th) * ((1j * k) ** der)
    return np.real(C @ w)


rows = {}
ok = True
for D, fn in STATES:
    S, F, worst, c0 = march(os.path.join(ST, fn))
    M, eps, n = S["M"], D - 3.0, D - 2.0
    om = 2 * np.pi / S["Delta"]
    k = np.arange(M + 1)
    C = {"p": fourier(F["p"], True), "m": fourier(F["m"], True), "a": fourier(F["a"], False), "c": fourier(F["c"], False)}
    say("== D %.4f (eps %.4f) M %d Delta %.5f omega %.4f, worst segment end error %.2e %s" % (D, eps, M, S["Delta"], om, worst, "OK" if worst < 1e-8 else "FAIL (control 2)"))
    ok &= worst < 1e-8
    ii = np.arange(len(XS))
    rec = {"D": D, "eps": eps, "omega": om, "Delta": S["Delta"], "c0min": float(c0.min()), "c0max": float(c0.max()), "peaks": {}}
    for f in FIELDS:
        pk = J[f]["meas"][[d for d, _ in [(3.2, 0), (3.15, 1), (3.1, 2), (3.075, 3), (3.05, 4), (3.045, 5)]].index(D)]
        x, th = pk["x_pk"], pk["th_pk"] + (np.pi / 2 if SHIFT else 0.0)
        i = int(np.argmin(np.abs(np.log(XS) - np.log(x))))
        xi = XS[i]
        q = {}
        for fld in "pma":
            q[fld] = ev(C[fld][i], k, th)
        q["c"] = ev(C["c"][i], k, th)
        q["p_th"] = ev(C["p"][i], k, th, 1)
        q["m_th"] = ev(C["m"][i], k, th, 1)
        p, m, a, c = q["p"], q["m"], q["a"], q["c"]
        e = p * p + m * m
        G = eps * c * (a * a - 1)
        s = 0.5 * n * c * (p + m)
        P = dict(P1=-om * xi * q["p_th"] * 0 + 0.0, P2=om * xi * q["p_th"], P3=G * p, P4=c * p, P5=s)
        P["P1"] = -P["P2"] + P["P3"] - P["P4"] + P["P5"]            # x (x - c) p_x from the equation
        Mt = dict(M2=om * xi * q["m_th"], M3=G * m, M4=c * m, M5=s)
        Mt["M1"] = -Mt["M2"] - Mt["M3"] + Mt["M4"] - Mt["M5"]        # x (x + c) m_x
        A2, A3 = a * e, eps * a * (a * a - 1)
        A1 = A2 - A3                                                # 2 x a_x
        # control 3: P1 by a central difference of the sampled p in x against the equation's value
        # the grid is geometric (ratio r), so the stencils are uniform in ln x: x p_x = d p / d ln x
        lnr = np.log(XS[i + 1] / XS[i])
        pv = {d: ev(C["p"][i + d], k, th) for d in (-2, -1, 1, 2)}
        pxl3 = (pv[1] - pv[-1]) / (2 * lnr)                                   # 3-point, error O(lnr^2)
        pxl5 = (-pv[2] + 8 * pv[1] - 8 * pv[-1] + pv[-2]) / (12 * lnr)         # 5-point, error O(lnr^4)
        P1fd3, P1fd = (xi - c) * pxl3, (xi - c) * pxl5
        err3_3 = abs(P1fd3 - P["P1"]) / max(abs(t) for t in P.values())
        err3 = abs(P1fd - P["P1"]) / max(abs(t) for t in P.values())
        # heights at the peak, against the stored h (control 1)
        val = {"absp": abs(p), "absm": abs(m), "am1": a - 1, "e": e}[f]
        err1 = abs(val - pk["h"]) / pk["h"]
        say("   peak %-4s x %.5f th %+.3f | |p| %.4f |m| %.4f a-1 %.4f e %.4f vs stored h %.4f: rel %.1e %s | P1 fd check 5pt %.1e (3pt %.1e)" % (
            f, xi, th, abs(p), abs(m), a - 1, e, pk["h"], err1, "ok" if (err1 < 5e-3) != SHIFT else ("ok(shift must break)" if SHIFT else "FAIL"), err3, err3_3))
        ok &= (err1 < 5e-3) != SHIFT
        ok &= err3 < 1e-3 or SHIFT
        mx = max(abs(t) for t in P.values()); mm = max(abs(t) for t in Mt.values())
        rec["peaks"][f] = dict(x=float(xi), th=float(th), p=float(p), m=float(m), a=float(a), c=float(c), c_over_x=float(c / xi),
                               g=float(eps * (a * a - 1)), xmc_over_x=float((xi - c) / xi), e=float(e),
                               P={k_: float(v / mx) for k_, v in P.items()}, Mt={k_: float(v / mm) for k_, v in Mt.items()},
                               A1_over_A2=float(A1 / A2), A3_over_A2=float(A3 / A2), Pabs=float(mx), err1=float(err1), err3=float(err3), err3_3pt=float(err3_3))
        say("          c %.4e  c/x %.4f  (x-c)/x %.4f  g=eps(a^2-1) %.4f  A1/A2 %+.3f  A3/A2 %.3f" % (c, c / xi, (xi - c) / xi, eps * (a * a - 1), A1 / A2, A3 / A2))
        say("          p-eq terms/max: " + "  ".join("%s %+.3f%s" % (k_, v / mx, "*" if abs(v) >= 0.1 * mx else "") for k_, v in sorted(P.items())) + "   (max term %.3e)" % mx)
        say("          m-eq terms/max: " + "  ".join("%s %+.3f%s" % (k_, v / mm, "*" if abs(v) >= 0.1 * mm else "") for k_, v in sorted(Mt.items())))
    say("   centre c0(theta): min %.4e max %.4e  (-ln c0: %.3f .. %.3f)" % (c0.min(), c0.max(), -np.log(c0.max()), -np.log(c0.min())))
    rows[str(D)] = rec
say()
# local exponents (-slope of ln q vs ln eps) between successive states
Dl = [d for d, _ in STATES]
eps = np.array(Dl) - 3
def slopes(vals):
    v = np.array(vals)
    return -np.diff(np.log(v)) / np.diff(np.log(eps))
say("== local exponents (-d ln q / d ln eps) between successive D, pairs eps mid: " + "  ".join("%.4f" % x for x in np.sqrt(eps[1:] * eps[:-1])))
for f in FIELDS:
    for q in ("c", "c_over_x", "g", "xmc_over_x", "x"):
        vals = [rows[str(D)]["peaks"][f][q] for D in Dl]
        say("   peak %-4s %-10s values %s | exponent %s" % (f, q, " ".join("%.4g" % v for v in vals), " ".join("%+.3f" % x for x in slopes(vals))))
for q in ("c0min", "c0max"):
    vals = [rows[str(D)][q] for D in Dl]
    say("   centre %-6s values %s" % (q, " ".join("%.4g" % v for v in vals)))
    say("   -ln %-6s values %s | exponent %s" % (q, " ".join("%.4g" % -np.log(v) for v in vals), " ".join("%+.3f" % x for x in slopes([-np.log(v) for v in vals]))))
json.dump(rows, open("terms%s.json" % ("_shift" if SHIFT else ""), "w"), indent=1)
open("terms%s.log" % ("_shift" if SHIFT else ""), "w").write("\n".join(log) + "\n")
say("controls %s" % ("PASS" if ok else "FAIL"))
sys.exit(0 if ok else 1)
