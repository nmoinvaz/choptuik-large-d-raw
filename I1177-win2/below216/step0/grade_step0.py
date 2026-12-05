"""#1177 below D 216, step 0: grade the six cases against plan_below216.md section 8's pass rule, mm5's numbers as written there before the run.
python grade_step0.py ROOT   (ROOT = the folder holding step0_*; exit 0 when the rule's verdict is pass, 1 when fail, 2 when the test is void)"""
import json
import re
import sys

ROOT = sys.argv[1]
MM5 = {"P3": dict(blocks=[4.5e-10, 4.7e-10, 7.2e-10, 1.4e-09, 3.0e-09, 2.5e-08, 6.6e-17], iters=3, endF=5.3e-29,
                  delta="1.691313033268791525275652300278453648937", dist=2.98e-8, model=2.08e-10),
       "P2": dict(blocks=[1.1e-09, 7.9e-10, 8.4e-10, 1.2e-09, 1.9e-09, 1.2e-07, 2.9e-16], iters=3, endF=2.4e-29,
                  delta="1.688846839838170556543138893765397417816", dist=1.82e-8, model=8.73e-11)}


def read(case):
    pre = open(f"{ROOT}/{case}/pre.log", encoding="utf-8").read()
    jl = open(f"{ROOT}/{case}/jump/jump.log", encoding="utf-8").read()
    m = re.search(r"max \|F\| per block \(double-double\) ([0-9.e+\- ]+?);", pre)
    blocks = [float(x) for x in m.group(1).split()]
    its = len(re.findall(r"^  it \d+: \|F\|", jl, re.M))
    endF = float(re.search(r"end state: qd max \|F\| ([0-9.e+\-]+)", jl).group(1))
    start = re.search(r"start: max \|F\| ([0-9.e+\-]+), Delta ([0-9.]+)", jl)
    delta = re.search(r"^  converged; Delta ([0-9.]+)", jl, re.M).group(1)
    return dict(blocks=blocks, iters=its, endF=endF, start_F=float(start.group(1)), start_delta=start.group(2), delta=delta,
                converged="  converged" in jl)


def cmp_blocks(a, b):
    return all(x <= y for x, y in zip(a, b))


out, void, fail = {}, [], []
from mpmath import mp, mpf
mp.dps = 50
for P, d in (("P3", MM5["P3"]), ("P2", MM5["P2"])):
    r2, r3, rs = read(f"step0_{P}_deg2"), read(f"step0_{P}_deg3"), read(f"step0_{P}_deg3_shift")
    # setup check: degree 2 reproduces mm5's guess |F| to two digits, three iterations, Delta to 1e-18
    rep = all(abs(x / y - 1) < 0.05 for x, y in zip(r2["blocks"], d["blocks"]))
    rep_it = r2["iters"] == d["iters"] and r2["converged"]
    rep_D = abs(mpf(r2["delta"]) - mpf(d["delta"])) < mpf("1e-18")
    if not (rep and rep_it and rep_D):
        void.append(f"{P}: degree-2 setup check fails (blocks {rep}, iterations {rep_it}, Delta {rep_D})")
    R1 = cmp_blocks(r3["blocks"], d["blocks"])
    R2 = r3["converged"] and r3["iters"] <= d["iters"] and r3["endF"] <= 1e-28
    ctl = not cmp_blocks(rs["blocks"], d["blocks"])
    if not ctl:
        void.append(f"{P}: the shifted control passes R1, so the rule cannot fail")
    dist3 = float(mpf(r3["start_delta"]) - mpf(r3["delta"]))
    dist2 = float(mpf(r2["start_delta"]) - mpf(r2["delta"]))
    if not R1 or not R2:
        fail.append(f"{P}: R1 {R1}, R2 {R2}")
    out[P] = dict(deg2=r2, deg3=r3, shift=rs, setup=dict(blocks=rep, iters=rep_it, delta=rep_D), R1=R1, R2=R2, control_fails_R1=ctl,
                  guess_distance_deg2=dist2, guess_distance_deg3=dist3, model_deg3=d["model"])
    print(f"{P}: setup (deg 2 reproduces mm5): blocks {rep}, iterations {rep_it}, Delta {rep_D}; guess distance deg 2 {dist2:+.3e} (mm5 {d['dist']:.2e})")
    print(f"    deg 3 blocks {r3['blocks']}")
    print(f"    mm5 blocks   {d['blocks']}")
    print(f"    R1 {R1}; R2 {R2} (iterations {r3['iters']}, end |F| {r3['endF']:.2e}, converged {r3['converged']}); guess distance deg 3 {dist3:+.3e} (model +{d['model']:.2e})")
    print(f"    shifted control: blocks {rs['blocks']} -> fails R1: {ctl}")
verdict = "VOID" if void else ("FAIL" if fail else "PASS")
print("verdict:", verdict, void or fail or "")
json.dump(dict(verdict=verdict, void=void, fail=fail, cases=out), open(f"{ROOT}/step0_result.json", "w"), indent=1)
sys.exit({"PASS": 0, "FAIL": 1, "VOID": 2}[verdict])
