"""The table of sme_ab.sh: each run's call and Jacobian seconds, leg B against leg A and leg A against R4's calls on the
old kernel (the same plans, two lanes at 10 threads), the stderr checks and the verdict by the bars of README.md.
Exits 1 when a stderr check fails; the verdict itself is reported, not checked.

    python -I sme_ab_sum.py DIR
"""
import json
import sys
from pathlib import Path

# R4's Newton call 1 on the old kernel (venv-1274), the lanes' layout, the same plans (mm5's report, 2026-12-16 18:0x UTC)
R4 = {1: ("W51r", 2428.7), 2: ("W52r", 2441.7)}


def pct(a, b):
    return f"{100 * (a / b - 1):+.1f}%"


def main(d):
    d = Path(d)
    run = {f"{n}_{k}": json.loads((d / f"{n}_{k}.json").read_text()) for n in "AB" for k in (1, 2)}
    log = {f"{n}_{k}": (d / f"{n}_{k}.log").read_text() for n in "AB" for k in (1, 2)}
    print(f"{'state':6} {'A call':>8} {'B call':>8} {'B vs A':>7} {'A jac':>8} {'B jac':>8} {'R4 call':>8} {'A vs R4':>8}")
    ba, ar = [], []
    for k, (name, r4) in R4.items():
        a, b = run[f"A_{k}"], run[f"B_{k}"]
        ba.append(b["t_call"] / a["t_call"] - 1)
        ar.append(a["t_call"] / r4 - 1)
        print(f"{name:6} {a['t_call']:8.1f} {b['t_call']:8.1f} {pct(b['t_call'], a['t_call']):>7} {a['t_jac']:8.1f} "
              f"{b['t_jac']:8.1f} {r4:8.1f} {pct(a['t_call'], r4):>8}")
    ok = True
    for k in (1, 2):
        a, b = log[f"A_{k}"], log[f"B_{k}"]
        checks = [
            (f"A_{k} formed SME products", "first SME dmat product" in a),
            (f"A_{k} kept the built cap", "SME dmat users at most" not in a),
            (f"B_{k} read cap 0", "SME dmat users at most 0" in b),
            (f"B_{k} formed no SME product", "first SME dmat product" not in b),
        ]
        for what, good in checks:
            print(f"{'OK  ' if good else 'BAD '} {what}")
            ok &= good
    if min(ar) < 0.10:
        print(f"verdict: leg A does not reproduce the two-lane slowdown (A vs R4 {100 * min(ar):+.1f}% < +10%)")
    elif max(ba) <= -0.10:
        print(f"verdict: SME's D-products are a cause (B vs A {100 * max(ba):+.1f}% to {100 * min(ba):+.1f}%)")
    elif max(abs(x) for x in ba) <= 0.03:
        print(f"verdict: SME's D-products are not a cause (B vs A within 3%)")
    else:
        print(f"verdict: partial (B vs A {100 * min(ba):+.1f}% to {100 * max(ba):+.1f}%)")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
