#!/usr/bin/env python3
"""#1153 h22: may stage 3 start from the 22-node D 3.0150 state at its floor? (t5's word, hc 14 Dec 2026, after 09:51 UTC)

    python3 h22_floor_gate.py PILOT.json PILOT.jsonl [--mutate noreason|noF|norise|nodelta|nocut|notol]
    python3 h22_floor_gate.py --selftest [--mutate ...]

Pass when all four hold, else stop and report:
  G1  the run ended at its floor: reason floor_cut (the floor rule) or line search (a failed line search); or it_max, stop_lam
      (two line-search factors <= 0.125) or stall (three steps without halving |F|) with the last call's cut |F|prev / |F|last
      below 10 (the residual stopped falling, the floor rule's dz condition aside)
  G2  the last state's |F| is below 1e-9
  G3  |F| did not rise beyond the floor's wiggle: the last state's |F| is at most 1.1 times the lowest |F| of the run's states (against
      the call before, a creep of 9% a call would pass every time; a diverging run rises by a factor, not by percent)
  G4  Delta moved by less than 1e-10 between the last two states
The states are the jsonl records of the accepted calls (the start is record 0). Exit 0 pass, 1 fail.
"""
import json
import sys
from decimal import Decimal, getcontext

getcontext().prec = 60
REASONS = ("floor_cut", "line search")
FLAT = ("it_max", "stop_lam", "stall")   # ends of a run whose last call did not bring |F| down: a floor when that cut is below 10
BAR_F, BAR_DELTA, BAR_CUT, BAR_RISE = 1e-9, Decimal("1e-10"), 10.0, 1.1


def gate(p, recs, mutate=""):
    """(ok, lines) from the pilot's json p and the list of its jsonl records"""
    st = [r for r in recs if "Delta_str" in r and "F" in r]
    lines = []
    if len(st) < 2:
        lines.append(f"G1 floor: reason {p.get('reason')!r}")
        lines.append(f"G2-G4: {len(st)} state(s), two needed: FAIL")
        return False, lines
    F0, F1 = st[-2]["F"], st[-1]["F"]
    cut = F0 / F1 if F1 > 0 else float("inf")
    Fmin = min(r["F"] for r in st)
    g1 = (p.get("reason") in REASONS or (p.get("reason") in FLAT and (cut < BAR_CUT or mutate == "nocut"))
          or mutate == "noreason")
    lines.append(f"G1 floor: reason {p.get('reason')!r} (floor_cut or line search; it_max, stop_lam or stall when the last cut {cut:.3g} is below "
                 f"{BAR_CUT:g}): {'ok' if g1 else 'FAIL'}")
    dD = Decimal(st[-1]["Delta_str"]) - Decimal(st[-2]["Delta_str"])
    g2 = F1 < BAR_F or mutate == "noF"
    g3 = F1 <= (float("inf") if mutate == "notol" else BAR_RISE) * Fmin or mutate == "norise"
    g4 = abs(dD) < BAR_DELTA or mutate == "nodelta"
    lines.append(f"G2 |F| {F1:.3e} below {BAR_F:.0e}: {'ok' if g2 else 'FAIL'}")
    lines.append(f"G3 last |F| {F1:.3e} within {BAR_RISE:g} x the run's lowest {Fmin:.3e} ({F1 / Fmin:.4f}x), the call before {F0:.3e}: "
                 f"{'ok' if g3 else 'FAIL'}")
    lines.append(f"G4 Delta moved {dD:.3e} between the last two states, bar {BAR_DELTA:.0e}: {'ok' if g4 else 'FAIL'}")
    ok = g1 and g2 and g3 and g4
    lines.append(f"floor gate: {'PASS' if ok else 'FAIL'}")
    return ok, lines


def planted(reason="line search", Fs=(2.2e-8, 2.8e-11, 3.2e-12), dD=Decimal("1e-12")):
    """states whose Delta moved dD at the last call and 1e-5 times the call's distance from the end before"""
    n, d = len(Fs), Decimal("2.1386199299267858544")
    recs = [dict(it=i, F=F, Delta_str=str(d - (dD if i < n - 1 else 0) - (n - 2 - i) * Decimal("1e-5") * (i < n - 2)))
            for i, F in enumerate(Fs)]
    return dict(reason=reason), recs


