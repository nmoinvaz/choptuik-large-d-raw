#!/usr/bin/env python3
"""#1156 stage 2: the code checks of the gate, from s2_checks.sh's records.

    python3 s2_checks.py CHECK_DIR STAGE1B_DD_D30_DX4E-4_JSON

P2: ell_collapse_dd.py selftest exits 0 (worst relative error < 1e-30) and its --mutate=prod exits 1.
L2: the nonlinear double-double code's largest |dchi(0)/dt| / A at A = 1e-10, D 30.068824, dx 4e-4 within relative
1e-6 of stage 1b's linear double-double g (ell_vac_dd.py); control: the same in ELL_DD_F64=1 must miss that bar.
T2: one and four threads give the same bits (status, t, peak, dchi_max, t_dchi); control: one thread against the
float64 mode must differ.
A2: at D 4 and 14, dx 4e-4, A in {1e-10, about A*/2, about 2 A*}, double-double against main's float64: the same status
and t and dchi_max within relative 1e-6; control: main at A (1 + 1e-5) must miss that bar at every amplitude.
Writes CHECK_DIR/s2_checks.csv. Exit 0 when every check passes and every control fails.
"""
import csv
import json
import os
import sys

d, b1 = sys.argv[1], sys.argv[2]
BAR = 1e-6
rows, ok = [], True


def rec(tag):
    return [json.loads(x) for x in open(os.path.join(d, tag + "_bisect.jsonl"))]


def log_json(name):
    return json.loads(open(os.path.join(d, name)).read().strip().splitlines()[-1])


def add(check, what, value, bar, passed, must_fail=False):
    global ok
    good = (not passed) if must_fail else passed
    ok &= good
    res = ("fails, as it must" if not passed else "PASSES (control void)") if must_fail else \
        ("PASS" if passed else "FAIL")
    rows.append(dict(check=check, what=what, value=value, bar=bar, result=res))


st, sm = log_json("selftest.log"), log_json("selftest_mutate.log")
add("P2", "selftest worst relative error", f"{max(st['worst_rel'].values()):.3e}", 1e-30, st["passed"])
add("P2 control", "selftest --mutate=prod", f"{max(sm['worst_rel'].values()):.3e}", 1e-30, sm["passed"], True)
g1b = json.load(open(b1))["g"]
for tag, mf in (("L2_dd", False), ("L2_f64", True)):
    r = rec(tag)[0]
    rel = abs(r["dchi_max"] / r["A"] - g1b) / g1b
    add("L2 control" if mf else "L2", f"{tag}: g {r['dchi_max'] / r['A']:.10g} against 1b's {g1b:.10g}", f"{rel:.3e}",
        BAR, rel < BAR and r["status"] == 0, mf)
keys = ("status", "t", "peak", "dchi_max", "t_dchi")
a, b, c = rec("L2_dd")[0], rec("L2_dd4")[0], rec("L2_f64")[0]
add("T2", "one against four threads", " ".join(k for k in keys if a[k] != b[k]) or "same bits", "same bits",
    all(a[k] == b[k] for k in keys))
add("T2 control", "one thread against the float64 mode", " ".join(k for k in keys if a[k] != c[k]) or "same bits",
    "same bits", all(a[k] == c[k] for k in keys), True)
for D in ("D4", "D14"):
    for mf, mtag in ((False, f"A2_main_{D}"), (True, f"A2_mainmut_{D}")):
        for x, y in zip(rec(f"A2_dd_{D}"), rec(mtag)):
            rt = abs(x["t"] - y["t"]) / y["t"]
            rd = abs(x["dchi_max"] - y["dchi_max"]) / y["dchi_max"]
            add("A2 control" if mf else "A2", f"{D} A {x['A']:g} against main at {y['A']:g}: status {x['status']}/"
                f"{y['status']}, t", f"{rt:.2e}, dchi {rd:.2e}", BAR,
                x["status"] == y["status"] and rt < BAR and rd < BAR, mf)
with open(os.path.join(d, "s2_checks.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
for r in rows:
    print(f"{r['check']:11s} {r['what']:70s} {r['value']:>22s}  bar {r['bar']}  {r['result']}")
print("CODE CHECKS:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
