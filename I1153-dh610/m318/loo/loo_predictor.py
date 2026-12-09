#!/usr/bin/env python3
"""#1153: leave-one-out of the start predictor on the converged M 320 states.

    python3 -I loo_predictor.py RAW_I1153 [--csv OUT.csv] [--mutate=swap]
For a target D, the copy of the nearest converged state, the secant through the nearest two and the parabola through the nearest three
(pilot.extrapolate_quad's weights, in float64 here) give z_pred; the table gives |z_conv - z_pred| (2-norm and max-abs over the whole state,
Delta included) and the block and harmonic of the largest entry. Control 1: the parabola reproduces the stored start `mqs_D<D>` outside
Delta; control 2 (--mutate=swap, a and b exchanged) must miss it. Exit 1 when control 1 fails or, with the mutation, when it passes.
"""
import csv
import json
import os
import sys
from decimal import Decimal

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "..", "Source", "choptuik-1153-renode", "hp"))
sys.path.insert(0, os.path.expanduser("~/Source/choptuik-1153-renode/hp"))
from near_null import harmonics, layout  # noqa: E402

RAW = sys.argv[1]
MUT = any(a == "--mutate=swap" for a in sys.argv)
OUT = sys.argv[sys.argv.index("--csv") + 1] if "--csv" in sys.argv else None
F = lambda n: os.path.join(RAW, "march", n)  # noqa: E731
CONV = {"3.020": "mqfr_D3.0200_M320.npz", "3.022": "mq_D3.0220_M320.npz", "3.024": "mq_D3.0240_M320.npz",
        "3.026": "mq_D3.0260_M320.npz", "3.028": "mq_D3.0280_M320.npz"}


def load(name):
    z = np.load(F(name), allow_pickle=True)
    return np.asarray(z["zh"], dtype=np.longdouble) + np.asarray(z["zl"], dtype=np.longdouble), json.loads(str(z["meta"]))


def weights(D1, D2, D3, D):
    d1, d2, d3, d = (Decimal(x) for x in (D1, D2, D3, D))
    P = (d - d1) * (d - d2) / (d1 - d3)
    a, b = (d - d1) / (d1 - d2) + P / (d1 - d2), -P / (d2 - d3)
    return float(a), float(b)


def predict(kind, zs, Ds, D):
    z1, z2, z3 = zs
    if kind == "copy":
        return z1
    if kind == "secant":
        r = float((Decimal(D) - Decimal(Ds[0])) / (Decimal(Ds[0]) - Decimal(Ds[1])))
        return z1 + r * (z1 - z2)
    a, b = weights(*Ds, D)
    if MUT:
        a, b = b, a
    return z1 + a * (z1 - z2) + b * (z2 - z3)


def where(dz, M, K):
    i = int(np.argmax(np.abs(dz)))
    if i == len(dz) - 1:
        return "Delta", 0
    for name, start, parity in layout(M, K):
        if start <= i < start + M:
            e = np.zeros(M)
            e[i - start] = 1
            k = max(harmonics(np.asarray(dz[start:start + M], dtype=float), parity).items(), key=lambda kv: kv[1])[0]
            return name, k
    return "?", -1


def norm(x):
    return float(np.sqrt(np.sum(np.asarray(x, dtype=np.longdouble) ** 2)))


def main():
    rows, ok = [], True
    states = {D: load(n) for D, n in CONV.items()}
    z24b, _ = load("mqr_D3.0240_M320.npz")
    print(f"mq 3.024 vs mqr 3.024 (same D, other plan): 2-norm {norm(states['3.024'][0] - z24b):.3e}, max-abs {float(np.max(np.abs(states['3.024'][0] - z24b))):.3e}")
    for D, trip in (("3.022", ("3.024", "3.026", "3.028")), ("3.020", ("3.022", "3.024", "3.026"))):
        zc, meta = states[D]
        M = int(meta["M"])
        K = (len(zc) - 1) // (4 * M) - 1
        zs = [states[t][0] for t in trip]
        for kind in ("copy", "secant", "quad"):
            zp = predict(kind, zs, trip, D)
            dz = zc - zp
            dz0 = dz.copy()
            n, mx = norm(dz), float(np.max(np.abs(dz)))
            dzD = dz[-1]
            n_noD = norm(dz[:-1])
            blk, k = where(np.asarray(dz0, dtype=float), M, K)
            rows.append([D, kind, "".join(t + ";" for t in trip).rstrip(";"), f"{n:.4e}", f"{n_noD:.4e}", f"{mx:.4e}", blk, k, f"{float(dzD):.4e}"])
            print(f"D {D} {kind:6s} from {trip}: |dz| {n:.4e} (without Delta {n_noD:.4e}), max-abs {mx:.4e} at {blk} harmonic {k}, dDelta {float(dzD):+.3e}")
    # control: the parabola against the stored start (outside Delta)
    for D, trip in (("3.022", ("3.024", "3.026", "3.028")), ("3.020", ("3.022", "3.024", "3.026"))):
        zs = [states[t][0] for t in trip]
        zp = predict("quad", zs, trip, D)
        st = load(f"mqs_D{float(D):.4f}_M320.npz")[0]
        d = float(np.max(np.abs((st - zp)[:-1])))
        good = d < 1e-9
        print(f"control 1, D {D}: parabola vs stored start (outside Delta) max-abs {d:.3e}: {'pass' if good else 'MISS'}")
        ok &= good
    if OUT:
        with open(OUT, "w", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(["D", "predictor", "from", "norm2", "norm2_without_Delta", "max_abs", "block_of_max", "harmonic", "dDelta"])
            w.writerows(rows)
    if MUT:
        print("mutation (a,b swapped): control", "FIRED (exit 1)" if not ok else "DID NOT FIRE")
        return 1 if not ok else 0
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