def selftest(mutate):
    cases = [("line search at 3.2e-12, Delta moved 1e-12", planted(), True),
             ("floor_cut", planted("floor_cut"), True),
             ("it_max, last cut 8.75 (G1)", planted("it_max"), True),
             ("it_max, last cut 1.06, as stage 2's call 2", planted("it_max", Fs=(2.2e-8, 2.83e-11, 2.67e-11)), True),
             ("it_max, last cut 100: still converging (G1)", planted("it_max", Fs=(2.2e-8, 3e-9, 3e-11)), False),
             ("stop_lam, last cut 1.06", planted("stop_lam", Fs=(2.2e-8, 2.83e-11, 2.67e-11)), True),
             ("stop_lam, last cut 100 (G1)", planted("stop_lam", Fs=(2.2e-8, 3e-9, 3e-11)), False),
             ("stall, last cut 1.06", planted("stall", Fs=(2.2e-8, 2.83e-11, 2.67e-11)), True),
             ("stall, last cut 100 (G1)", planted("stall", Fs=(2.2e-8, 3e-9, 3e-11)), False),
             ("stop_lam, |F| rising (G3)", planted("stop_lam", Fs=(2.2e-8, 3e-11, 5e-11)), False),
             ("tol is not a floor reason here (chain 4 passes it itself)", planted("tol"), False),
             ("nonfinite start (G1)", planted("nonfinite start"), False),
             ("|F| 2e-9 (G2)", planted(Fs=(2.2e-8, 3e-9, 2e-9)), False),
             ("|F| rising 3e-11 -> 5e-11 (G3)", planted(Fs=(2.2e-8, 3e-11, 5e-11)), False),
             ("|F| 2.673e-11 -> 2.730e-11, the 2.1% wiggle of stage 2's call 3", planted("stall", Fs=(2.2e-8, 2.673e-11, 2.730e-11)), True),
             ("|F| rising 9.5%, inside the tolerance", planted("stall", Fs=(2.2e-8, 2.0e-11, 2.19e-11)), True),
             ("|F| rising 20% (G3)", planted("stall", Fs=(2.2e-8, 2.0e-11, 2.4e-11)), False),
             ("|F| creeping 2.67, 2.85, 3.05e-11: each step under 10%, 1.14 x the lowest (G3)",
              planted("stall", Fs=(2.2e-8, 2.67e-11, 2.85e-11, 3.05e-11)), False),
             ("|F| 2.67, 2.85, 2.90e-11: 1.086 x the lowest, inside", planted("stall", Fs=(2.2e-8, 2.67e-11, 2.85e-11, 2.90e-11)), True),
             ("Delta moved 3e-10 (G4)", planted(dD=Decimal("3e-10")), False),
             ("Delta moved -3e-10 (G4)", planted(dD=Decimal("-3e-10")), False),
             ("one state only", (dict(reason="floor_cut"), [dict(it=0, F=1e-12, Delta_str="2.1")]), False)]
    bad = 0
    for name, (p, recs), want in cases:
        got = gate(p, recs, mutate)[0]
        print(("ok    " if got == want else "WRONG ") + f"{name}: gate {'PASS' if got else 'FAIL'}, want {'PASS' if want else 'FAIL'}")
        bad += got != want
    return 1 if bad else 0


def main():
    a = sys.argv[1:]
    mutate = a[a.index("--mutate") + 1] if "--mutate" in a else ""
    if "--selftest" in a:
        return selftest(mutate)
    files = [x for i, x in enumerate(a) if not x.startswith("--") and (i == 0 or a[i - 1] != "--mutate")]
    p = json.load(open(files[0]))
    recs = [json.loads(line) for line in open(files[1])]
    ok, lines = gate(p, recs, mutate)
    print("\n".join(lines))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
