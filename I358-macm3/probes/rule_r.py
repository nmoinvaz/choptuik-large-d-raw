#!/usr/bin/env python3
"""Rule R of the #358 plan on a run's last subcritical central field: valid triples of extrema in order, each with its
own T* estimate; stop at the first triple whose last extremum lies within 5 dx of its T*; read the mean of the triples
before that whose last extremum lies within 0.01 of its T*. Prints every triple and the reading.

    python3 rule_r.py PREFIX [PREFIX ...]        # <prefix>_central_sub.npy and <prefix>_result.json
"""
import json
import sys

import numpy as np

LO, HI = 5.0, 0.01  # in dx, and in central proper time


def triples(t, chi):
    d = np.diff(chi)
    tk = t[np.where(np.sign(d[1:]) != np.sign(d[:-1]))[0] + 1]
    out = []
    for k in range(1, len(tk) - 1):
        a, b = tk[k] - tk[k - 1], tk[k + 1] - tk[k]
        rho = b / a
        if 0 < rho < 1:
            out.append((tk[k + 1], -2 * np.log(rho), tk[k + 1] + b * rho / (1 - rho)))
    return out


def rule_r(trip, dx):
    sel = []
    for tc, De, Ts in trip:
        if Ts - tc < LO * dx:
            break
        if Ts - tc <= HI:
            sel.append(De)
    return sel


if __name__ == "__main__":
    for p in sys.argv[1:]:
        c = np.load(p + "_central_sub.npy")
        dx = json.load(open(p + "_result.json"))["dx"]
        trip = triples(c[:, 0], c[:, 1])
        sel = rule_r(trip, dx)
        print(p, "dx", dx)
        for j, (tc, De, Ts) in enumerate(trip[:12], 1):
            print(f"  triple {j}: Delta {De:.4f}  (T* - t_c) {Ts - tc:.5f} = {(Ts - tc) / dx:.1f} dx")
        print(f"  rule R: {len(sel)} triples {[round(x, 4) for x in sel]}, reading "
              f"{np.mean(sel):.4f}" if sel else "  rule R: no triple in the window")
