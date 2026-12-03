#!/usr/bin/env python3
"""Row 21's last two links in python-flint arb (#1135, the independent check of Route3Linear and Route3Whole).

The model M3(mu, p) has the inputs (label 1, amplitude -i, degree 0), (-1, i, 0) and (mu, p, 1), plus (nu, 0, 1) when
mu != nu, and keeps the products of total degree 1. route3_cancel.dr_builder (the exact order-3 recursion,
python-flint arb, written for #982 from notes/P6_route3.md) gives DR_j/K_nu. Three parts, each exit 0 iff all hold:

  --part=lin     DR_j(p) - p DR_j(1) contains 0, with a radius below 1e-40 |DR_j(1)|, for p = 0.3 - 1.7i, 2 and
                 -5 + 0.25i, odd nu 3..21, mu = nu - 2, nu, nu + 2, j < --J (200).
                 --mut=deg0 gives the perturbation degree 0 and keeps degree 0, so its products of every degree are
                 kept (p, p^2, p^3): must fail.
  --part=sum     at p (--p, 0.3-1.7i): sum_{j<J} |DR_j(p)| <= Lw |p| e^{0.736 nu} at odd nu 3..21 for the three mu,
                 and |DR_j(p)| <= C |p| nu/j^2 for max(2 nu, 10) <= j < J (the tails' per-term bound). --nop drops
                 |p| from both bounds: with --p=1000 it must fail.
  --part=points  the values that the review files' docstrings name (MustFail1135wb), and that each mutated statement
                 is false there. --mutate=true asks each to be true: must fail on every one.
"""
import math
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "solver", "proof"))
from flint import acb, arb, ctx  # noqa: E402

import route3_cancel as R  # noqa: E402


def opt(name, default):
    return type(default)(next((a.split("=", 1)[1] for a in sys.argv if a.startswith(f"--{name}=")), default))


LW = {-2: arb("1.0534"), 0: arb("2.1427"), 2: arb(174640)}
LH = {-2: arb("0.011013"), 0: arb("0.058818"), 2: arb("3.3073")}
C = {-2: arb("28.4492"), 0: arb("56.8735"), 2: arb(4766110)}
NUS = range(3, 22, 2)


def parse_c(s):
    s = s.replace(" ", "").replace("i", "j")
    z = complex(s)
    return acb(arb(repr(z.real)), arb(repr(z.imag)))


def builder(nu, sh, p, J, wv, mut=""):
    deg = 0 if mut == "deg0" else 1
    labels = [(1, acb(0, -1), 0), (-1, acb(0, 1), 0), (nu + sh, p, deg)]
    if sh != 0:
        labels.append((nu, acb(0), deg))
    DR, _, _ = R.dr_builder(labels, nu, J + 1, wv, deg)
    return DR


def part_lin(wv, J, mut):
    fails, worst, n = [], 0.0, 0
    ps = [parse_c("0.3-1.7i"), acb(2), parse_c("-5+0.25i")]
    for sh in (-2, 0, 2):
        for nu in NUS:
            t0, f0 = time.time(), len(fails)
            D1 = builder(nu, sh, acb(1), J, wv, mut)
            one = [D1(j) for j in range(J)]
            for p in ps:
                Dp = builder(nu, sh, p, J, wv, mut)
                for j in range(J):
                    d = Dp(j) - p * one[j]
                    a1 = abs(one[j])
                    n += 1
                    rad = float(abs(d).upper())
                    rel = rad / float(a1.lower()) if a1.lower() > 0 else math.inf
                    worst = max(worst, rel)
                    if not d.contains(0) or not rel < 1e-40:
                        fails.append(f"nu {nu} sh {sh:+d} p {p.mid()} j {j}: |DR(p) - p DR(1)| <= {rad:.3e}, "
                                     f"{'contains 0' if d.contains(0) else 'excludes 0'}, relative {rel:.3e}")
            print(f"nu {nu:2d} sh {sh:+d}: {J} terms x {len(ps)} p, {len(fails) - f0} fail, {time.time() - t0:.1f} s",
                  flush=True)
    print(f"lin: {n} terms; largest |DR(p) - p DR(1)| / |DR(1)| bound {worst:.3e} (pass: contains 0 and < 1e-40)")
    return fails


