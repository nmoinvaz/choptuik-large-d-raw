#!/usr/bin/env python3
"""The pass bar of criteria.md for the held-out solve at D 330.0 (#1177, option C, third check: a series row's D).

    python3 grade_330.py RECORD.jsonl [--mutate=shiftC]     the last record's Delta against C; exit 0 iff the verdict and the B2 items hold
    python3 grade_330.py --selftest                         planted records (|diff| <= E + err_sum passes; beyond it, a wrong D, a large |F| and an
                                                            err_xcheck_M above err_sum fail; the E-only line and the series line must read as
                                                            planted); exit 0 iff each does what it must

The verdict (t5's change to criteria.md, section "Change of the verdict") is |Delta_direct - C| <= E + err_sum, err_sum of the run's record.
The bar as first written, |diff| <= E, is printed as a second line and does not set the exit status.
--mutate=shiftC moves C by 3 (E + err_sum), so a record that passes must then fail (exit 1): the check can fail.
The series row (data/delta_series.csv:track_c, err 1.69e-10) and the prediction |diff| <= 1e-22 are reported; neither sets the exit status.
"""
import json
import sys

import mpmath as mp

mp.mp.dps = 60
D_STR = "330.0"
C = mp.mpf("1.675079635756543475633497355074948683781")
E = mp.mpf("2.1807529325733975e-22")
SERIES = mp.mpf("1.6750796357739699183215519258294288")
SERIES_ERR = mp.mpf("1.69e-10")
PRED = mp.mpf("1e-22")


def grade(rec, c=C, quiet=False):
    """(passes, report lines, series row inside its err) for one ladder_record.py record"""
    out = []
    ok = True
    dm = mp.mpf(rec["D_str"]) == mp.mpf(D_STR)
    out.append(f"D_str {rec['D_str']} {'ok' if dm else 'IS NOT ' + D_STR}")
    ok &= dm
    delta = mp.mpf(rec["Delta"])
    diff = delta - c
    err = mp.mpf(str(rec["err_sum"]))
    bar = abs(diff) <= E + err
    out.append(f"Delta_direct {mp.nstr(delta, 40)}")
    out.append(f"Delta_direct - C = {mp.nstr(diff, 4)} = {mp.nstr(diff / E, 4)} E; err_sum {mp.nstr(err, 4)}; "
               f"VERDICT |diff| <= E + err_sum = {mp.nstr(E + err, 5)} ({mp.nstr(abs(diff) / (E + err), 3)} of it): {'PASS' if bar else 'FAIL'}")
    out.append(f"bar as first written, |diff| <= E = {mp.nstr(E, 5)} (second line, not the verdict): {'PASS' if abs(diff) <= E else 'FAIL'}")
    out.append(f"prediction |diff| <= {mp.nstr(PRED, 2)} (written before the run): {'held' if abs(diff) <= PRED else 'MISSED'}")
    ok &= bar
    ebar = abs(diff) <= E
    sd = delta - SERIES
    sin = abs(sd) <= SERIES_ERR
    out.append(f"Delta_direct - series row = {mp.nstr(sd, 4)} = {mp.nstr(sd / SERIES_ERR, 3)} of the series err {mp.nstr(SERIES_ERR, 3)}: "
               f"{'inside' if sin else 'OUTSIDE'} (C - series row = {mp.nstr(c - SERIES, 4)})")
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
    return bool(ok), out, bool(sin), bool(ebar)


def selftest():
    # err_sum 3.6e-22 as at D 256.57 (1.67 E), where the E-only line and the verdict differ
    base = dict(D_str=D_STR, F_final=1e-58, err_sum=3.6e-22, err_xcheck_M=2.7e-22)
    s2 = mp.nstr(SERIES + 2 * SERIES_ERR, 45)
    ES = E + mp.mpf("3.6e-22")
    # name, overrides, verdict passes, E-only line passes, series row inside
    cases = [
        ("C + 0.5 E", dict(Delta=mp.nstr(C + E / 2, 45)), True, True, True),
        ("C - 0.5 E", dict(Delta=mp.nstr(C - E / 2, 45)), True, True, True),
        ("C + 1.5 E (inside E + err_sum)", dict(Delta=mp.nstr(C + 1.5 * E, 45)), True, False, True),
        ("C - 1.5 E (inside E + err_sum)", dict(Delta=mp.nstr(C - 1.5 * E, 45)), True, False, True),
        ("C + 1.05 (E + err_sum)", dict(Delta=mp.nstr(C + 1.05 * ES, 45)), False, False, True),
        ("C - 1.05 (E + err_sum)", dict(Delta=mp.nstr(C - 1.05 * ES, 45)), False, False, True),
        ("C + 3 E", dict(Delta=mp.nstr(C + 3 * E, 45)), False, False, True),
        ("series + 2 err", dict(Delta=s2), False, False, False),
        ("wrong D", dict(Delta=mp.nstr(C, 45), D_str="330.5"), False, True, True),
        ("|F| 1e-40", dict(Delta=mp.nstr(C, 45), F_final=1e-40), False, True, True),
        ("err_xcheck_M 1e-20 > err_sum", dict(Delta=mp.nstr(C, 45), err_xcheck_M=1e-20), False, True, True),
    ]
    bad = 0
    for name, over, want, want_e, want_series in cases:
        got, _, sin, eb = grade({**base, **over}, quiet=True)
        wrong = got != want or eb != want_e or sin != want_series
        print(f"{name:32s} expected verdict {'pass' if want else 'fail'}, E-only {'pass' if want_e else 'fail'}, series {'inside' if want_series else 'OUTSIDE'}; "
              f"got {'pass' if got else 'fail'}, {'pass' if eb else 'fail'}, {'inside' if sin else 'OUTSIDE'}{'   <-- WRONG' if wrong else ''}")
        bad += wrong
    sys.exit(1 if bad else 0)


if "--selftest" in sys.argv:
    selftest()
path = [a for a in sys.argv[1:] if not a.startswith("--")][0]
rec = [json.loads(line) for line in open(path) if line.strip()][-1]
c = C + 3 * (E + mp.mpf(str(rec["err_sum"]))) if "--mutate=shiftC" in sys.argv else C
sys.exit(0 if grade(rec, c)[0] else 1)
