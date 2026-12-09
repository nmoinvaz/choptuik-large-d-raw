#!/usr/bin/env python3
"""Corrected ladder record of D 20000 (#1235, reading (a)): copies line 1 of the record of I1098-mac-a and changes err_tail and err_sum only,
plus err_tail_source and supersedes. err_tail(a) = h15's pending + the joint's pending dDelta + the record's geometric remainder; err_sum
is formed as ladder_record.py forms it (float(sum) of the present terms, in its order).
  make_record_1235.py RAWPUSH_CLONE OUT.jsonl [--mutate field|sum|tail]   exit 1 when a check fails (and no file is left on failure)."""
import json, os, sys
RAW = os.path.dirname(os.path.abspath(__file__))
clone, out = sys.argv[1], sys.argv[2]
mut = sys.argv[sys.argv.index("--mutate") + 1] if "--mutate" in sys.argv else None
SRC = "I1098-mac-a/ladder_records/D20000/direct_s.jsonl"
old = json.loads(open(os.path.join(clone, SRC)).readline())
pend = {}
for r in map(json.loads, open(os.path.join(clone, "I1098-mm5/ladder/D20000/tail_nk/release_ls.jsonl"))):
    if "dDelta_full" in r:
        pend[(r["harm"], r["outer"])] = r["dDelta_full"]
joint = [json.loads(x) for x in open(os.path.join(RAW, "D20000/release_ls.jsonl"))][-1]
assert joint["group"] == [15, 17, 19, 21, 23] and joint["step_taken"] is False
N = abs(joint["dDelta_full"])
h15, h17 = abs(pend[(15, 1)]), abs(pend[(17, 0)])
rem = old["err_tail"] - (h15 + h17)                    # the record's geometric remainder, recovered from its own sum
NAMES = ("err_resid", "err_tail", "err_xcheck_horizon", "err_xcheck_M", "err_xcheck_machine", "err_xcheck_kernel",
         "err_steps", "err_ks", "err_kc", "err_kt", "err_arith")


def esum(rec):
    return float(sum(rec[k] for k in NAMES if rec.get(k) is not None))


fails = []
if not (0 < rem < 1e-31):
    fails.append(f"remainder {rem!r} outside (0, 1e-31)")
if esum(old) != old["err_sum"]:
    fails.append(f"the formula does not reproduce the record's err_sum: {esum(old)!r} against {old['err_sum']!r}")
new = dict(old)
new["err_tail"] = h15 + N + rem
if mut == "tail":
    new["err_tail"] = h15 + N                       # drops the remainder
new["err_sum"] = esum(new)
new["err_tail_source"] = ("#1235: joint release h15-h23 at kfreeze 23 on the true residual, judged rho 3.7e-38, "
                          "raw I1235-dh170 d6cfbd313")
new["supersedes"] = SRC + ":1"
if mut == "field":
    new["Delta"] = new["Delta"][:-1] + "8"
if mut == "sum":
    new["err_sum"] = old["err_sum"]
for k in old:
    if k not in ("err_tail", "err_sum") and new.get(k) != old[k]:
        fails.append(f"field {k} changed")
if set(new) - set(old) != {"err_tail_source", "supersedes"}:
    fails.append(f"new fields {sorted(set(new) - set(old))}")
if new["err_sum"] != esum(new):
    fails.append("err_sum is not the sum of the present terms")
if abs(new["err_tail"] - (4.373237352118879e-27 + 1.4022889772001928e-25 + rem)) > 1e-40:
    fails.append("err_tail is not h15 + N + rem")
print(f"h15 {h15:.16e} N {N:.16e} rem {rem:.4e}\nerr_tail {old['err_tail']:.6e} -> {new['err_tail']:.16e}\nerr_sum  {old['err_sum']:.6e} -> {new['err_sum']:.16e}")
for f in fails:
    print("FAIL:", f)
if fails:
    sys.exit(1)
open(out, "w").write(json.dumps(new) + "\n")
print("PASS: only err_tail and err_sum changed; two fields added; written", out)
