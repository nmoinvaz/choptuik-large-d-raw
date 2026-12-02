#!/usr/bin/env python3
"""#1156 stage 1b: the gate G_b, the control C_b, the agreement A_b and the planted check P_b, from the runs.

    python3 stage1b_summary.py STAGE1B_RUNS STAGE1_RUNS OUT_DIR [--mutate]

STAGE1B_RUNS holds ell_vac_dd.py's records (dd_<D>_<dx>.json, f64_<D>_<dx>.json), vac_run.py's main_D4/D14 records and
selftest.log, selftest_mutate.log; STAGE1_RUNS holds stage 1's vac_D20_dx4e-4_main.json (main at D 20.043653).
Writes OUT_DIR/gate_1b.csv (per arithmetic and D: g at each dx, the ratios to dx 4e-4, the result) and
OUT_DIR/checks_1b.csv. The instrument's checks, which set the exit code: P_b (selftest passes, its mutation fails),
A_b (dd and f64 g within 1e-3 of main at D 4, 14, 20.043653, dx 4e-4), C_b (f64 fails G_b at D 30.068824, dx 2e-4).
G_b is the verdict and is printed, not part of the exit code. --mutate swaps the dd and f64 records at D 30.068824,
dx 2e-4, so C_b must fail (exit 1).
"""
import csv
import json
import os
import sys

b, s1, out = sys.argv[1:4]
mutate = "--mutate" in sys.argv
os.makedirs(out, exist_ok=True)


def rec(name, d=b):
    p = os.path.join(d, name + ".json")
    return json.load(open(p)) if os.path.exists(p) else None


def tag(D):
    return {4.0: "D4", 14.0: "D14", 20.043653: "D20", 30.068824: "D30", 40.020065: "D40", 60.001952: "D60"}[D]


runs = {}
for ar in ("dd", "f64"):
    for D in (4.0, 14.0, 20.043653, 30.068824, 40.020065, 60.001952):
        for dx in ("4e-4", "2e-4", "1e-4"):
            r = rec(f"{ar}_{tag(D)}_dx{dx}")
            if r:
                runs[ar, D, dx] = r
if mutate:
    k1, k2 = ("dd", 30.068824, "2e-4"), ("f64", 30.068824, "2e-4")
    runs[k1], runs[k2] = runs[k2], runs[k1]


def gate(ar, D):
    base = runs.get((ar, D, "4e-4"))
    row = dict(arithmetic=ar, D=D)
    res = base is not None and base["status"] == 0
    row["g_dx4e-4"] = f"{base['g']:.6e}" if base else ""
    have = 0
    for dx in ("2e-4", "1e-4"):
        r = runs.get((ar, D, dx))
        if r is None:
            row[f"g_dx{dx}"] = row[f"ratio_dx{dx}"] = ""
            continue
        have += 1
        q = r["g"] / base["g"] if base else float("nan")
        row[f"g_dx{dx}"], row[f"ratio_dx{dx}"], row[f"status_dx{dx}"] = f"{r['g']:.6e}", f"{q:.6e}", r["status"]
        res &= r["status"] == 0 and abs(q - 1) <= 0.1
    row["result"] = ("PASS" if res else "FAIL") if have else "incomplete"
    return row


rows = [gate(ar, D) for ar in ("dd", "f64") for D in (30.068824, 40.020065, 60.001952)]
with open(os.path.join(out, "gate_1b.csv"), "w", newline="") as fh:
    keys = list(dict.fromkeys(k for r in rows for k in r))
    w = csv.DictWriter(fh, fieldnames=keys, lineterminator="\n", restval="")
    w.writeheader()
    w.writerows(rows)

checks = []
st = json.loads(open(os.path.join(b, "selftest.log")).read().strip().splitlines()[-1])
sm = json.loads(open(os.path.join(b, "selftest_mutate.log")).read().strip().splitlines()[-1])
checks.append(dict(check="P_b", what="dd arithmetic against decimal, relative error < 1e-30; mutation must fail",
                   value=f"worst {max(st['worst_rel'].values()):.2e}; mutated {max(sm['worst_rel'].values()):.2e}",
                   ok=st["passed"] and not sm["passed"]))
mains = {4.0: rec("main_D4_dx4e-4"), 14.0: rec("main_D14_dx4e-4"), 20.043653: rec("vac_D20_dx4e-4_main", s1)}
for D, m in mains.items():
    for ar in ("dd", "f64"):
        r = runs.get((ar, D, "4e-4"))
        dev = abs(r["g"] / m["g"] - 1) if r and m else float("nan")
        checks.append(dict(check="A_b", what=f"{ar} g at D {D}, dx 4e-4 within 1e-3 of main's {m['g']:.10g}",
                           value=f"{r['g']:.10g} (dev {dev:.2e})" if r else "missing", ok=bool(dev < 1e-3)))
c = gate("f64", 30.068824)
q = float(c["ratio_dx2e-4"]) if c["ratio_dx2e-4"] else float("nan")
checks.append(dict(check="C_b", what="f64 fails G_b at D 30.068824, dx 2e-4 (ratio to dx 4e-4 outside 0.9-1.1)",
                   value=f"ratio {q:.4g}", ok=bool(abs(q - 1) > 0.1)))
with open(os.path.join(out, "checks_1b.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(checks[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(checks)
for r in rows:
    print(r)
for r in checks:
    print(r)
ok = all(r["ok"] for r in checks)
for D in (30.068824, 40.020065):
    print(f"G_b (dd) at D {D}: {gate('dd', D)['result']}")
print("instrument checks", "PASS" if ok else "FAIL", "(mutated)" if mutate else "")
print(f"exit {0 if ok else 1}")
sys.exit(0 if ok else 1)
