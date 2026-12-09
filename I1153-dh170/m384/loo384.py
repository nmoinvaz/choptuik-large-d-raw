#!/usr/bin/env python3
"""#1153: leave-one-out of the start predictor on converged states, M 384 (set 384) and, as a control, M 320 (set 320).

    python3 -I loo384.py RAW_ROOT --set 384|320 [--csv OUT.csv] [--mutate=swap] [--plant]
RAW_ROOT is a checkout of the raw-data repository. For the target D, the copy of the nearest converged state, the secant through the
nearest two and the parabola through the nearest three (pilot.extrapolate_quad's weights, Decimal then float64, as dh610's
m318/loo/loo_predictor.py) give z_pred; z is zh + zl in long double with Delta last. The table gives |z_conv - z_pred| (2-norm and
max-abs, Delta included) and the block and harmonic of the largest entry (layout and harmonics copied from near_null.py a449041d).
Checks: (1) set 320 must reproduce dh610's loo_predictor.csv 2-norms to 1e-4 relative, the 5 printed digits (shares the weights formula and the states);
(2) --plant: states that are exactly quadratic in D must be predicted to 1e-12 (the weights alone, no data); (3) --mutate=swap
(a and b exchanged) must miss. Exit 1 when a check that must pass fails, or, with a mutation, when no check fires.
"""
import csv
import json
import os
import sys
from decimal import Decimal

import numpy as np

RAW = sys.argv[1]
SET = sys.argv[sys.argv.index("--set") + 1]
MUT = "--mutate=swap" in sys.argv
PLANT = "--plant" in sys.argv
OUT = sys.argv[sys.argv.index("--csv") + 1] if "--csv" in sys.argv else None
CONV = {
    "320": {"3.020": "I1153-dh610/march/mqfr_D3.0200_M320.npz", "3.022": "I1153-dh610/march/mq_D3.0220_M320.npz",
            "3.024": "I1153-dh610/march/mq_D3.0240_M320.npz", "3.026": "I1153-dh610/march/mq_D3.0260_M320.npz",
            "3.028": "I1153-dh610/march/mq_D3.0280_M320.npz"},
    "384": {"3.022": "I1153-dh610/rn384/rn384_D3.0220_M384.npz", "3.024": "I1153-macm3/rn/rn384_D3.0240_M384.npz",
            "3.026": "I1153-dh610/rn384/rn384_D3.0260_M384.npz", "3.028": "I1153-macm3/rn/rn384_D3.0280_M384.npz"}}[SET]
TARGETS = {"320": [("3.022", ("3.024", "3.026", "3.028")), ("3.020", ("3.022", "3.024", "3.026"))],
           "384": [("3.022", ("3.024", "3.026", "3.028"))]}[SET]


def load(name):
    z = np.load(os.path.join(RAW, name), allow_pickle=True)
    return np.asarray(z["zh"], dtype=np.longdouble) + np.asarray(z["zl"], dtype=np.longdouble), json.loads(str(z["meta"]))


def layout(M, K):
    out = [("p1", 0, 1), ("c0", M, 0)]
    for i in range(K):
        for j, (f, par) in enumerate((("p", 1), ("m", 1), ("a", 0), ("c", 0))):
            out.append((f"node{i}.{f}", 2 * M + 4 * M * i + j * M, par))
    out += [("m_h", 2 * M + 4 * M * K, 1), ("a_h", 3 * M + 4 * M * K, 0)]
    return out


def harmonics(f, parity):
    M = len(f)
    th = np.pi * np.arange(M) / M
    out = {}
    for k in range(parity, M, 2):
        a = (1 if k == 0 else 2) / M * np.sum(f * np.cos(k * th))
        b = 2 / M * np.sum(f * np.sin(k * th)) if k else 0.0
        out[k] = float(np.hypot(a, b))
    return out


def weights(D1, D2, D3, D, swap=False):
    d1, d2, d3, d = (Decimal(x) for x in (D1, D2, D3, D))
    P = (d - d1) * (d - d2) / (d1 - d3)
    a, b = (d - d1) / (d1 - d2) + P / (d1 - d2), -P / (d2 - d3)
    a, b = float(a), float(b)
    return (b, a) if swap else (a, b)


