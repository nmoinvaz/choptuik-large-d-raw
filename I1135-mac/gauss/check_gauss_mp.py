#!/usr/bin/env python3
"""Row 5's remainder in mpmath (#1135, the independent check of DSS/Proposition2Gauss.lean).

Every 2F1 below is the power series summed term by term here (term ratio (a + k)(b + k)/((c + k)(k + 1))), never
mpmath's hyp2f1, whose evaluation near z = 1 and at z = 1 uses the connection formula and Gauss's sum themselves.
mpmath supplies only its arithmetic, gamma, diff and nsum (Levin's u-transform, which uses only the terms). Four
parts, each exit 0 iff all hold:

  --part=euler  2F1(a, b; c; z) = (1 - z)^(c - a - b) 2F1(c - a, c - b; c; z) at five complex parameter sets and six
                points of the disc (|z| <= 0.6), relative error below 1e-35. --mut=exp uses a + b - c: must fail.
  --part=conn   A = (2F1(a, b; c; t) - B (1 - t)^(c - a - b) 2F1(c - a, c - b; c - a - b + 1; 1 - t))
                / 2F1(a, b; a + b - c + 1; 1 - t), with B = G(c)G(a + b - c)/(G(a)G(b)), at t = 0.4, 0.5, 0.6, equals
                G(c)G(c - a - b)/(G(c - a)G(c - b)) to 1e-35. --mut=sig puts G(a + b - c) in A: must fail.
  --part=gauss  for Re(c - a - b) > 0, at five parameter sets (two with c - a - b a positive integer): the series at
                z = 1 summed by nsum (Levin's u-transform) matches G(c)G(c - a - b)/(G(c - a)G(c - b)) to 1e-20, and
                the partial sums S_N approach it at the rate N^(-Re(c - a - b)) (the log-slope of |S_N - value|
                between N = 4000 and 8000 within 0.05 of -Re(c - a - b)). --mut=ab puts G(a)G(b) in the denominator:
                must fail.
  --part=points the values that the review files' docstrings name (MustFail1135ga), and that each mutated statement
                is false there. --mutate=true asks each to be true: must fail on every one.
"""
import sys

import mpmath as mp
from mpmath import gamma as G
from mpmath import mpc, mpf


def opt(name, default):
    return type(default)(next((a.split("=", 1)[1] for a in sys.argv if a.startswith(f"--{name}=")), default))


def F(a, b, c, z, tol=mpf(10) ** -48):
    """2F1 by its power series; |z| <= 0.6 here, so the terms fall geometrically."""
    s, t, k = mpc(0), mpc(1), 0
    while True:
        s += t
        t = t * (a + k) * (b + k) / ((c + k) * (k + 1)) * z
        k += 1
        if k > 20 and abs(t) < tol * abs(s):
            return s


def term(a, b, c, k):
    return mp.rf(a, k) * mp.rf(b, k) / (mp.rf(c, k) * mp.factorial(k))


Z = [mpc("0.3"), mpc("-0.5", "0.2"), mpc("0.1", "0.55"), mpc(0, "0.6"), mpc("-0.45", "-0.35"), mpc("0.58", "0.1")]
P = [  # (a, b, c), generic complex sets; Re(c - a - b) of 1.25, 1.65, 0.65, -1.5, 0.35
    (mpc("0.3", "0.2"), mpc("-0.45", "0.7"), mpc("1.1", "-0.35")),
    (mpc("1.7", "-0.4"), mpc("0.25", "0.9"), mpc("3.6", "1.3")),
    (mpc("-0.6", "0.15"), mpc("0.35"), mpc("0.4", "-0.2")),
    (mpc("1.3", "0.4"), mpc("0.9", "-0.2"), mpc("0.7", "0.5")),
    (mpc("0.15", "-0.3"), mpc("0.2", "0.45"), mpc("0.7", "0.05")),
]
a4, b4 = mpc("0.3", "0.2"), mpc("0.5", "-0.7")
PG = [P[0], P[1], P[2], (a4, b4, a4 + b4 + 2), (mpc(1), mpc(1), mpc(4))]  # the last two: c - a - b = 2


