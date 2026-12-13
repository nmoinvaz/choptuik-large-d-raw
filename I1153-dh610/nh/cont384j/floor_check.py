#!/usr/bin/env python3
"""floor_check.py FLOOR.jsonl WALK.jsonl [BAR] | --selftest

Checks of a junk floor call (t5, hc 19:41 UTC 13 Dec 2026): the call starts from the walk point's converged state
(its it-0 Delta equals the walk's final Delta to 1e-25), and every |dDelta| and the final Delta minus the walk's
final Delta stay within BAR (default 1e-13). Prints each Newton row. Exit 0 pass, 1 shift above BAR, 2 no Newton
row, 3 start is not the walk's state."""
import json
import sys
from decimal import Decimal, getcontext

getcontext().prec = 60
START_TOL = Decimal("1e-25")


def load(p):
    return [json.loads(x) for x in open(p) if x.strip()]


def check(floor, walk, bar=Decimal("1e-13")):
    wd = [Decimal(r["Delta_str"]) for r in walk if r.get("Delta_str")][-1]
    rows = [r for r in floor if r.get("it", 0) >= 1]
    r0 = [r for r in floor if r.get("it") == 0][0]
    out = []
    d0 = Decimal(r0["Delta_str"]) - wd
    out.append(f"start: |F| {r0['F']:.3e}, Delta minus the walk's final Delta {d0:.3e}")
    if abs(d0) > START_TOL:
        out.append(f"FAIL: the start is not the walk's state (bar {START_TOL})")
        return 3, out
    if not rows:
        out.append("FAIL: no Newton row")
        return 2, out
    for r in rows:
        out.append(f"it {r['it']}: |F| {r['F']:.3e} lam {r['lam']} max|dz| {r['dz']:.3e} "
                   f"(before the removal {r.get('dz_full', float('nan')):.3e}) dDelta {r['dDelta']:.3e} "
                   f"junk {r.get('junk')} t {r.get('t')}")
    dmax = max(abs(Decimal(r["dDelta"])) for r in rows)
    dfin = Decimal(rows[-1]["Delta_str"]) - wd
    out.append(f"max|dDelta| {dmax:.3e}, final Delta minus the walk's {dfin:.3e}, bar {bar:.0e}")
    if dmax > bar or abs(dfin) > bar:
        out.append("FAIL: shift above the bar")
        return 1, out
    out.append("pass")
    return 0, out


def row(it, F, delta, ddelta=None, lam=1.0, dz=1e-9):
    r = {"it": it, "F": F, "Delta_str": delta}
    if it:
        r.update(lam=lam, dz=dz, dz_full=dz, dDelta=ddelta, junk=8, t=1.0)
    return r


def selftest():
    w = [row(0, 1e-3, "2.1"), row(1, 1e-12, "2.1000000000000001")]
    base = "2.1000000000000001"
    cases = [
        ("pass", [row(0, 1e-12, base), row(1, 1e-16, "2.10000000000000010002", 2e-20)], 0),
        ("dDelta above the bar", [row(0, 1e-12, base), row(1, 1e-16, "2.1000000000002", 2e-13)], 1),
        ("final Delta above the bar, small dDelta", [row(0, 1e-12, base), row(1, 1e-16, "2.1000000000002", 1e-15)], 1),
        ("one row inside, a later row above", [row(0, 1e-12, base), row(1, 1e-16, base, 1e-15),
                                              row(2, 1e-17, base, 3e-13)], 1),
        ("start is not the walk's state", [row(0, 1e-12, "2.1000000000000002"), row(1, 1e-16, base, 1e-20)], 3),
        ("no Newton row", [row(0, 1e-12, base)], 2),
    ]
    bad = 0
    for name, fl, want in cases:
        got, _ = check(fl, w)
        ok = got == want
        bad += not ok
        print(f"selftest {name}: exit {got} (want {want}) {'ok' if ok else 'WRONG'}")
    print("selftest: ok" if not bad else "selftest: WRONG")
    return 1 if bad else 0


if __name__ == "__main__":
    if sys.argv[1] == "--selftest":
        sys.exit(selftest())
    bar = Decimal(sys.argv[3]) if len(sys.argv) > 3 else Decimal("1e-13")
    code, lines = check(load(sys.argv[1]), load(sys.argv[2]), bar)
    print("\n".join(lines))
    sys.exit(code)