def predict(kind, zs, Ds, D, swap=False):
    z1, z2, z3 = zs
    if kind == "copy":
        return z1
    if kind == "secant":
        return z1 + float((Decimal(D) - Decimal(Ds[0])) / (Decimal(Ds[0]) - Decimal(Ds[1]))) * (z1 - z2)
    a, b = weights(*Ds, D, swap)
    return z1 + a * (z1 - z2) + b * (z2 - z3)


def where(dz, M, K):
    i = int(np.argmax(np.abs(dz)))
    if i == len(dz) - 1:
        return "Delta", 0
    for name, start, parity in layout(M, K):
        if start <= i < start + M:
            return name, max(harmonics(np.asarray(dz[start:start + M], dtype=float), parity).items(), key=lambda kv: kv[1])[0]
    return "?", -1


def norm(x):
    return float(np.sqrt(np.sum(np.asarray(x, dtype=np.longdouble) ** 2)))


def main():
    rows, bad = [], []
    states = {D: load(n) for D, n in CONV.items()}
    for D, trip in TARGETS:
        zc, meta = states[D]
        M = int(meta["M"])
        K = (len(zc) - 1) // (4 * M) - 1
        zs = [states[t][0] for t in trip]
        for kind in ("copy", "secant", "quad"):
            dz = zc - predict(kind, zs, trip, D, MUT)
            blk, k = where(np.asarray(dz, dtype=float), M, K)
            rows.append([D, kind, ";".join(trip), f"{norm(dz):.4e}", f"{norm(dz[:-1]):.4e}", f"{float(np.max(np.abs(dz))):.4e}", blk, k, f"{float(dz[-1]):.4e}"])
            print(f"M {M} D {D} {kind:6s} from {trip}: |dz| {norm(dz):.4e} (without Delta {norm(dz[:-1]):.4e}), max-abs {float(np.max(np.abs(dz))):.4e} at {blk} harmonic {k}, dDelta {float(dz[-1]):+.3e}")
    if SET == "320":
        ref = {(r["D"], r["predictor"]): float(r["norm2"]) for r in csv.DictReader(open(os.path.join(RAW, "I1153-dh610/m318/loo/loo_predictor.csv")))}
        for r in rows:
            rel = abs(float(r[3]) / ref[(r[0], r[1])] - 1)
            ok = rel < 1e-4
            print(f"check 1, D {r[0]} {r[1]}: {r[3]} against dh610's {ref[(r[0], r[1])]:.4e}, rel {rel:.1e}: {'pass' if ok else 'MISS'}")
            if not ok:
                bad.append(("ref", r[0], r[1]))
    if PLANT:
        Ds = {"3.022": 3.022, "3.024": 3.024, "3.026": 3.026, "3.028": 3.028}
        rng = np.random.default_rng(7)
        c0, c1, c2 = (rng.standard_normal(2000) for _ in range(3))
        pl = {t: (c0 + c1 * (Ds[t] - 3.0) + c2 * (Ds[t] - 3.0) ** 2).astype(np.longdouble) for t in Ds}
        trip = ("3.024", "3.026", "3.028")
        d = float(np.max(np.abs(pl["3.022"] - predict("quad", [pl[t] for t in trip], trip, "3.022", MUT))))
        ok = d < 1e-12
        print(f"check 2, planted quadratic in D: parabola misses by {d:.3e}: {'pass' if ok else 'MISS'}")
        if not ok:
            bad.append(("plant",))
    if OUT:
        with open(OUT, "w", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(["D", "predictor", "from", "norm2", "norm2_without_Delta", "max_abs", "block_of_max", "harmonic", "dDelta"])
            w.writerows(rows)
    if MUT:
        print("mutation (a,b swapped):", f"checks FIRED {len(bad)}" if bad else "DID NOT FIRE")
        return 1 if bad else 0
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
