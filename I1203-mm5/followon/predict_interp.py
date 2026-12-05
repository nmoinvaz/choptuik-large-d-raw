#!/usr/bin/env python3
"""#1203: predict gamma at a new D by interpolating the measured roots, with three interpolants, and score it afterwards.

    ~/venv-i1157/bin/python -I predict_interp.py RAW_I1203_DIR --D=3.0625 [--score=ROOT_M96.jsonl,ROOT_M128.jsonl] [--selftest] [--mutate=shiftD|wrongvar|dropnear]

The data are the verdict rows of the roots at D 3.05 (pilot), 3.075, 3.1, 3.2, 3.3 at M' 96 (all five exist; the M' 128 change is 1e-10 to 1e-8 in gamma,
far below the interpolants' spread). eps = D - 3.
Interpolants (the spread of the three is a spread over fit choices, not an enclosure):
  A  cubic through the four nearest roots, ln gamma against ln eps
  B  quadratic through the three nearest roots, ln gamma against ln eps
  C  cubic through the four nearest roots, gamma against eps
Held-out misses: each interpolant predicts each interior root (D 3.075, 3.1, 3.2) from the other four (cubics through all four, the quadratic through the three nearest);
the end points (3.05, 3.3) would be extrapolations and are not used. D 3.075 and 3.1 are the analogues of a target between 3.05 and 3.075 (neighbours 0.025 to 0.1 away);
D 3.2's neighbours are 0.1 away, so its misses are larger. These misses are a scale, not a bound.
--selftest (planted truth, the same code path): on gamma = a eps^p (A and B must be exact to 1e-12 relative at the target, since both are exact for a pure power
law in log-log; C must not be) and on gamma = g0 + b eps^q (every interpolant within 2e-3 relative of the truth at the target; the criterion is set before
the run). --mutate=shiftD reads the roots' D one-hundredth too high and --mutate=wrongvar uses ln D for ln eps (both fail the planted power-law check); --mutate=dropnear
drops the nearest root (it fails the planted gamma0 + b eps^q check of C, 2.5e-3 against the bar 2e-3). --score adds each interpolant's miss against the measured M' 96 and M' 128 gamma (written after the run)."""
import json
import os
import sys
import numpy as np

args = [a for a in sys.argv[1:] if not a.startswith("--")]
opt = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--") and "=" in a)
mut = opt.get("mutate")
FOLDERS = {3.05: "pilot", 3.075: "D3.075", 3.1: "D3.1", 3.2: "D3.2", 3.3: "D3.3"}


def lagrange(xs, ys, x):
    xs = np.asarray(xs, float)
    out = 0.0
    for i in range(len(xs)):
        w = 1.0
        for j in range(len(xs)):
            if i != j:
                w *= (x - xs[j]) / (xs[i] - xs[j])
        out += w * ys[i]
    return float(out)


def predict(D, G, Dt):
    """D, G: roots (arrays, increasing D); Dt: target. Returns {name: gamma}."""
    D = np.asarray(D, float)
    G = np.asarray(G, float)
    if mut == "shiftD":
        D = D + 0.01
    if mut == "dropnear":
        k = int(np.argmin(abs(D - Dt)))
        D, G = np.delete(D, k), np.delete(G, k)
    o = np.argsort(abs(D - Dt))
    n4, n3 = np.sort(o[:4]), np.sort(o[:3])
    lx = (lambda d: np.log(d)) if mut == "wrongvar" else (lambda d: np.log(d - 3.0))
    out = {}
    out["A cubic ln-ln"] = float(np.exp(lagrange(lx(D[n4]), np.log(G[n4]), lx(Dt))))
    out["B quad ln-ln"] = float(np.exp(lagrange(lx(D[n3]), np.log(G[n3]), lx(Dt))))
    out["C cubic lin-lin"] = lagrange(D[n4] - 3.0, G[n4], Dt - 3.0)
    return out


