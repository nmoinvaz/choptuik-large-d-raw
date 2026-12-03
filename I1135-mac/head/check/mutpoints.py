#!/usr/bin/env python3
"""The numbers behind the data-dependent mutated statements of review/MustFail1135zy and zz (#1135, row 21): each
mutated statement's two sides at the point its docstring names, in python-flint arb. The values of Hmu and |ΔR_j| come
from route3_cancel.dr_builder, as in check_head_arb.py. Exit 0 iff every mutated statement is false at its point.

    python3 scratch1135/head/review/mutpoints.py [--mutate=true]

--mutate=true asks for each mutated statement to be true at its point instead (must fail)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "solver", "proof"))
from flint import acb, arb, ctx  # noqa: E402

import route3_cancel as R  # noqa: E402

ctx.prec = 384
MUT = "--mutate=true" in sys.argv
w = 2 * arb.pi() / arb("1.64389375")
L = arb(208756851758619) / 10 ** 14
WH, WL, T1H = arb(9555341) / 2500000, arb(382213) / 100000, arb(4260711) / 1000000
t1 = abs(acb(1, w) * acb(2, w)) / 4
A = (2 + t1) ** 2 / 8


def c2(nu):
    return (nu + 2) * w / 2 + nu * w / 2 + nu * (nu + 2) * w ** 2 / 8


def gpoly(nu):
    return 2 + arb(4) * (2 * nu - 1) / 3 + (2 * nu + 2) * WH + nu * (nu + 2) * WH ** 2 / 4


def Gq(N, P, nu):
    return N * P * ((2 + T1H) ** 2 / 8) * gpoly(nu) + 2 * nu * (27 * P / (2 * WL))


def terms(nu, sh):
    labels = [(1, acb(0, -1), 0), (-1, acb(0, 1), 0), (nu + sh, acb(1), 1)]
    if sh != 0:
        labels.append((nu, acb(0), 1))
    j0 = max(2 * nu, 10)
    DR, _, _ = R.dr_builder(labels, nu, j0 + 2, acb(w), 1, "")
    return [abs(DR(j)) for j in range(j0)]


def H(nu, sh):
    return sum(terms(nu, sh), arb(0))


def e(x):
    return arb(x).exp()


fails = 0


def false_if(name, lhs, rhs, point):
    """The mutated statement is lhs ≤ rhs; it is false iff lhs > rhs."""
    global fails
    false = bool(lhs > rhs)
    ok = (not false) if MUT else false
    fails += not ok
    print(f"{'OK  ' if ok else 'FAIL'} {name:16s} at {point}: {float(lhs.mid()):.6e} against {float(rhs.mid()):.6e}"
          f" -> {'false' if false else 'not shown false'}")


d3 = terms(3, -2)
R0 = 3 * A * 2 + 27 / (2 * w)
R1 = 3 * A * (arb(4) / 3 + c2(3) * (1 / arb("0.5") - 1 / arb("1.5"))) + 27 / (2 * w)
pt = "w = ω, ν = 3, μ = 1, p = 1, P = 1"
print(f"t ω 1 = {float(t1.mid()):.6f}, c2 ω 3 = {float(c2(3).mid()):.4f}, |ΔR_0| = {float(d3[0].mid()):.6e}, "
      f"|ΔR_1| = {float(d3[1].mid()):.6e} at ν = 3, sh = −2")
false_if("dR_zero_le", 1000 * d3[0], R0, pt)
false_if("sum_dR_le", 1000 * d3[0], R0, pt + ", n = 0")
false_if("dR_succ_le", 1000000 * d3[1], R1, pt + ", n = 0")
false_if("Hmu_le_Gq", Gq(6, 1, 5), H(5, 0), "sh = 0, ν = 5, P = 1 (reversed: Gq ≤ Hmu)")
for name, c, nu, sh in (("head_minus_far", arb(11013) / 10 ** 6, 21, -2), ("head_zero_far", arb(58818) / 10 ** 6, 19, 0),
                        ("head_plus_far", arb(33073) / 10 ** 4, 31, 2)):
    false_if(name, H(nu, sh), c * L ** (-nu), f"ν = {nu} (L⁻ᵛ in place of Lᵛ)")
false_if("head_zero_L", H(3, 0), arb(58818) / 10 ** 7 * L ** 3, "ν = 3 (a tenth)")
false_if("head_plus_L", H(3, 2), arb(33073) / 10 ** 5 * L ** 3, "ν = 3 (a tenth)")
false_if("head_zero_le", H(3, 0), arb(58818) / 10 ** 7 * e(arb(2208) / 1000), "ν = 3 (a tenth)")
false_if("head_plus_le", H(3, 2), arb(33073) / 10 ** 5 * e(arb(2208) / 1000), "ν = 3 (a tenth)")
false_if("head_minus_le", H(3, -2), arb(11013) / 10 ** 7 * e(arb(2208) / 1000), "ν = 3 (a tenth)")
for name, c, cw in (("whole_minus_le", arb(284492) / 10000, arb(10534) / 100000),
                    ("whole_zero_le", arb(568735) / 10000, arb(21427) / 100000),
                    ("whole_plus_le", arb(4766110), arb(17464))):
    false_if(name, c * 3 / 9, cw * e(arb(2208) / 1000), "ν = 3, T at its bound, Hmu ≥ 0 dropped")
false_if("whole_of_L", arb(3), e(arb(736) / 1000), "ν = 1, Λh = Λw = 1, C = 0, T = 0, H = 3 at 1")
false_if("L_le_exp", L, e(arb(735) / 1000), "Λ = 1, ν = 1 (0.735)")
false_if("chk_le/chk_sound", H(3, -2), arb(11013) / 10 ** 6 / 2 * L ** 3, "ν = 3, sh = −2 (half)")
false_if("above_sound", arb(1) / 5, H(3, -2), "ν = 3, sh = −2, 1/10 · 2 < H")
print(f"L³ = {float((L ** 3).mid()):.6f}, e^2.208 = {float(e(arb(2208) / 1000).mid()):.6f}")
print(f"{fails} failures")
sys.exit(1 if fails else 0)
