"""The new point D 6.875 (#1149) from lowD_dd's records: Delta per M as the exact sum hi + lo, its change with M (the
estimator dM, the change from the previous M), |F| in units of 2^-104, the series tails and the Newton correction
estimate. A sanity check interpolates the stored M 64 rows of delta_all.csv at D 6.25-7.5 (degree 5, Lagrange).
Usage: python3 d6875.py d6875.jsonl delta_all.csv
"""
import csv
import json
import sys
from decimal import Decimal, getcontext

getcontext().prec = 50


def main(jl, csvf):
    recs = [json.loads(x) for x in open(jl) if x.strip()]
    print("| M | Delta (hi + lo) | change from the previous M | abs F | abs F / 2^-104 | its | tail_c | tail_h | "
          "dDelta_est | seconds | peak MB |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    prev = None
    for r in recs:
        d = Decimal(r["Delta"]) + Decimal(r["Delta_lo"])
        ch = "" if prev is None else f"{float(d - prev):+.3e}"
        print(f"| {r['M']} | {d:.28f} | {ch} | {r['F']:.3e} | {r['F'] / 2.0 ** -104:.3f} | {r['its']} | "
              f"{r['tail_c']:.1e} | {r['tail_h']:.1e} | {r['dDelta_est']:+.1e} | {r['seconds']} | {r['peak_rss_mb']} |")
        prev = d
    ds = [Decimal(r["Delta"]) + Decimal(r["Delta_lo"]) for r in recs]
    if len(ds) >= 3:
        a, b = ds[-2] - ds[-3], ds[-1] - ds[-2]
        print(f"\nchanges {float(a):.3e} (M {recs[-2]['M']} - {recs[-3]['M']}) and {float(b):.3e} "
              f"(M {recs[-1]['M']} - {recs[-2]['M']}), ratio {float(a / b):.3e}")
    pts = [(Decimal(row["D"]), Decimal(row["Delta"])) for row in csv.DictReader(open(csvf))
           if Decimal("6.25") <= Decimal(row["D"]) <= Decimal("7.5") and row["M"] == "64"]
    x = Decimal("6.875")
    p = Decimal(0)
    for i, (xi, yi) in enumerate(pts):
        w = Decimal(1)
        for j, (xj, _) in enumerate(pts):
            if j != i:
                w *= (x - xj) / (xi - xj)
        p += w * yi
    print(f"interpolant of the stored rows at D {[float(q) for q, _ in pts]}: {p:.16f}, "
          f"M {recs[-1]['M']} minus it {float(ds[-1] - p):+.2e}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
