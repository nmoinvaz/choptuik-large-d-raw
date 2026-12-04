#!/usr/bin/env python3
"""B3 of BAR.md: a plant along the direction the polish moved the state, at D 70.

    python3 -I valley.py build OUT.npz [--c C]           (kernel venv's python; hpkernel.driver for load_q and save_q)
    python3 -I valley.py check REC.jsonl OUT.npz         (B3a on the saved start, B3b and B3c on the record)
    python3 -I valley.py --selftest

z' = P + c (S - P) over every component as an exact sum, S the stored state (inputs/), P its unplanted polish (states/),
c = 10 x err / (Delta_S - Delta_P) unless --c is given. c = 1 returns S and c = 0 returns P array for array.
--selftest: the construction at -c must fail B3a, and a polish that returns its input must fail B3b.
"""
import csv
import json
import os
import sys
from fractions import Fraction

import mpmath as mp
import numpy as np

mp.mp.dps = 80
HERE = os.path.dirname(os.path.abspath(__file__))
S_PATH = os.path.join(HERE, "inputs", "pin5_D70.1146.npz")
P_PATH = os.path.join(HERE, "states", "pin5_D70.1146_full.npz")
TABLE = os.path.expanduser("~/Source/choptuik-1176/hp/data/delta_all.csv")
AGREE, OFFSET_REL = 1e-24, 1e-9


def exact(z):
    return [sum((Fraction(float(p[i])) for p in z), Fraction(0)) for i in range(len(z[0]))]


def split(vals, nparts):
    parts = [np.zeros(len(vals)) for _ in range(nparts)]
    for i, v in enumerate(vals):
        for k in range(nparts):
            parts[k][i] = float(v)
            v -= Fraction(float(parts[k][i]))
    return parts


def row_err(D):
    rows = list(csv.DictReader(open(TABLE)))
    r = min(rows, key=lambda r: abs(float(r["D"]) - D))
    return Fraction(r["err"]), Fraction(r["Delta"])


def construct(c=None):
    from hpkernel.driver import load_q
    zs, m = load_q(S_PATH)
    zp, _ = load_q(P_PATH)
    vs, vp = exact(zs), exact(zp)
    err, _ = row_err(float(m["D"]))
    if c is None:
        c = 10 * err / (vs[-1] - vp[-1])
    c = Fraction(c)
    return [p + c * (s - p) for s, p in zip(vs, vp)], vs, vp, c, err, m, len(zs)


def b3a(vz, vp, err, c_sign=1):
    """the realized offset of Delta against P's, in units of 10 x err"""
    off = vz[-1] - vp[-1]
    return abs(off / (10 * err) - c_sign) <= OFFSET_REL, float(off)


def build(out, c):
    from hpkernel.driver import load_q, save_q
    vz, vs, vp, c, err, m, n = construct(c)
    ok, off = b3a(vz, vp, err)
    z = split(vz, n)
    save_q(out, z, dict(load_q(S_PATH)[1], solver="qd-valley"))
    print(f"c {float(c):.9g}, realized Delta' - Delta_P {off:.6e} (10 x err {float(10 * err):.6e}), B3a offset "
          f"{'ok' if ok else 'FAIL'}")
    # round trip of the saved file against the exact sum, then c = 1 and c = 0
    zr, _ = load_q(out)
    back = max(abs(a - b) for a, b in zip(exact(zr), vz))
    print(f"saved start differs from the exact sum by {float(back):.2e}")
    for cc, ref, name in ((1, vs, "S"), (0, vp, "P")):
        v2 = construct(cc)[0]
        same = all(a == b for a, b in zip(split(v2, n)[0], split(ref, n)[0])) and v2 == ref
        print(f"c = {cc} returns {name}: {'ok' if same else 'FAIL'}")
        ok = ok and same
    return 0 if ok and back < Fraction(1, 10 ** 60) else 1


def b3bc(rec, vp, err, start_delta, planted_in=None):
    pol = sum((mp.mpf(p) for p in rec["Delta_q"]), mp.mpf(0))
    if planted_in is not None:
        pol = mp.mpf(planted_in)
    ref = mp.mpf(vp[-1].numerator) / mp.mpf(vp[-1].denominator)
    b = bool(rec["conv"]) and abs(pol - ref) <= AGREE
    c = abs(pol - mp.mpf(start_delta.numerator) / mp.mpf(start_delta.denominator)) > mp.mpf(err.numerator) / mp.mpf(err.denominator)
    return b, c, pol - ref


def check(recpath, out):
    from hpkernel.driver import load_q
    vz, vs, vp, c, err, m, n = construct(None)
    zr, _ = load_q(out)
    ok_a, off = b3a(exact(zr), vp, err)
    rec = json.loads(open(recpath).readline())
    b, cc, d = b3bc(rec, vp, err, exact(zr)[-1])
    print(f"B3a {'ok  ' if ok_a else 'FAIL'} start offset {off:.6e}")
    print(f"B3b {'ok  ' if b else 'FAIL'} conv {rec['conv']}, |F| {rec['hist'][0]['F']:.2e} -> {rec['F']:.2e}, {rec['steps']} steps, "
          f"{rec['seconds']} s; polish - P {mp.nstr(d, 4)} (bar {AGREE:g})")
    print(f"B3c {'ok  ' if cc else 'FAIL'} B1 against the planted start must fail")
    return 0 if ok_a and b and cc else 1


def selftest():
    vz, vs, vp, c, err, m, n = construct(None)
    vzm, *_ = construct(-c)
    f1 = not b3a(vzm, vp, err)[0]
    rec = dict(conv=True, Delta_q=[float(vz[-1])])
    f2 = not b3bc(rec, vp, err, vz[-1])[0]
    print(f"control 1 (the construction at -c) B3a fires: {f1}")
    print(f"control 2 (a polish that returns its input) B3b fires: {f2}")
    return 0 if f1 and f2 else 1


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--selftest" in a:
        sys.exit(selftest())
    if a[0] == "build":
        sys.exit(build(a[1], a[a.index("--c") + 1] if "--c" in a else None))
    sys.exit(check(a[1], a[2]))