def read_roots(root, M):
    D, G, L = [], [], []
    for d, f in FOLDERS.items():
        p = os.path.join(root, f, "step2/root_m96.jsonl" if M == 96 else "step3/root_m128.jsonl")
        v = [r for r in map(json.loads, open(p)) if r.get("kind") == "verdict" and r.get("lam") is not None]
        assert len(v) == 1 and abs(v[0]["D"] - d) < 1e-12 and v[0]["M"] == M, p
        D.append(d)
        G.append(v[0]["gamma"])
        L.append(v[0]["lam"])
    return np.array(D), np.array(G), np.array(L)


def loo(D, G):
    """held-out misses at the interior roots: (D, {name: predicted - measured})"""
    res = []
    for k in range(1, len(D) - 1):
        m = np.arange(len(D)) != k
        p = predict(D[m], G[m], D[k])
        res.append((D[k], G[k], {n: v - G[k] for n, v in p.items()}))
    return res


bad = 0


def check(name, ok, detail):
    global bad
    print(("ok   " if ok else "FAIL ") + f"{name}: {detail}")
    bad += not ok


if "selftest" in opt or "--selftest" in sys.argv:
    D = np.array([3.05, 3.075, 3.1, 3.2, 3.3])
    Dt = float(opt.get("D", 3.0625))
    a, p = 0.45, 0.30
    truth = a * (Dt - 3.0) ** p
    pr = predict(D, a * (D - 3.0) ** p, Dt)
    for n in ("A cubic ln-ln", "B quad ln-ln"):
        e = abs(pr[n] / truth - 1)
        check(f"planted power law, {n}", e < 1e-12, f"relative error {e:.2e} (bar 1e-12)")
    e = abs(pr["C cubic lin-lin"] / truth - 1)
    check("planted power law, C is not exact (the test can tell the variables apart)", e > 1e-6, f"relative error {e:.2e} (must exceed 1e-6)")
    g0, b, q = 0.05, 0.55, 0.40
    truth = g0 + b * (Dt - 3.0) ** q
    pr = predict(D, g0 + b * (D - 3.0) ** q, Dt)
    for n, v in pr.items():
        e = abs(v / truth - 1)
        check(f"planted gamma0 + b eps^q, {n}", e < 2e-3, f"relative error {e:.2e} (bar 2e-3)")
    print(f"predict_interp --selftest{(' --mutate=' + mut) if mut else ''}: {'FAIL' if bad else 'PASS'}")
    sys.exit(1 if bad else 0)

root = args[0]
Dt = float(opt["D"])
D, G, L = read_roots(root, 96)
print(f"roots at M' 96: " + ", ".join(f"D {d}: gamma {g:.10f}" for d, g in zip(D, G)))
pr = predict(D, G, Dt)
print(f"\nprediction at D {Dt} (eps {Dt - 3:.4f}), interpolating the five roots:")
for n, v in pr.items():
    print(f"  {n:16s} gamma {v:.8f}   lam {1 / v:.6f}")
vals = np.array(list(pr.values()))
print(f"  spread over the three interpolants: gamma {vals.min():.8f} to {vals.max():.8f} (width {vals.max() - vals.min():.2e}); lam {1 / vals.max():.5f} to {1 / vals.min():.5f}")
print("\nheld-out misses (predicted - measured gamma at the interior roots, from the other four; a scale, not a bound):")
for d, g, m in loo(D, G):
    print(f"  D {d}: measured {g:.8f}  " + "  ".join(f"{n[:1]} {v:+.2e}" for n, v in m.items()))
if "score" in opt:
    f96, f128 = opt["score"].split(",")
    for lab, f, M in (("M' 96", f96, 96), ("M' 128", f128, 128)):
        v = [r for r in map(json.loads, open(f)) if r.get("kind") == "verdict" and r.get("lam") is not None]
        assert len(v) == 1 and abs(v[0]["D"] - Dt) < 1e-12 and v[0]["M"] == M, f
        g = v[0]["gamma"]
        print(f"\nmeasured {lab}: gamma {g:.10f} lam {v[0]['lam']!r}")
        for n, p in pr.items():
            print(f"  {n:16s} predicted - measured {p - g:+.3e}   ({(p - g) / g:+.2e} relative)")
        inside = vals.min() <= g <= vals.max()
        print(f"  measured inside the interpolants' range: {inside}; distance to the range {max(vals.min() - g, g - vals.max(), 0.0):.2e}")
