#!/usr/bin/env python3
"""--mutate=r6 reads D as round(float(D), 6), --mutate=f32 as float32.
Per-row effect of reading D as float64: dDelta = slope(D) * (float(D) - D_exact), and z = dDelta / err.
python3 row_sensitivity.py DATADIR [--mutate=f32] [--rows=TABLE]  (DATADIR = hp/data)
Exact D = Fraction(Decimal(string)). slope from delta_all.csv's Delta column (secants over the nearest rows >= max(0.01, 1e-4 D) away).
"""
import csv, sys, os, re, bisect, math
from decimal import Decimal
from fractions import Fraction
import numpy as np
import mpmath as mp
mp.mp.dps = 50
DATA = sys.argv[1]
MUT = next((a.split("=", 1)[1] for a in sys.argv[2:] if a.startswith("--mutate=")), None)
ONLY = next((a.split("=", 1)[1] for a in sys.argv[2:] if a.startswith("--rows=")), None)

def rd(name):
    with open(os.path.join(DATA, name)) as f:
        return [r for r in csv.DictReader(l for l in f if not l.startswith("#")) if re.fullmatch(r"[0-9.]+", r["D"])]

def fl(s):
    x = float(s)
    if MUT == "r6": return round(x, 6)
    return float(np.float32(x)) if MUT == "f32" else x

# slope function from delta_all
A = rd("delta_all.csv")
pts = {}
for r in A:
    pts.setdefault(Fraction(Decimal(r["D"])), mp.mpf(r["Delta"]))
Ds = sorted(pts)
Dsf = [float(d) for d in Ds]
def slope(D):  # D: Fraction
    Df = float(D)
    gap = max(0.01, 1e-4 * Df)
    i = bisect.bisect_left(Dsf, Df - gap + 0.0)       # first index with D >= Df - gap
    lo = None
    j = bisect.bisect_right(Dsf, Df - gap) - 1
    if j >= 0: lo = Ds[j]
    k = bisect.bisect_left(Dsf, Df + gap)
    hi = Ds[k] if k < len(Ds) else None
    if lo is None: lo = Ds[0] if hi is None else lo
    if lo is None or hi is None:
        a, b = (lo, Ds[min(len(Ds) - 1, bisect.bisect_left(Dsf, Df))]) if hi is None else (Ds[0], hi)
        return float((pts[b] - pts[a]) / (mp.mpf((b - a).numerator) / (b - a).denominator) if b != a else 0)
    return float((pts[hi] - pts[lo]) / (mp.mpf((hi - lo).numerator) / (hi - lo).denominator))

def errcol(name, r):
    for k in ("err", "E", "Delta_err", "published_unc"):
        if k in r and r[k] not in ("", None):
            try: return float(r[k])
            except ValueError: pass
    return float("nan")

TABLES = ["delta_all.csv", "delta_replaced.csv", "ladder_fit_band.csv", "delta_qd.csv", "delta_series.csv", "delta_dd.csv",
          "delta_kf21.csv", "delta_pinned_qd.csv", "delta_published_compare.csv"]
out = {}
for t in TABLES:
    if ONLY and t != ONLY: continue
    rows = rd(t)
    res = []
    for r in rows:
        De = Fraction(Decimal(r["D"]))
        dD = Fraction(fl(r["D"])) - De
        s = slope(De)
        dd = s * float(dD)
        e = errcol(t, r)
        res.append((r["D"], float(De), r.get("kind", ""), dd, e, dd / e if e == e and e > 0 else float("nan")))
    out[t] = res
if __name__ == "__main__":
    if ONLY is None or True:
        print(f"{'table':28}{'rows':>6}{'max|dDelta|':>13}{'rows z>1':>9}{'z>.1':>6}{'z>.01':>7}{'max|z|':>11}{'  where max z'}")
        for t, res in out.items():
            z = [(abs(x[5]), x) for x in res if x[5] == x[5]]
            mx = max(res, key=lambda x: abs(x[3]))
            zz = max(z, key=lambda p: p[0]) if z else (float('nan'), None)
            print(f"{t:28}{len(res):>6}{abs(mx[3]):>13.2e}{sum(a > 1 for a, _ in z):>9}{sum(a > .1 for a, _ in z):>6}{sum(a > .01 for a, _ in z):>7}"
                  f"{zz[0]:>11.2e}  D={zz[1][0] if zz[1] else '-'} kind={zz[1][2] if zz[1] else '-'}")
        if "delta_all.csv" in out:
            print("\nBy kind, delta_all.csv: rows, rows with D not an exact double, max|z|, rows z>1, max|dDelta|")
            kinds = sorted({x[2] for x in out["delta_all.csv"]})
            for k in kinds:
                xs = [x for x in out["delta_all.csv"] if x[2] == k]
                zs = [abs(x[5]) for x in xs if x[5] == x[5]]
                print(f"  {k:11}{len(xs):>6}  Drange {min(x[1] for x in xs):9.3f}-{max(x[1] for x in xs):9.1f}  max|z| {max(zs, default=float('nan')):9.2e}  z>1 {sum(z>1 for z in zs):>4}  max|dDelta| {max(abs(x[3]) for x in xs):9.2e}")
            print("\nC1 control: direct rows")
            want = {"253.06821491606533": 45, "255.05502977642467": 57, "256.5686101485725": 11047, "258.06797467813294": 24,
                    "259.89943950473935": 44, "259.903": 489, "265.08": 256}
            ok = True
            for x in out["delta_all.csv"]:
                if x[0] in want and x[2] == "direct":
                    rel = abs(abs(x[5]) - want[x[0]]) / want[x[0]]
                    ok &= rel <= 0.10
                    print(f"  D {x[0]:22} z {x[5]:+10.1f}  want |z| {want[x[0]]:6d}  rel diff {rel:.3f}")
            print("C1", "PASS" if ok else "FAIL")
            sg = {x[0]: x[5] for x in out["delta_all.csv"] if x[2] == "direct"}
            c2 = sg["256.5686101485725"] > 0 and sg["259.903"] < 0
            print("C2 signs (256.57 > 0, 259.903 < 0):", "PASS" if c2 else "FAIL")
