"""Checks of kstar_summary.py v2's f_before (D 50000's floor-stopped h15, #1098); each check has a control that must fail.

    python3 kstar_summary_test.py TAIL_DIR [STORED_DIR ...]

TAIL_DIR: D 50000's tail folder (release_ls.jsonl and rls.log). STORED_DIR: a folder holding a stored point's
tail_release_ls.jsonl and kstar.json (I1098-mac-a/ladder_records/D<D>/, fetched from the raw repository).
Exit 0 only when every check passes and every control fails as it must.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kstar_summary import f_before, records  # noqa: E402

bad = []


def check(name, ok):
    print(("PASS " if ok else "FAIL ") + name, flush=True)
    if not ok:
        bad.append(name)


def raises(recs, k):
    try:
        f_before(recs, k)
    except SystemExit:
        return True
    return False


td = sys.argv[1]
rec = records(os.path.join(td, "release_ls.jsonl"))

# 1. D 50000's h15: the floor record, against the number its own log prints (an independent source)
F, how = f_before(rec, 15)
log = open(os.path.join(td, "rls.log")).read()
m = re.search(r"h15: Delta floor, .* at target \|F\| ([0-9.]+e[+-][0-9]+): harmonic 15 not released", log)
Flog = float(m.group(1))
check(f"D 50000 h15: floor record F {F:.4e} ({how}) = the log's {Flog:.2e} to 3 digits", abs(F / Flog - 1) < 1e-2)
mut = [dict(r, F=r["F"] * 10) if r.get("harm") == 15 and "ddelta_floor" in r else r for r in rec]
check("control: F of the floor record times 10 must differ from the log's number",
      not abs(f_before(mut, 15)[0] / Flog - 1) < 1e-2)
check("D 50000 h13 still takes its release record", f_before(rec, 13)[1] == "release")

# 2. no record, a rejected stop, another harmonic's floor record: no h15 record
check("control: no h15 record exits", raises([r for r in rec if r.get("harm") != 15], 15))
check("control: a stop with done false and no ddelta_floor exits",
      raises([{k: v for k, v in r.items() if k != "ddelta_floor"} if r.get("harm") == 15 else r for r in rec], 15))
check("control: h17's records do not stand in for h15", raises([r for r in rec if r.get("harm") == 17], 15))

# 3. the last record of the harmonic is the one taken
a = dict(harm=15, outer=1, F=1.0, done=False, ddelta_floor=1e-25)
b = dict(harm=15, outer=2, F=2.0, done=True)
check("a release after a floor stop is taken", f_before([a, b], 15) == (2.0, "release"))
check("a floor stop after a release is taken", f_before([b, a], 15)[0] == 1.0)

# 4. regression: the stored points' release records give their stored kstar.json F_before bit for bit
for d in sys.argv[2:]:
    kj = json.load(open(os.path.join(d, "kstar.json")))
    r = records(os.path.join(d, "tail_release_ls.jsonl"))
    F, how = f_before(r, kj["kstar"])
    check(f"{os.path.basename(d.rstrip('/'))}: F_before {F:.6e} ({how}) = stored {kj['F_before']:.6e}",
          F == kj["F_before"] and how == "release")
    check(f"control: {os.path.basename(d.rstrip('/'))}: F times (1 + 1e-9) must differ from stored",
          not (F * (1 + 1e-9) == kj["F_before"]))

print("ALL PASS" if not bad else f"FAILED: {bad}")
sys.exit(1 if bad else 0)
