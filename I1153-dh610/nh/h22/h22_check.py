#!/usr/bin/env python3
"""#1153 h22 checks (t5's order, hc 02:47 UTC 14 Dec 2026).
  h22_check.py null NODE.json PILOT.json [BAR]       step (i), M 320 at D 3.0160: node_half's N1-N3 pass, the pilot's run converged,
                                                     |Delta22 - Delta21| <= BAR (default 1e-14); prints Delta22 minus mm5's Delta22
  h22_check.py conv NODE.json PILOT.json WALK.json   step (ii), M 384: N1-N3 pass, converged in at most 4 calls, |F| <= 1e-12; prints
                                                     Delta22 minus the walk's Delta21, the block between x 0.975 and 0.9875, the calls
  h22_check.py --selftest                            cases with a known answer; each failing case must exit 1
Exit 0 pass, 1 fail.
"""
import json
import sys
from decimal import Decimal, getcontext

getcontext().prec = 60
DELTA21 = Decimal("2.1522138118427589401711647786727944500936712308618")   # nh_D3.0160_M320.json
MM5 = Decimal("2.1522138118427589401712396995261506220218657180598")        # mm5's 22-node Delta at D 3.016
BAR_NULL = Decimal("1e-14")
MAX_CALLS, BAR_F = 4, 1e-12


def node_ok(n):
    return bool(n.get("ok")) and bool(n.get("N1")) and bool(n["N2"]["ok"]) and bool(n["N3"]["ok"])


def check_null(n, p, bar=BAR_NULL):
    d22 = Decimal(p["Delta_str"])
    shift = d22 - DELTA21
    ok = node_ok(n) and bool(p["converged"]) and abs(shift) <= bar
    lines = [f"null test: N1-N3 {'pass' if node_ok(n) else 'FAIL'}, converged {p['converged']} ({p['reason']}, {p['newton_calls']} calls, "
             f"|F| {p['F']:.2e}), Delta22 - Delta21 {shift:.3e} (bar {bar:.0e}), Delta22 - mm5's Delta22 {d22 - MM5:.3e} (information)",
             f"null test: {'PASS' if ok else 'FAIL'}"]
    return ok, lines


def check_conv(n, p, w):
    d22 = Decimal(p["Delta_str"])
    shift = d22 - Decimal(w["Delta_str"])
    ok = node_ok(n) and bool(p["converged"]) and p["newton_calls"] <= MAX_CALLS and p["F"] <= BAR_F
    lines = [f"22 nodes at the walk's D: N1-N3 {'pass' if node_ok(n) else 'FAIL'}, converged {p['converged']} ({p['reason']}, "
             f"{p['newton_calls']} calls, |F| {p['F']:.2e}), Delta22 - Delta21 {shift:.3e}, block between the new node and x0 "
             f"{n['block_between']:.3e} (fields p m a c " + ", ".join(f"{x:.2e}" for x in n["block_between_fields"]) + ")",
             f"conv check: {'PASS' if ok else 'FAIL'}"]
    return ok, lines


def selftest():
    nd = dict(ok=True, N1=True, N2=dict(ok=True), N3=dict(ok=True), block_between=3e-9, block_between_fields=[1e-9, 2e-9, 3e-9, 1e-9])
    pl = lambda d, **k: dict(dict(converged=True, reason="tol", newton_calls=1, F=1e-27, Delta_str=str(d)), **k)
    walk = dict(Delta_str="2.145")
    bad = 0

    def expect(name, got, want):
        nonlocal bad
        print(("ok    " if got == want else "WRONG ") + name)
        bad += got != want

    expect("null: Delta moved 7.5e-23", check_null(nd, pl(DELTA21 + Decimal("7.5e-23")))[0], True)
    expect("null: Delta moved 1e-14 (the bar, inclusive)", check_null(nd, pl(DELTA21 + Decimal("1e-14")))[0], True)
    expect("null: Delta moved 2e-14 (control)", check_null(nd, pl(DELTA21 + Decimal("2e-14")))[0], False)
    expect("null: Delta moved -2e-14 (control)", check_null(nd, pl(DELTA21 - Decimal("2e-14")))[0], False)
    expect("null: N2 false (control)", check_null(dict(nd, N2=dict(ok=False)), pl(DELTA21))[0], False)
    expect("null: N3 false (control)", check_null(dict(nd, N3=dict(ok=False)), pl(DELTA21))[0], False)
    expect("null: not converged (control)", check_null(nd, pl(DELTA21, converged=False, reason="it_max"))[0], False)
    expect("null: node_half not ok (control)", check_null(dict(nd, ok=False), pl(DELTA21))[0], False)
    w = Decimal(walk["Delta_str"])
    expect("conv: 2 calls, 1e-16, Delta 1e-9 off", check_conv(nd, pl(w + Decimal("1e-9"), newton_calls=2, F=1e-16), walk)[0], True)
    expect("conv: 5 calls (control)", check_conv(nd, pl(w, newton_calls=5, F=1e-16), walk)[0], False)
    expect("conv: |F| 1e-11 (control)", check_conv(nd, pl(w, F=1e-11), walk)[0], False)
    expect("conv: N1 false (control)", check_conv(dict(nd, N1=False), pl(w), walk)[0], False)
    expect("conv: not converged (control)", check_conv(nd, pl(w, converged=False), walk)[0], False)
    return 1 if bad else 0


def main():
    a = sys.argv[1:]
    if a[:1] == ["--selftest"]:
        return selftest()
    load = lambda f: json.load(open(f))
    if a[:1] == ["null"] and len(a) in (3, 4):
        ok, lines = check_null(load(a[1]), load(a[2]), Decimal(a[3]) if len(a) == 4 else BAR_NULL)
    elif a[:1] == ["conv"] and len(a) == 4:
        ok, lines = check_conv(load(a[1]), load(a[2]), load(a[3]))
    else:
        print(__doc__)
        return 2
    print("\n".join(lines))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
