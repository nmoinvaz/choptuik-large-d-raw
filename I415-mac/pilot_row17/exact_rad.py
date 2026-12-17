#!/usr/bin/env python3
"""Control for the pilot's recheck: rebuild discs' inputs with their exact stored radii and compare Lam with the run's.

recheck reloads each ball with FLINT's radius rounding (one unit more in the 30th bit, at most 2^-29 of the radius).
Here each radius is given as a value just below the stored one: the smallest 30-bit radius at or above it is the
stored one, so the reloaded radius is exactly the stored one (asserted). If Lam then equals the run's bit for bit,
the widening is the whole difference that recheck shows.

    python3 exact_rad.py <solver/proof dir> <dir with row_17.json and row_17_inputs.json> [k,k,...]
"""
import json
import os
import sys

sys.path.insert(0, sys.argv[1])
import lemma6b1_disc_M as LDM  # noqa: E402
from flint import arb, arf, acb, ctx  # noqa: E402

D = sys.argv[2]
ks = [int(v) for v in (sys.argv[3] if len(sys.argv) > 3 else "3,7,8").split(",")]
ins = json.load(open(os.path.join(D, "row_17_inputs.json")))
row = json.load(open(os.path.join(D, "row_17.json")))


def exact(p):
    (mm, mx), (rm, rx) = p
    if rm == 0:
        return arb(arf((mm, mx)))
    b = arb(arf((mm, mx)), arf((rm * 2 ** 40 - 1, rx - 40)))
    assert b.mid().man_exp() == (mm, mx) and b.rad().man_exp() == (rm, rx), (b.rad().man_exp(), (rm, rx))
    return b


def ex(z):
    return acb(exact(z[0]), exact(z[1]))


same = True
for k in ks:
    d = ins["discs"][k]
    ctx.prec = ins["disc_prec"]
    res = LDM.certify(ins["M"], ex(d["c"]), [ex(z) for z in d["Y0"]], ex(d["w"]), d["r"], d["n"])
    lam, st = float(res["Lam"].upper()), row["discs"][k]["Lam"]
    same = same and lam == st
    print(f"disc {k}: exact radii, Lam {lam!r}; the run's {st!r}; equal {lam == st}")
print(f"EXACT RADII REPRODUCE THE RUN'S LAM: {same}")
sys.exit(0 if same else 3)
