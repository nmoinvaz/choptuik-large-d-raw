#!/usr/bin/env python3
"""I1302-mac-rs: is rs320w56 - a320w56 (a256w56 resampled to M' 320, against the M' 320 solve) a shift in tau?

    python3 tau_shift.py RS320.npz A320.npz

Fits one delta to every block's difference d_j ~ delta * df_j/dtheta (df/dtheta = (dF/ds) / g'(s), F the M' 320 state's
block as a function of s, by its spectral derivative), each block weighted by 1 / max|F_j|, and prints delta, each field
family's largest |d| / max|F| before and after the shift is removed, and the per-block deltas' spread. Information only.
"""
import json
import sys

import mpmath as mp
import numpy as np


def load(p):
    d = np.load(p)
    return np.asarray(d["zh"], float), np.asarray(d["zl"], float), json.loads(str(d["meta"]))


def gp_of(M, s0, L):
    """g'(s_j) of tau_map's arctan map at s_j = pi j / M, 40 digits (tau_map.g_and_gp's formula)"""
    with mp.workdps(40):
        out = []
        for j in range(M):
            u = mp.pi * j / M - mp.mpf(s0)
            su, cu = mp.sin(u), mp.cos(u)
            out.append(float(1 + (mp.mpf(L) - 1) * (1 - (1 + mp.mpf(L)) * su ** 2) / (cu ** 2 + mp.mpf(L) ** 2 * su ** 2)))
        return np.array(out)


def ds(f, odd):
    """dF/ds of a half-grid block (odd: F(s + pi) = -F(s)) by the full-circle spectral derivative, Nyquist dropped"""
    M = len(f)
    full = np.r_[f, -f] if odd else np.r_[f, f]
    k = np.fft.fftfreq(2 * M, 1.0 / (2 * M))
    k[M] = 0.0
    return np.real(np.fft.ifft(1j * k * np.fft.fft(full)))[:M]


rh, rl, mr = load(sys.argv[1])
ah, al, ma = load(sys.argv[2])
M, K = int(ma["M"]), len(ma["nodes"])
assert int(mr["M"]) == M and mr["map"] == ma["map"]
gp = gp_of(M, *ma["map"])
par = ["odd", "even"] + ["odd", "odd", "even", "even"] * K + ["odd", "even"]
names = ["p1", "c0"] + [f"{f}[{i}]" for i in range(K) for f in "pmac"] + ["m_h", "a_h"]
D, dd, bs = [], [], []
for j, p in enumerate(par):
    F = ah[j * M:(j + 1) * M] + al[j * M:(j + 1) * M]
    D.append(ds(F, p == "odd") / gp)
    dd.append((rh[j * M:(j + 1) * M] + rl[j * M:(j + 1) * M]) - F)
    bs.append(float(np.abs(F).max()))
num = sum(float(np.dot(d, g)) / b ** 2 for d, g, b in zip(dd, D, bs))
den = sum(float(np.dot(g, g)) / b ** 2 for g, b in zip(D, bs))
delta = num / den
print(f"M' {M}, map {ma['map']}: delta {delta:.6e} (in theta)")
fam = {}
per = []
for n, d, g, b in zip(names, dd, D, bs):
    key = n if n in ("p1", "c0", "m_h", "a_h") else n[0]
    before = float(np.abs(d).max()) / b
    after = float(np.abs(d - delta * g).max()) / b
    if float(np.dot(g, g)) > 0:
        per.append(float(np.dot(d, g) / np.dot(g, g)))
    w = fam.setdefault(key, [0.0, "", 0.0, ""])
    if before > w[0]:
        w[0], w[1] = before, n
    if after > w[2]:
        w[2], w[3] = after, n
for key, (b0, n0, a0, n1) in fam.items():
    print(f"{key:>4}: max |d| / max|F| {b0:.3e} ({n0}) before, {a0:.3e} ({n1}) after the shift")
print(f"per-block delta: min {min(per):.6e}, max {max(per):.6e}, median {float(np.median(per)):.6e} ({len(per)} blocks)")