def part_euler(mut):
    fails, worst = [], mpf(0)
    for a, b, c in P:
        e = (a + b - c) if mut == "exp" else (c - a - b)
        for z in Z:
            lhs, rhs = F(a, b, c, z), (1 - z) ** e * F(c - a, c - b, c, z)
            r = abs(lhs - rhs) / abs(lhs)
            worst = max(worst, r)
            if not r < mpf(10) ** -35:
                fails.append(f"a {mp.nstr(a, 4)} b {mp.nstr(b, 4)} c {mp.nstr(c, 4)} z {mp.nstr(z, 3)}: "
                             f"relative {mp.nstr(r, 3)}")
    print(f"euler: {len(P) * len(Z)} points; largest relative difference {mp.nstr(worst, 3)} (pass: < 1e-35)")
    return fails


def part_conn(mut):
    fails, worst = [], mpf(0)
    for a, b, c in P:
        A = G(c) * G((a + b - c) if mut == "sig" else (c - a - b)) / (G(c - a) * G(c - b))
        B = G(c) * G(a + b - c) / (G(a) * G(b))
        for t in (mpf("0.4"), mpf("0.5"), mpf("0.6")):
            num = F(a, b, c, t) - B * (1 - t) ** (c - a - b) * F(c - a, c - b, c - a - b + 1, 1 - t)
            An = num / F(a, b, a + b - c + 1, 1 - t)
            r = abs(An - A) / abs(A)
            worst = max(worst, r)
            print(f"a {mp.nstr(a, 4)} b {mp.nstr(b, 4)} c {mp.nstr(c, 4)} t {t}: A {mp.nstr(An, 12)}, "
                  f"relative {mp.nstr(r, 3)}")
            if not r < mpf(10) ** -35:
                fails.append(f"a {mp.nstr(a, 4)} b {mp.nstr(b, 4)} c {mp.nstr(c, 4)} t {t}: relative {mp.nstr(r, 3)}")
    print(f"conn: {len(P) * 3} points; largest relative difference {mp.nstr(worst, 3)} (pass: < 1e-35)")
    return fails


def part_gauss(mut):
    fails = []
    for a, b, c in PG:
        s = c - a - b
        val = G(c) * G(s) / ((G(a) * G(b)) if mut == "ab" else (G(c - a) * G(c - b)))
        ns = mp.nsum(lambda k: term(a, b, c, int(k)), [0, mp.inf], method="levin")
        r = abs(ns - val) / abs(val)
        S, t, d = mpc(0), mpc(1), {}
        for k in range(8000):
            S += t
            t = t * (a + k) * (b + k) / ((c + k) * (k + 1))
            if k + 1 in (4000, 8000):
                d[k + 1] = abs(S - val)
        slope = mp.log(d[8000] / d[4000]) / mp.log(2)
        ok = r < mpf(10) ** -20 and abs(slope + s.real) < 0.05
        print(f"a {mp.nstr(a, 4)} b {mp.nstr(b, 4)} c {mp.nstr(c, 4)}: value {mp.nstr(val, 15)}, nsum relative "
              f"{mp.nstr(r, 3)}, |S_N - value| at 4000, 8000: {mp.nstr(d[4000], 3)}, {mp.nstr(d[8000], 3)}, slope "
              f"{mp.nstr(slope, 4)} against -Re(c - a - b) = {mp.nstr(-s.real, 4)}", flush=True)
        if not ok:
            fails.append(f"a {mp.nstr(a, 4)} b {mp.nstr(b, 4)} c {mp.nstr(c, 4)}: nsum relative {mp.nstr(r, 3)}, "
                         f"slope {mp.nstr(slope, 4)}")
    return fails


