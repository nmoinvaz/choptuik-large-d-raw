#!/usr/bin/env python3
"""The pass bar of criteria.md for the held-out solve at D 256.5686101485725 (#1177, option C).

    python3 grade_256.py RECORD.jsonl [--mutate=shiftC]     the last record's Delta against C; exit 0 iff the bar and the B2 items hold
    python3 grade_256.py --selftest                         planted records (+-0.5 E pass; +-2 E, a wrong D, a large |F| and an
                                                            err_xcheck_M above err_sum fail); exit 0 iff each does what it must

--mutate=shiftC moves C by +3 E, so a record that passes must then fail (exit 1): the check can fail.
"""
import json
import sys

import mpmath as mp

mp.mp.dps = 60
D_STR = "256.5686101485725"
C = mp.mpf("1.683914577329118418177525857633199519693")
E = mp.mpf("9.837876637130702e-20")


def grade(rec, c=C, quiet=False):
    """(passes, report lines) for one ladder_record.py record"""
    out = []
    ok = True
    dm = mp.mpf(rec["D_str"]) == mp.mpf(D_STR)
    out.append(f"D_str {rec['D_str']} {'ok' if dm else 'IS NOT ' + D_STR}")
    ok &= dm
    delta = mp.mpf(rec["Delta"])
    diff = delta - c
    err = mp.mpf(str(rec["err_sum"]))
    bar = abs(diff) <= E
    out.append(f"Delta_direct {mp.nstr(delta, 40)}")
    out.append(f"Delta_direct - C = {mp.nstr(diff, 4)} = {mp.nstr(diff / E, 4)} E; bar |diff| <= E = {mp.nstr(E, 5)}: {'PASS' if bar else 'FAIL'}")
    out.append(f"err_sum {mp.nstr(err, 4)}; against E + err_sum = {mp.nstr(E + err, 5)}: {'inside' if abs(diff) <= E + err else 'OUTSIDE'}"
               f" ({mp.nstr(abs(diff) / (E + err), 3)} of it)")
    ok &= bar
    f = float(rec["F_final"])
    fb = f <= 1e-48
    out.append(f"final octo-double |F| {f:.3e} (bar 1e-48): {'ok' if fb else 'FAIL'}")
    ok &= fb
    xc = rec.get("err_xcheck_M")
    xb = xc is not None and float(xc) <= float(err)
    out.append(f"err_xcheck_M {xc} <= err_sum: {'ok' if xb else 'FAIL'}")
    ok &= xb
    if not quiet:
        print("\n".join(out))
    return bool(ok), out


def selftest():
    base = dict(D_str=D_STR, F_final=1e-58, err_sum=3e-21, err_xcheck_M=2e-21)
    cases = [
        ("C + 0.5 E", dict(Delta=mp.nstr(C + E / 2, 45)), True),
        ("C - 0.5 E", dict(Delta=mp.nstr(C - E / 2, 45)), True),
        ("C + 2 E", dict(Delta=mp.nstr(C + 2 * E, 45)), False),
        ("C - 2 E", dict(Delta=mp.nstr(C - 2 * E, 45)), False),
        ("wrong D", dict(Delta=mp.nstr(C, 45), D_str="256.5686101"), False),
        ("|F| 1e-40", dict(Delta=mp.nstr(C, 45), F_final=1e-40), False),
        ("err_xcheck_M 1e-20 > err_sum", dict(Delta=mp.nstr(C, 45), err_xcheck_M=1e-20), False),
    ]
    bad = 0
    for name, over, want in cases:
        got, _ = grade({**base, **over}, quiet=True)
        print(f"{name:32s} expected {'pass' if want else 'fail'}, got {'pass' if got else 'fail'}{'' if got == want else '   <-- WRONG'}")
        bad += got != want
    sys.exit(1 if bad else 0)


if "--selftest" in sys.argv:
    selftest()
path = [a for a in sys.argv[1:] if not a.startswith("--")][0]
rec = [json.loads(line) for line in open(path) if line.strip()][-1]
c = C + 3 * E if "--mutate=shiftC" in sys.argv else C
sys.exit(0 if grade(rec, c)[0] else 1)
