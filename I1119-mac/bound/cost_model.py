#!/usr/bin/env python3
"""series.rs's pair_cost() at digit width b (plan() with DB = b), octo-double (NP = 8): seconds and ns per product term
(la lb) of one block pair, one FFT of length L against tiles of at most 4096 terms (L = 2^13 at 16-bit digits)."""
import math, sys

def plan(prec, ha, hb, la, lb, b):
    t = (prec + max(ha, hb) + 7 + b - 1) // b
    t += t % 2
    w = b * t - 2
    lg = math.ceil(math.log2(t * min(la, lb)))
    q0 = min(max(0, (2 * w - ha - hb - 2 - prec - 14 - lg) // b), 2 * t - 2)
    nq = -(-(2 * t - 1 - q0) // 2) * 2
    return t, q0, nq

def pair_cost(prec, h, la, lb, b, nout=None):
    t, q0, nq = plan(prec, h, h, la, lb, b)
    lc = la + lb - 1 if nout is None else min(la + lb - 1, nout)
    l = 1 << (la + lb - 1 - 1).bit_length() if la + lb - 1 > 1 else 1
    prods = sum(min(q, t - 1) - max(0, q - (t - 1)) + 1 for q in range(q0, 2 * t - 1))
    bfly = (l // 2) * max(math.log2(l), 1.0)
    return (0.76e-6 * (la + lb) + 6.5e-9 * (t + nq // 2) * bfly + 6.2e-9 * (l // 2 + 1) * prods + 1.1e-6 * lc), t

if __name__ == "__main__":
    prec = 424
    for h in (128, 32):
        print(f"# octo-double, spread {h}; ns per product term la*lb (la = lb = L/2); tiles of 4096 at 16 bits")
        print("  L       tiled(16b)   " + "  ".join(f"b={b:<2}(t={plan(prec,h,h,1<<12,1<<12,b)[0]:<2})" for b in (16, 14, 13, 12, 11, 10)))
        for m in range(13, 18):
            l = 1 << m
            la = l // 2
            tiles = -(-la // 4096)
            tc = sum(pair_cost(prec, h, min(4096, la - 4096 * i), min(4096, la - 4096 * j), 16)[0] for i in range(tiles) for j in range(tiles))
            row = "  ".join(f"{pair_cost(prec, h, la, la, b)[0] / (la * la) * 1e9:<12.2f}" for b in (16, 14, 13, 12, 11, 10))
            print(f"  2^{m:<5} {tc / (la * la) * 1e9:<12.2f} {row}")
