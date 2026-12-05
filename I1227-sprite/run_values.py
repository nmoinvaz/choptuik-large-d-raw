"""Steps 2 and 3 of #1227: values at the pilot points, dDelta/dD at D 10, the K 56 - K 48 spread on the grid, and where it passes
1e-12, 1e-10, 1e-6 on each line Re D = const. Refuses to run unless run_checks.py and run_refit.py passed.

    nice -n 10 ~/venv/bin/python -I run_values.py
"""
import json
import os
import sys
from decimal import Decimal

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mpmath as mp  # noqa: E402

import cutcont as C  # noqa: E402

chk = json.load(open(os.path.join(HERE, "checks.json")))
rf = json.load(open(os.path.join(HERE, "refit_check.json")))
assert all(v["ok"] for v in chk.values() if isinstance(v, dict)), "run_checks.py failed"
assert all(v["ok"] for v in rf.values() if isinstance(v, dict) and "ok" in v), "run_refit.py failed"

mp.mp.dps = 60
F48, F56 = C.Formula(C.load(48)), C.Formula(C.load(56))
LEVELS = ("1e-12", "1e-10", "1e-6")


def rho(D):
    """Bernstein ellipse parameter of x = 2 zeta - 1: |T_k(x)| grows like rho^k"""
    _, _, z = F48.zeta(D)
    x = 2 * z - 1
    r = mp.sqrt(x - 1) * mp.sqrt(x + 1)
    return max(abs(x + r), abs(x - r))


def both(D):
    a, b = F48.value(D), F56.value(D)
    return a, b, abs(b - a)


def spread_at(re, im):
    return both(mp.mpc(mp.mpf(re), im))[2]


def crossings(re, level):
    """first Im D (scanning up) with spread > level, refined by bisection to ~1e-4; whether the spread is below the level again
    later in the scan; the largest spread over the scan and its Im D"""
    L = mp.mpf(level)
    first, prev, below_after, peak = None, Decimal(0), False, (mp.mpf(0), None)
    for im in C.scan_ims():
        s = spread_at(re, mp.mpf(str(im)))
        if s > peak[0]:
            peak = (s, im)
        if s > L and first is None:
            first = (prev, im)
        elif first is not None and s <= L:
            below_after = True
        prev = im
    if first is None:
        return None, False, peak
    lo, hi = mp.mpf(str(first[0])), mp.mpf(str(first[1]))
    for _ in range(14):
        mid = (lo + hi) / 2
        if spread_at(re, mid) > L:
            hi = mid
        else:
            lo = mid
    return hi, below_after, peak


def main():
    out = dict(step2=[], deriv={}, grid=[], crossings={})
    pts = [("10", s) for s in ("1e-6", "0.25", "0.5", "1", "2")] + [("5", "1"), ("20", "1")]
    print("step 2")
    for re, im in pts:
        D = C.cplx(re, im)
        a, b, d = both(D)
        _, _, z = F48.zeta(D)
        row = dict(D=f"{re} + {im} i", K48_re=mp.nstr(mp.re(a), 20), K48_im=mp.nstr(mp.im(a), 20), K56_re=mp.nstr(mp.re(b), 20),
                   K56_im=mp.nstr(mp.im(b), 20), diff_abs=mp.nstr(d, 4), diff_re=mp.nstr(mp.re(b - a), 4), diff_im=mp.nstr(mp.im(b - a), 4),
                   abs_zeta=mp.nstr(abs(z), 6), rho=mp.nstr(rho(D), 5))
        out["step2"].append(row)
        print(row)
    D10 = C.cplx("10")
    d48, d56 = F48.deriv(D10), F56.deriv(D10)
    out["deriv"] = dict(K48=mp.nstr(mp.re(d48), 20), K56=mp.nstr(mp.re(d56), 20), diff=mp.nstr(abs(d56 - d48), 4),
                        K48_im=mp.nstr(abs(mp.im(d48)), 3), K56_im=mp.nstr(abs(mp.im(d56)), 3))
    print("deriv", out["deriv"])
    print("step 3 grid")
    for re in ("5", "10", "20", "50"):
        for im in ("0", "0.5", "1", "2", "4", "8"):
            D = C.cplx(re, im)
            a, b, d = both(D)
            _, _, z = F48.zeta(D)
            row = dict(Re=re, Im=im, spread=mp.nstr(d, 4), abs_zeta=mp.nstr(abs(z), 5), rho=mp.nstr(rho(D), 5),
                       K48_abs=mp.nstr(abs(a), 8))
            out["grid"].append(row)
            print(row)
    print("crossings (first Im D with spread > level; scan step 0.05 up to 8, bisection to ~1e-4)")
    for re in ("5", "10", "20", "50"):
        for lv in LEVELS:
            c, below, peak = crossings(re, lv)
            out["crossings"][f"{re}|{lv}"] = dict(Im=None if c is None else mp.nstr(c, 4), back_below=below,
                                                 peak_spread=mp.nstr(peak[0], 4), peak_Im=str(peak[1]))
            print(re, lv, None if c is None else mp.nstr(c, 4), "re-crosses below" if below else "", "peak", mp.nstr(peak[0], 4), "at Im", peak[1])
    json.dump(out, open(os.path.join(HERE, "values.json"), "w"), indent=1)


main()
