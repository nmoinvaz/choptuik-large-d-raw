#!/usr/bin/env python3
"""#1153 h22 WATCH (t5's hc 14 Dec 2026, not a gate): Delta of each state of a pilot jsonl minus a predicted Delta.

    python3 delta_watch.py PILOT.jsonl [--pred 2.1351646625658] [--bar 5e-8]

t5's prediction for D 3.01475, M 384: the M 320 rows at D 3.0135-3.016 (degree-5 interpolation, leave-one-out error <= 4.8e-10) give
2.1351651389839; the M change extrapolated from 3.0155 (-3.447e-7) and 3.015 (-4.277e-7) at the same ratio per 0.00025 is -4.764e-7.
Bar 5e-8 is t5's estimate of the extrapolation error of the change. Exit 1 when the last state's |Delta - pred| is above the bar, else 0.
"""
import json
import sys
from decimal import Decimal, getcontext

getcontext().prec = 60


def watch(recs, pred, bar):
    st = [r for r in recs if "Delta_str" in r and "F" in r]
    lines = [f"state {r['it']}: |F| {r['F']:.3e} Delta {r['Delta_str'][:22]} minus pred {Decimal(r['Delta_str']) - pred:+.3e}" for r in st]
    d = Decimal(st[-1]["Delta_str"]) - pred
    ok = abs(d) <= bar
    lines.append(f"WATCH last state minus {pred}: {d:+.3e}, bar {bar:.0e}: {'within' if ok else 'ABOVE'}")
    return ok, lines


def main():
    a = sys.argv[1:]
    pred = Decimal(a[a.index("--pred") + 1]) if "--pred" in a else Decimal("2.1351646625658")
    bar = Decimal(a[a.index("--bar") + 1]) if "--bar" in a else Decimal("5e-8")
    files = [x for i, x in enumerate(a) if not x.startswith("--") and (i == 0 or a[i - 1] not in ("--pred", "--bar"))]
    ok, lines = watch([json.loads(l) for l in open(files[0])], pred, bar)
    print("\n".join(lines))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