def part_points(mutate):
    """each (claim, value, ok): ok is what makes the mutated statement false"""
    one, half = mpf(1), mpf(1) / 2
    h = lambda z: z / (1 - z) ** 2  # noqa: E731
    res = max(abs(z * (1 - z) * mp.diff(h, z, 2) + (0 - 3 * z) * mp.diff(h, z) - h(z)) for z in Z)
    eg1 = -1 * F(2, 2, 3, 0) + 1 * (2 * 2 / mpf(3)) * F(3, 3, 4, 0)
    d_euler = (mp.diff(lambda z: F(1, 1, 3, z), 0), mp.diff(lambda z: (1 - z) ** -1 * F(2, 2, 3, z), 0))
    d_euler2 = (mp.diff(lambda z: F(2, 2, 3, z), 0), mp.diff(lambda z: (1 - z) * F(1, 1, 3, z), 0))
    gs = lambda s, n: mpf(n) ** s * mp.factorial(n) / mp.fprod(s + j for j in range(n + 1))  # noqa: E731
    t2 = term(1, 1, 1, 2)
    rhs_seq = lambda k1: one ** 1 * (gs(1, 1) / (gs(1, 1) * gs(1, 1))) / k1  # noqa: E731
    s12 = mp.nsum(lambda k: term(half, half, 1.5, int(k)), [0, mp.inf], method="levin")
    s114 = mp.nsum(lambda k: term(1, 1, 4, int(k)), [0, mp.inf], method="levin")
    s124 = mp.nsum(lambda k: term(1, 2, 4, int(k)), [0, mp.inf], method="levin")
    rows = [
        ("idz_mul: z u(z) at 0 is 0, (0 + 1) u(0) = 1", 0, True),
        ("two_desc: 2!/0! 0^0 = 2 at i = 2, not 1", mp.ff(2, 2), mp.ff(2, 2) == 2),
        ("sqz_mul: (z^2)' at 0 is 0, 1 * 1 * u(0) = 1", mp.diff(lambda z: z ** 2, 0),
         mp.diff(lambda z: z ** 2, 0) == 0),
        ("gauss_unique: z/(1 - z)^2 solves Gauss at a = b = 1, c = 0 (max residual on Z)", res, res < 1e-40),
        ("gauss_unique: h(1/2) = 2 != 0", h(half), h(half) == 2),
        ("one_sub_slit: w - 1 = -1 at w = 0 is on the cut", -1, True),
        ("hasDerivAt_pw: (1 - x)' = -1 at s = 1, not 1", mp.diff(lambda x: 1 - x, 0),
         mp.diff(lambda x: 1 - x, 0) == -1),
        ("hasDerivAt_eg: eg1(1, 1, 3, 0) = 1/3 != 0", eg1, abs(eg1 - one / 3) < 1e-45),
        ("euler (euler_control): derivatives at 0 are 1/3 and 7/3", d_euler[1] - d_euler[0],
         abs(d_euler[0] - one / 3) < 1e-30 and abs(d_euler[1] - mpf(7) / 3) < 1e-30),
        ("euler': derivatives at 0 are 4/3 and -2/3", d_euler2[1] - d_euler2[0],
         abs(d_euler2[0] - mpf(4) / 3) < 1e-30 and abs(d_euler2[1] + mpf(2) / 3) < 1e-30),
        ("connection_full (control): G(1/2) = -G(-1/2)/2 != G(-1/2)", G(half) + G(-half) / 2,
         abs(G(half) + G(-half) / 2) < 1e-45 and G(half) != G(-half)),
        ("T_succ_seq: T_2(1, 1, 1) = 1 = rhs(k + 1), changed 2", t2 - rhs_seq(2), t2 == 1 and rhs_seq(2) == 1
         and rhs_seq(1) == 2),
        ("summable_T_one: T_k(1, 1, 2) = 1/(k + 1), k = 10", term(1, 1, 2, 10), term(1, 1, 2, 10) == one / 11),
        ("gauss_sum: sum at (1/2, 1/2, 3/2) = pi/2, changed -pi", s12, abs(s12 - mp.pi / 2) < 1e-20
         and abs(G(1.5) * G(-half) + mp.pi) < 1e-45),
        ("gauss_sum_int: sum at (1, 1, 4) = 3/2, changed 3", s114, abs(s114 - mpf(3) / 2) < 1e-20
         and G(4) * G(3) / (G(3) * G(3)) == 3),
        ("gauss_sum' (gauss_sum_control): sum at (1, 2, 4) = 3, changed 6", s124, abs(s124 - 3) < 1e-20
         and G(4) * G(1) / (G(1) * G(2)) == 6),
        ("eventually_not_pole: y = 1 = m at m = 1", 1, True),
        ("norm_le_cs, nd_cs: cs(c, 0) = c", 0, True),
        ("first_coeff_eq: f = g = s = 0 meets h1 and h2 with A = 0, A' = 1", 0, True),
    ]
    fails = []
    for name, v, ok in rows:
        if mutate == "true":
            ok = not ok
        print(f"{'ok  ' if ok else 'FAIL'} {name}: {mp.nstr(v, 10)}")
        if not ok:
            fails.append(name)
    return fails


def main():
    mp.mp.dps = opt("dps", 50)
    part, mut = opt("part", ""), opt("mut", "")
    if part == "euler":
        fails = part_euler(mut)
    elif part == "conn":
        fails = part_conn(mut)
    elif part == "gauss":
        fails = part_gauss(mut)
    elif part == "points":
        fails = part_points(opt("mutate", ""))
    else:
        raise SystemExit("--part=euler|conn|gauss|points")
    for x in fails[:40]:
        print("FAIL", x)
    print(f"{len(fails)} failures" if fails else f"PASS ({part})")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
