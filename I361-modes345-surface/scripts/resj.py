#!/usr/bin/env python3
"""resj.py CENTRE ...: the centre's residual (2j+1+i mu w) Y - c Z, largest modulus by power j and by harmonic. A scratch diagnostic."""
import sys

import numpy as np

args = sys.argv[1:]
sys.argv = [sys.argv[0], "--direct"]
sys.path.insert(0, "C:/Users/nathan/Source/choptuik-361ms345/solver/inner_conv")
import mode_second as ms

for p in args:
    F = ms.fields(*ms.load(p)); jj = np.arange(ms.JF + 1)[:, None]; mu = np.arange(-ms.MF, ms.MF + 1)[None, :]
    r = np.abs((2 * jj + 1 + 1j * mu * F["om"]) * F["Y"] - F["c"] * 0 - ms.mul2(F["c"], F["Z"]))[:100, ms.MF - 150:ms.MF + 151]
    am = np.abs(np.arange(-150, 151))
    print(p, "rho", F["rho"], " by j:", " ".join(f"{j}:{r[j].max():.0e}" for j in (0, 5, 10, 20, 30, 40, 50, 60, 70, 80, 90, 98)))
    print("    by |mu|:", " ".join(f"{m}:{r[:, am == m].max():.0e}" for m in (1, 5, 11, 15, 21, 25, 31, 41, 51)))
