"""Numerical cross-check of Lemma B5.1 (1)-(2), C_selection 10.1.

(1) integrates Phi' = 1/(x(1-x^2)) (Proposition 3) from x = 1/2 along half circles above and below
x = 1 to x = 2, 3, 5, and compares with w(x) +- i pi/2; it shares only Phi' with the Lean proof.
(2) compares n w = -(n/2) log(1 - 1/(nu)) with the series and the bounds at random complex u.
--mutate=sign flips the expected half-monodromy, --mutate=coef doubles the 1/(4nu^2) term; each must fail.
"""
import random
import sys

import mpmath as mp

mp.mp.dps = 40
mut = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--mutate=")), "")
ok = True


def dphi(x):
    return 1 / (x * (1 - x * x))


def w(x):
    return -mp.log(1 - 1 / x ** 2) / 2


phi_half = mp.log(mp.mpf(1) / 2) - mp.log(1 - mp.mpf(1) / 4) / 2
for X in (2, 3, 5):
    for s in (+1, -1):
        c, r = (mp.mpf(1) / 2 + X) / 2, (X - mp.mpf(1) / 2) / 2
        path = lambda t: c - r * mp.exp(-s * 1j * t)  # t: 0 -> pi, from 1/2 to X above (s=+1) or below
        dpath = lambda t: r * s * 1j * mp.exp(-s * 1j * t)
        val = phi_half + mp.quad(lambda t: dphi(path(t)) * dpath(t), [0, mp.pi / 2, mp.pi])
        assert mp.sign(path(mp.pi / 2).imag) == s
        sign = -s if mut == "sign" else s
        want = w(mp.mpf(X)) + sign * 1j * mp.pi / 2
        err = abs(val - want)
        good = err < mp.mpf(10) ** -30
        ok &= good
        print(f"(1) x={X} {'upper' if s > 0 else 'lower'}: |Phi - (w {'+' if sign > 0 else '-'} i pi/2)| = {mp.nstr(err, 3)} {'OK' if good else 'BAD'}")

random.seed(1135)
worst_b, worst_r, worst_s = 0, 0, 0
for _ in range(2000):
    n = mp.mpf(10) ** random.uniform(0, 6)
    a = mp.mpf(random.uniform(-0.5, 2.5)) * mp.pi / 2  # arg u beyond the matching sector
    m = mp.mpf(10) ** random.uniform(mp.log10(2 / n), 2)
    u = m * mp.expjpi(a / mp.pi)
    nw = -(n * mp.log(1 - 1 / (n * u))) / 2
    c2 = (2 if mut == "coef" else 1) / (4 * n * u ** 2)
    head = 1 / (2 * u) + c2 + 1 / (6 * n ** 2 * u ** 3)
    tail = abs(nw - head) * n ** 3 * abs(u) ** 4  # remainder <= 1/(4 n^3 |u|^4) for |nu| >= 2
    worst_s = max(worst_s, tail)
    b = abs(nw - 1 / (2 * u)) * 2 * n * abs(u) ** 2
    worst_b = max(worst_b, b)
    if 2 * n * abs(u) ** 2 >= 1:
        r = mp.exp(-nw) / mp.exp(-1 / (2 * u)) - 1
        worst_r = max(worst_r, abs(r) * n * abs(u) ** 2)
for name, v, lim in (("series head, |nw - 3 terms| n^3|u|^4", worst_s, mp.mpf(1) / 4),
                     ("bound |nw - 1/(2u)| 2n|u|^2", worst_b, 1), ("|r| n|u|^2", worst_r, 1)):
    good = v <= lim
    ok &= good
    print(f"(2) {name}: max {mp.nstr(v, 6)} <= {mp.nstr(lim, 3)} {'OK' if good else 'BAD'}")
n = mp.mpf(1000)
for u in (2 / n, 4 / n, 1 / mp.sqrt(n)):
    lo = (-(n * mp.log(1 - 1 / (n * u))) / 2 - 1 / (2 * u)) * 4 * n * u ** 2
    good = lo >= 1
    ok &= good
    print(f"(2) sharpness at n=1000, u={mp.nstr(u, 3)}: (nw - 1/(2u)) 4nu^2 = {mp.nstr(lo, 6)} >= 1 {'OK' if good else 'BAD'}")
print("all checks pass" if ok else "a check FAILED")
sys.exit(0 if ok else 1)
