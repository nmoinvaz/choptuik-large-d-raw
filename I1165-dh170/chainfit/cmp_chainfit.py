#!/usr/bin/env python3
"""cmp_chainfit.py STORED NEW [--mutate=shift|drop]: checks B1-B6 of README.md on two chain_vs_series.py tables.
Exit 0 when B1-B5 pass, 1 otherwise. --mutate=shift adds 3e-15 to the Delta of the first shared delta_qd row of NEW,
--mutate=drop removes its first chain row: each must exit 1."""
import math
import os
import re
import sys
from fractions import Fraction

HP = os.path.expanduser("~/Source/choptuik-1165chain/hp")
sys.path.insert(0, HP)
import parts_diff  # noqa: E402

TOL_DELTA = Fraction(11, 10 ** 16)      # DD_PARTS D5's bound, 1.1e-15
NUM = re.compile(r"^[-+]?\d")


def parse(text):
    head, rows = [], {}
    for line in text.splitlines():
        if line.startswith("fit "):
            head.append(line)
        elif line.startswith("| ") and NUM.match(line.split("|")[1].strip()):
            c = [x.strip() for x in line.strip().strip("|").split("|")]
            rows[(c[0], c[1])] = (c, line)
    return head, rows


def unit(s):
    """one unit of the last printed digit of a 3-digit exponent-form number"""
    m = re.match(r"([-+]?\d+\.?\d*)e([-+]\d+)", s)
    return 10 ** (int(m.group(2)) - len(m.group(1).split(".")[-1])) if "." in m.group(1) else 10 ** int(m.group(2))


def main():
    pos = [a for a in sys.argv[1:] if not a.startswith("--")]
    mut = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--") and "=" in a).get("mutate")
    old_t, new_t = open(pos[0]).read(), open(pos[1]).read()
    ho, ro = parse(old_t)
    hn, rn = parse(new_t)
    if mut == "shift":
        k = next(k for k in rn if k in ro and k[1] == "delta_qd.csv")
        c, line = rn[k]
        c = list(c)
        c[2] = repr(float(Fraction(c[2]) + Fraction(3, 10 ** 15)))
        rn[k] = (c, line)
    elif mut == "drop":
        del rn[next(k for k in rn if k[1] == "chain")]
    ok = True

    def row(tag, claim, got, good):
        nonlocal ok
        ok &= good
        print(f"| {tag} | {claim} | {got} | {'OK' if good else 'FAIL'} |")
    print("| # | check | result | |\n|---|---|---|---|")
    only_o = sorted(set(ro) - set(rn))
    only_n = sorted(set(rn) - set(ro))
    row("B1", "rows only in the stored file: none", f"{len(only_o)} {only_o[:3]}", not only_o)
    srcs = sorted({k[1] for k in only_n})
    row("B2", "rows only in the new file: all delta_qd.csv", f"{len(only_n)} rows, sources {srcs}",
        bool(only_n) and srcs == ["delta_qd.csv"])
    shared = [k for k in ro if k in rn]
    chain = [k for k in shared if k[1] == "chain"]
    bad = [k for k in chain if ro[k][0][2] != rn[k][0][2]]
    row("B3", "chain rows: same set, Delta equal as text", f"{len(chain)} shared, {len(bad)} Delta differ "
        f"{[k[0] for k in bad[:3]]}", len(chain) == sum(k[1] == "chain" for k in ro) and not bad
        and not any(k[1] == "chain" for k in only_n))
    qd = [k for k in shared if k[1] == "delta_qd.csv"]
    dd = {k[0]: abs(Fraction(rn[k][0][2]) - Fraction(ro[k][0][2])) for k in qd}
    mx = max(dd.values()) if dd else Fraction(0)
    row("B4", "shared delta_qd rows: |dDelta| <= 1.1e-15", f"{len(qd)} rows, max {float(mx):.3e}", mx <= TOL_DELTA)
    worst, nbad = 0.0, 0
    for k in shared:
        for i in range(3, 10):          # six residuals and the spread
            a, b = ro[k][0][i], rn[k][0][i]
            d = abs(float(a) - float(b))
            lim = unit(a) + float(TOL_DELTA)
            worst = max(worst, d / lim)
            nbad += d > lim * (1 + 1e-9)
    row("B5", "residual and spread columns: <= 1 printed unit + 1.1e-15", f"{len(shared)} shared rows, {nbad} cells beyond, "
        f"worst {worst:.2f} of the limit", nbad == 0)
    print()
    print("B6 (reported): fit lines, stored | new")
    for a, b in zip(ho, hn):
        print(f"  {a}  |  {b}" + ("" if a == b else "   <- differs"))
    sh_o = "\n".join(ro[k][1] for k in shared)
    sh_n = "\n".join(rn[k][1] for k in shared)
    v, n, nd, mxa, mxr = parts_diff.compare_text(sh_o, sh_n)
    print(f"shared rows by parts_diff.compare_text: {v}, {n} numbers, {nd} differ, max abs {mxa:.2e}, max rel {mxr:.2e}")
    print("verdict:", "B1-B5 pass" if ok else "FAIL")
    return 0 if ok else 1


sys.exit(main())
