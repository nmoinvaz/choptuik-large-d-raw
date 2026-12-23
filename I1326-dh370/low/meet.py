"""Differences of the second and the known solution at the same D (#1326): Delta, A, harmonics of p at x = 0.5 (node 2),
of p1 and m_h (the field at the horizon), in the scale_s variables (p, m times sqrt(n)), time phase aligned by p1's
harmonic 1, each fitted in 1/n.  python3 meet.py [--shift=0.01] [--which=second|known]"""
import sys, math, json, os
import numpy as np
import mpmath as mp
from octo_corrector import load_o
from form_s import groups_s

H = os.path.expanduser("~/Source/out-1326m") if False else "/home/nathan/Source/out-1326m"
SEC = {250: f"{H}/in/second_h13_D250_ks504.npz", **{d: f"{H}/walk5/D{d}/D{d}/release_ls_h13_D{d}.0000.npz" for d in (200, 170, 140, 120, 100)}}
KN = {250: f"{H}/raw/I1098-mac-a/ladder_records/D250/release_ls_h31_D250.0000.npz",
      **{d: f"{H}/known/D{d}.0.npz" for d in (200, 140, 120, 100, 168, 169, 173, 174)}}
GR = {}

def field(z8, sl):
    with mp.workdps(50):
        return np.array([float(mp.fsum(mp.mpf(float(np.asarray(q)[i])) for q in z8)) for i in range(sl.start, sl.stop)])

def coeffs(f, M, ks):
    N = 2 * M; th = np.pi * np.arange(M) / M
    return {k: complex(4.0 / N * np.sum(f * np.cos(k * th)), -4.0 / N * np.sum(f * np.sin(k * th))) for k in ks}  # c = a - i b

def quantities(path, shift=0.0):
    z8, m = load_o(path); M = int(m["M"]); K = len(m["nodes"]); n = float(m["D_str"]) - 2.0
    g = groups_s(M, K); s = math.sqrt(n)
    p1 = coeffs(field(z8, g["p1"]), M, (1, 3, 5))
    tau = -np.angle(p1[1]) + shift
    ph = lambda c, k: c * np.exp(1j * k * tau)
    q = {}
    q["Delta"] = float(mp.fsum(mp.mpf(float(np.asarray(p)[-1])) for p in z8))
    q["A"] = abs(p1[1]) * s
    for k in (1, 3, 5):
        c = ph(p1[k], k) * s; q[f"p1_{k}.a"], q[f"p1_{k}.b"] = c.real, -c.imag
    cp = coeffs(field(z8, g["n2p"]), M, (1, 3, 5))
    for k in (1, 3, 5):
        c = ph(cp[k], k) * s; q[f"p05_{k}.a"], q[f"p05_{k}.b"] = c.real, -c.imag
    cm = coeffs(field(z8, g["mh"]), M, (1,))
    c = ph(cm[1], 1) * s; q["mh_1.a"], q["mh_1.b"] = c.real, -c.imag
    q["tau"] = tau
    return q

def known_at(D, shift=0.0):
    if D in KN: return quantities(KN[D], shift)
    pts = [168, 169, 173, 174]; qs = [quantities(KN[d], shift) for d in pts]
    x = [1.0 / (d - 2.0) for d in pts]; x0 = 1.0 / (D - 2.0)
    out = {}
    for k in qs[0]:
        out[k] = float(np.polyval(np.polyfit(x, [q[k] for q in qs], 3), x0))
    return out

def main():
    o = dict(a[2:].split("=") for a in sys.argv[1:] if a.startswith("--"))
    shift = float(o.get("shift", 0.0))
    Ds = sorted(SEC, reverse=True)
    rows = {}
    for D in Ds:
        a = quantities(SEC[D], shift); b = known_at(D)
        rows[D] = {k: b[k] - a[k] for k in a if k != "tau"}   # known - second
        rows[D]["A_second"] = a["A"]; rows[D]["A_known"] = b["A"]
        rows[D]["tau_s"] = a["tau"]; rows[D]["tau_k"] = b["tau"]
    if "plant" in o:   # planted truth: every difference falls linearly to zero at D = 44.5, from its value at D 100
        r100 = dict(rows[100])
        for D in Ds:
            for k in rows[D]:
                t = (D - 44.5) / 55.5 if o["plant"] == "D" else (1 / (D - 2) - 1 / 42.5) / (1 / 98.0 - 1 / 42.5)
                rows[D][k] = r100[k] * t
    json.dump({str(D): r for D, r in rows.items()}, open(f"{H}/meet_{shift}{'_plant' if 'plant' in o else ''}.json", "w"), indent=1)
    keys = [k for k in rows[250]]
    print("D", " ".join(f"{D:>10d}" for D in Ds))
    for k in keys:
        print(f"{k:9s}", " ".join(f"{rows[D][k]:10.4e}" for D in Ds))
    x = np.array([1.0 / (D - 2.0) for D in Ds])
    print("zero of the fit in 1/n, as D (degrees 2..5):")
    for k in keys:
        if k.startswith("tau") or k in ("A_second", "A_known"): continue
        y = np.array([rows[D][k] for D in Ds]); res = []
        for deg in (2, 3, 4, 5):
            c = np.polyfit(x, y, deg); r = np.roots(c)
            r = [1.0 / v.real + 2.0 for v in r if abs(v.imag) < 1e-9 and v.real > 1.0 / 400]
            r = [v for v in r if 10 < v < 100]
            res.append(" ".join(f"{v:7.2f}" for v in sorted(r)) or "   -   ")
        print(f"{k:9s}", " | ".join(res))
main()
