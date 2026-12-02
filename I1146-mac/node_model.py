"""Patch-error model of the far points' harmonic shifts, and the pre-registered h17 prediction (#1146).

A far point starts from a patched state (patch_held2.py): each held harmonic's sqrt(n)-scaled coefficient is a degree-3
fit in x = 1/n, n = D - 2, through four source points D_i, i.e. an interpolant. Its error is the fifth divided difference
times the node polynomial w(D) = prod_i (x - x_i), so to first order a release's Delta shift is
    shift_n(D) = A_n(D) * w(D),
with A_n slowly varying in D. A_n is measured at the far points that have released n, and carried to the others.
Fit choices for A_n at a new D: A_n at each measured D, and A_n linear in x through two measured D. The quoted spread is
the range over those choices (a spread over fit choices, not an enclosure).
Usage: python3 node_model.py far_shifts.csv
"""
import csv
import sys

SRC = {32: (4000, 4628, 6666, 8000), 48: (4628, 5555, 6666, 8000)}  # patch_held2 sources per M (patch_held.log)


def w(D, M):
    x = 1.0 / (D - 2)
    p = 1.0
    for d in SRC[M]:
        p *= x - 1.0 / (d - 2)
    return p


def load(path):
    t = {}
    with open(path) as fh:
        for r in csv.DictReader(fh):
            t[(int(r["D"]), int(r["M"]), int(r["harm"]))] = r
    return t


def total(r):
    """taken + pending - carried: the harmonic's own shift (a stage at a floor keeps its pending in the sum)."""
    return float(r["shift"])


def choices(t, M, n, Ds, Dnew):
    A = {D: total(t[(D, M, n)]) / w(D, M) for D in Ds}
    out = {f"A({D})": A[D] * w(Dnew, M) for D in Ds}
    if len(Ds) >= 2:
        d1, d2 = Ds[0], Ds[1]
        x1, x2, x = 1 / (d1 - 2), 1 / (d2 - 2), 1 / (Dnew - 2)
        a = A[d1] + (A[d2] - A[d1]) * (x - x1) / (x2 - x1)
        out[f"lin({d1},{d2})"] = a * w(Dnew, M)
    return out


def main(path):
    t = load(path)
    print("node ratios w(D)/w(20000):")
    for M in (32, 48):
        print(f"  M {M}: " + ", ".join(f"D {D} {w(D, M) / w(20000, M):.4f}" for D in (10000, 32000, 50000, 100000)))
    print("\n1. Model check on M 32 (every far point released h9, h11, h13): A_n(D)/A_n(20000) - 1")
    for n in (9, 11, 13):
        A20 = total(t[(20000, 32, n)]) / w(20000, 32)
        row = []
        for D in (10000, 32000, 50000, 100000):
            if (D, 32, n) in t:
                row.append(f"D {D} {total(t[(D, 32, n)]) / w(D, 32) / A20 - 1:+.4f}")
        print(f"  h{n}: " + ", ".join(row))
    print("\n2. Out-of-sample: M 48 h15 at D 50000 from A_15 at D 10000 and D 20000")
    r = t[(50000, 48, 15)]
    c = choices(t, 48, 15, (10000, 20000), 50000)
    for k, v in c.items():
        print(f"  {k:>16}: {v:+.4e}")
    print(f"  measured: taken {float(r['taken']):+.4e}, pending {float(r['pending']):+.4e} ({r['outcome']}), "
          f"taken + pending {float(r['taken']) + float(r['pending']):+.4e}")
    lo, hi = min(c.values()), max(c.values())
    tp = float(r["taken"]) + float(r["pending"])
    print(f"  measured/model: {tp / hi:.3f} to {tp / lo:.3f} (taken + pending); {float(r['taken']) / hi:.3f} to "
          f"{float(r['taken']) / lo:.3f} (taken only)")
    for D0 in (20000, 50000):
        q = t[(D0, 48, 15)]
        print(f"  h15 contraction at D {D0}: pending/first step = {float(q['pending']) / float(q['first_dd']):.4f}")
    print("\n3. Predictions (M 48), spread over the fit choices above")
    pred = {}
    for n in (15, 17):
        for D in (32000, 50000, 100000):
            c = choices(t, 48, n, (10000, 20000), D)
            v = list(c.values())
            pred[(n, D)] = (sum(v) / len(v), min(v), max(v))
            print(f"  h{n} D {D}: {pred[(n, D)][0]:+.3e}  (" + ", ".join(f"{k} {x:+.3e}" for k, x in c.items()) + ")")
    print("\n4. D 50000 h17 stage, pre-registered")
    carried = float(t[(50000, 48, 15)]["pending"])
    m, lo, hi = pred[(17, 50000)]
    print(f"  h15's untaken pending carried into h17: {carried:+.4e}")
    print(f"  h17 own shift: {m:+.3e} (spread {lo:+.3e} to {hi:+.3e})")
    o0 = carried + m
    print(f"  outer 0 dDelta_full: {o0:+.3e} (spread {carried + lo:+.3e} to {carried + hi:+.3e}); |.| > 1e-25: step taken")
    r50 = float(t[(50000, 48, 15)]["pending"]) / float(t[(50000, 48, 15)]["first_dd"])
    h15lo, h15hi = min(choices(t, 48, 15, (10000, 20000), 50000).values()), max(choices(t, 48, 15, (10000, 20000), 50000).values())
    rem_lo = h15lo - float(t[(50000, 48, 15)]["taken"]) + lo  # model's remaining Delta change after h15's taken step
    rem_hi = h15hi - float(t[(50000, 48, 15)]["taken"]) + hi
    print(f"  model's remaining Delta change at the h17 stage start (h15 rest + h17): {rem_hi:+.3e} to {rem_lo:+.3e}")
    print(f"  outer 1 pending, linear contraction {r50:.3f} (D 50000 h15): {r50 * o0:+.3e}")
    print(f"  outer 1 pending, model remainder after outer 0: {rem_hi - o0:+.3e} to {rem_lo - o0:+.3e}")
    print(f"  floor instead of release iff |outer 1 pending| > 1e-25, i.e. contraction > {1e-25 / abs(o0):.3f}")
    p1 = (r50 * o0, rem_hi - o0)
    print(f"  bookkept h17 row (taken + pending - carried = own + outer 1 pending): {m + max(p1):+.3e} to {m + min(p1):+.3e}")
    print(f"  pass bands for the own shift: OK {1.1 * m:+.3e} to {0.9 * m:+.3e} (10%), WATCH {2 * m:+.3e} to {0.5 * m:+.3e}")
    m32, lo32, hi32 = pred[(15, 32000)]
    print(f"\n5. D 32000 h15: own shift {m32:+.3e} (spread {lo32:+.3e} to {hi32:+.3e}); floor iff its outer 1 contraction "
          f"> {1e-25 / abs(m32):.3f}")


if __name__ == "__main__":
    main(sys.argv[1])
