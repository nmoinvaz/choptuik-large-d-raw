#!/usr/bin/env python3
"""Proved worst-case error bound of series.rs's float-FFT integer convolution, per length L = 2^m and digit width b.

Every value the inverse transform produces (before rounding to an integer) is within B of the exact integer weight:

    B = K [ kappa + (1 + kappa) (u + eta) ],   K = n 2^(2b-2) (L + 1)
    eta = (1 + rho)^m - 1,   rho = (1 + sqrt 5) u + mu   (stage error: sum and product roundings, twiddle error mu)
    eps = sqrt 2 eta (1 + u) + u                          (unpacked spectra, relative to their largest L2 norm)
    kappa = 2 eps + eps^2 + 2 sqrt 2 n u (1 + eps)^2      (spectrum products and their fma chains)

n = most digit products of one weight (min(q + 1, 2t - 1 - q) <= t), L + 1 >= 2 sqrt(la lb) for la + lb - 1 <= L.
Derivation: notes/RELAXED_RANGE.md section 7.  Usage: fft_bound.py [--check sweep.log]
"""
import math, sys

U = 2.0 ** -53
SQ2, SQ5 = math.sqrt(2.0), math.sqrt(5.0)
MU = {
    # libm cos/sin of the f64 angle -2 pi k / L: angle error 1.35 u pi, libm within 1 ulp (<= u) per component
    "libm": 1.35 * math.pi * U + SQ2 * U,
    # cos, sin from DD (7.85 u^2), each rounded to nearest f64: half an ulp (<= u/2) per component
    "dd": SQ2 * 0.5 * U * (1 + 2.0 ** -40),
}


def bound(m, b, t, mu, n=None):
    n = t if n is None else n
    L = 1 << m
    rho = (1 + SQ5) * U + mu
    eta = (1 + rho) ** m - 1
    eps = SQ2 * eta * (1 + U) + U
    kappa = 2 * eps + eps * eps + 2 * SQ2 * n * U * (1 + eps) ** 2
    K = n * 2.0 ** (2 * b - 2) * (L + 1)
    return K * (kappa + (1 + kappa) * (U + eta))


def digits(prec, h, b):
    """plan(): t = ceil((prec + h + 7) / b), rounded up to even"""
    t = (prec + h + 7 + b - 1) // b
    return t + t % 2


def widest(m, prec, h, mu, lim, lo=8, hi=16):
    for b in range(hi, lo - 1, -1):
        if bound(m, b, digits(prec, h, b), mu) < lim:
            return b
    return None


if __name__ == "__main__":
    if "--check" in sys.argv:
        # every measured worst case of the model must lie under its proved bound
        path = sys.argv[sys.argv.index("--check") + 1]
        bad = 0
        n = 0
        for ln in open(path):
            f = ln.split()
            if len(f) < 14 or f[0] != "m":
                continue
            m, b, t, tw = int(f[1]), int(f[5]), int(f[7]), f[9]
            err = float(f[13])
            B = bound(m, b, t, MU["libm" if tw == "libm" else "dd"])
            n += 1
            if err >= B:
                bad += 1
                print("MEASURED ABOVE BOUND:", ln.strip())
        print(f"{n} measurements, {bad} above their bound")
        sys.exit(1 if bad else 0)
    for name, mu in MU.items():
        print(f"## twiddle error mu = {mu / U:.2f} u ({name})")
        for prec, h in ((424, 128), (424, 32), (212, 128), (106, 128)):
            print(f"# prec {prec}, spread {h}: B(L, b) with t = {digits(prec, h, 16)} at 16 bits")
            print("  m  L        " + "".join(f"b={b:<2}      " for b in range(16, 9, -1)) + "  widest b: B<1/4, B<1/2")
            for m in range(12, 18):
                row = "".join(f"{bound(m, b, digits(prec, h, b), mu):<9.3g} " for b in range(16, 9, -1))
                print(f"  {m:<2} {1 << m:<8} {row}  {widest(m, prec, h, mu, 0.25)}, {widest(m, prec, h, mu, 0.5)}")
