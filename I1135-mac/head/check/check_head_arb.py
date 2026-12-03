#!/usr/bin/env python3
"""The Lean kernel's balls of DR_j/K_nu against python-flint arb (#1135, row 21's independent check).

Each line of the Lean dump (scratch1135/head/dump/Dump.lean) is `nu sh j re.m re.r im.m im.r ok`, the ball
[(m - r)/2^S, (m + r)/2^S] per component, S = 256, of the term DR_j/K_nu of the model M3(nu + sh, 1) that the kernel's
`headTerm` encloses. This script encloses the same term with route3_cancel.dr_builder (the exact order-3 recursion,
python-flint arb at --prec bits, written for #982 from notes/P6_route3.md) and requires, at every (nu, sh, j), that
the two balls meet, compared exactly as dyadic rationals, that every Lean flag is set, and that the dump has every
j < j0 = max(2 nu, 10) of every odd nu in the range. Exit 0 iff all hold. It also prints arb's enclosures of
H = sum_j |DR_j| and of |DR_0| at each (nu, sh) (the points of the review files' mutated statements).

    python3 check_head_arb.py --lean=dump/lean_balls.txt                must pass
    python3 check_head_arb.py --lean=dump/lean_balls_f2flip.txt         Lean evaluator with F2's sign flipped: must fail
    python3 check_head_arb.py --lean=dump/lean_balls.txt --mut=demix    arb side with E scaled by 3/2: must fail
"""
import math
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "solver", "proof"))
from flint import acb, arb, ctx  # noqa: E402

import route3_cancel as R  # noqa: E402


def opt(name, default):
    return type(default)(next((a.split("=", 1)[1] for a in sys.argv if a.startswith(f"--{name}=")), default))


S = 256
RANGE = {-2: range(3, 22, 2), 0: range(3, 20, 2), 2: range(3, 32, 2)}


def exact(x):
    """an exact arb as a Fraction"""
    m, e = x.man_exp()
    m, e = int(m), int(e)
    return Fraction(m * 2 ** e) if e >= 0 else Fraction(m, 2 ** (-e))


def ends(x):
    return exact(x.lower()), exact(x.upper())


def main():
    lean = opt("lean", "")
    prec = opt("prec", 384)
    mut = opt("mut", "")
    ctx.prec = prec
    wv = acb(2 * arb.pi() / arb("1.64389375"))
    balls = {}
    with open(lean) as f:
        for line in f:
            if line.strip():
                nu, sh, j, rm, rr, im, ir, ok = line.split()
                balls[(int(nu), int(sh), int(j))] = (int(rm), int(rr), int(im), int(ir), ok == "true")
    want = {(nu, sh, j) for sh, nus in RANGE.items() for nu in nus for j in range(max(2 * nu, 10))}
    fails = []
    if set(balls) != want:
        fails.append(f"dump keys: {len(want - set(balls))} missing, {len(set(balls) - want)} extra")
    P = 2 ** S
    worst_rel, worst_arb, n = 0.0, 0.0, 0
    for sh, nus in RANGE.items():
        for nu in nus:
            j0 = max(2 * nu, 10)
            labels = [(1, acb(0, -1), 0), (-1, acb(0, 1), 0), (nu + sh, acb(1), 1)]
            if sh != 0:
                labels.append((nu, acb(0), 1))
            DR, _, _ = R.dr_builder(labels, nu, j0 + 2, wv, 1, mut)
            H, a0 = arb(0), abs(DR(0))
            for j in range(j0):
                H += abs(DR(j))
                if (nu, sh, j) not in balls:
                    continue
                rm, rr, im, ir, ok = balls[(nu, sh, j)]
                v = DR(j)
                n += 1
                if not ok:
                    fails.append(f"nu {nu} sh {sh} j {j}: Lean flag clear")
                    continue
                bad = []
                for comp, x, (lm, lr) in (("re", v.real, (rm, rr)), ("im", v.imag, (im, ir))):
                    lo, hi = ends(x)
                    llo, lhi = Fraction(lm - lr, P), Fraction(lm + lr, P)
                    if hi < llo or lhi < lo:
                        bad.append(f"{comp}: arb [{float(lo):.6e}, {float(hi):.6e}] Lean [{float(llo):.6e}, "
                                   f"{float(lhi):.6e}]")
                if bad:
                    fails.append(f"nu {nu} sh {sh} j {j}: disjoint, " + "; ".join(bad))
                av = float(abs(v).mid())
                if av > 0:
                    worst_rel = max(worst_rel, max(rr, ir) / P / av)
                    worst_arb = max(worst_arb, float(max(v.real.rad(), v.imag.rad())) / av)
            print(f"nu {nu:2d} sh {sh:+d}: {j0} terms; H = sum |DR_j| in [{float(H.lower()):.6e}, "
                  f"{float(H.upper()):.6e}], |DR_0| in [{float(a0.lower()):.6e}, {float(a0.upper()):.6e}]", flush=True)
    print(f"{n} terms compared; largest Lean radius / |term| {worst_rel:.2e}, largest arb radius / |term| "
          f"{worst_arb:.2e} (prec {prec})")
    for x in fails[:40]:
        print("FAIL", x)
    print(f"{len(fails)} failures" if fails else "PASS: every arb ball meets its Lean ball")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