def part_sum(wv, J, p, nop):
    fails = []
    ap = abs(p)
    for sh in (-2, 0, 2):
        for nu in NUS:
            t0 = time.time()
            D = builder(nu, sh, p, J, wv)
            j0 = max(2 * nu, 10)
            S, worst = arb(0), 0.0
            for j in range(J):
                a = abs(D(j))
                S += a
                if j >= j0:
                    bound = C[sh] * nu / arb(j) ** 2 * (1 if nop else ap)
                    worst = max(worst, float((a / bound).upper()))
                    if not a.upper() <= bound.lower():
                        fails.append(f"nu {nu} sh {sh:+d} j {j}: |DR_j| {float(a.mid()):.6e} > C|p|nu/j^2 "
                                     f"{float(bound.mid()):.6e}")
            lim = LW[sh] * (1 if nop else ap) * (arb(736) / 1000 * nu).exp()
            ratio = S / lim
            ok = S.upper() <= lim.lower()
            if not ok:
                fails.append(f"nu {nu} sh {sh:+d}: sum_(j<{J}) |DR_j| {float(S.mid()):.6e} > {float(lim.mid()):.6e}")
            print(f"nu {nu:2d} sh {sh:+d}: sum_(j<{J}) |DR_j| / |p| in [{float((S / ap).lower()):.7e}, "
                  f"{float((S / ap).upper()):.7e}], / bound {float(ratio.upper()):.4e}; largest |DR_j| j^2/(C|p|nu) "
                  f"for j >= {j0}: {worst:.4e}; {time.time() - t0:.1f} s", flush=True)
    return fails


def part_points(wv, mutate):
    """each (claim, value) pair: claim is what makes the mutated statement false"""
    e = (arb(736) / 1000 * 3).exp()
    one = acb(1)
    H, d0 = {}, {}
    for sh in (-2, 0, 2):
        D = builder(3, sh, one, 12, wv)
        H[sh] = sum((abs(D(j)) for j in range(10)), arb(0))
        d0[sh] = abs(D(0))
    d1 = abs(builder(3, -2, one, 12, wv)(1))
    zeta2 = arb.pi() ** 2 / 6 - 1
    rows = [
        ("join: sum_(j>=2) 1/j^2 = pi^2/6 - 1 > 1/2", zeta2, zeta2 > arb(1) / 2),
        ("tail_of: |DR_1| > 0 at mu 1, nu 3 (0.0105323)", d1, d1 > 0),
        ("tail_minus: |DR_0| > 0 at mu 1, nu 3 (0.0857722)", d0[-2], d0[-2] > 0),
        ("tail_zero: |DR_0| > 0 at mu 3, nu 3 (0.171544)", d0[0], d0[0] > 0),
        ("tail_plus: |DR_0| > 0 at mu 5, nu 3 (0.0857722)", d0[2], d0[2] > 0),
        ("head_eq: H(-2, 3) > 0", H[-2], H[-2] > 0),
        ("whole_of: 1000 H(-2, 3) > 1.0534 e^2.208", 1000 * H[-2] - LW[-2] * e, 1000 * H[-2] > LW[-2] * e),
        ("head_minus: H(-2, 3) > 0.0011013 e^2.208", H[-2] - LH[-2] / 10 * e, H[-2] > LH[-2] / 10 * e),
        ("head_zero: H(0, 3) > 0.0058818 e^2.208 (0.535097)", H[0] - LH[0] / 10 * e, H[0] > LH[0] / 10 * e),
        ("head_plus: H(2, 3) > 0.33073 e^2.208 (30.0880)", H[2] - LH[2] / 10 * e, H[2] > LH[2] / 10 * e),
        ("whole_minus: H(-2, 3) > 0.010534 e^2.208 (0.0958)", H[-2] - LW[-2] / 100 * e, H[-2] > LW[-2] / 100 * e),
        ("whole_zero: H(0, 3) > 0.021427 e^2.208 (0.1949)", H[0] - LW[0] / 100 * e, H[0] > LW[0] / 100 * e),
        ("whole_plus: H(2, 3) > 1.7464 e^2.208 (15.888)", H[2] - LW[2] / 100000 * e, H[2] > LW[2] / 100000 * e),
        ("exp_3_lt: e^2.208 > 9 (9.0975)", e, e > 9),
    ]
    fails = []
    for name, v, ok in rows:
        if mutate == "true":
            ok = not ok
        print(f"{'ok  ' if ok else 'FAIL'} {name}: {float(v.mid()):.7g}")
        if not ok:
            fails.append(name)
    print(f"H(sh, 3) = {float(H[-2].mid()):.7g}, {float(H[0].mid()):.7g}, {float(H[2].mid()):.7g}; "
          f"e^2.208 = {float(e.mid()):.7g}")
    return fails


def main():
    ctx.prec = opt("prec", 384)
    wv = acb(2 * arb.pi() / arb("1.64389375"))
    part = opt("part", "")
    if part == "lin":
        fails = part_lin(wv, opt("J", 200), opt("mut", ""))
    elif part == "sum":
        fails = part_sum(wv, opt("J", 1600), parse_c(opt("p", "0.3-1.7i")), "--nop" in sys.argv)
    elif part == "points":
        fails = part_points(wv, opt("mutate", ""))
    else:
        raise SystemExit("--part=lin|sum|points")
    for x in fails[:40]:
        print("FAIL", x)
    print(f"{len(fails)} failures" if fails else f"PASS ({part})")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
