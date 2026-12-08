#!/usr/bin/env python3
"""#1222 Amendment 3 step 1: checks of the D 300 smoke (smoke_1222c.sh).  smoke_1222c_check.py SMOKEDIR START

S1 the long solve stopped at 2 products and logged step_p2.npz and step_final.npz
S2 the two saved steps are equal, array for array
S3 the saved dDelta equals the record's dDelta_full bit for bit
S4 trueres on the step does not refuse; the control s x 1.001 reads 1e-3 within 1.01 rho + 1e-9
S5 a step saved with another state blob is refused (trueres exits non-zero)
The rho of the step against its rr is printed, not judged."""
import json
import os
import subprocess
import sys

import numpy as np

import form_s_nk as fn

S, START = sys.argv[1], sys.argv[2]
sd = os.path.join(S, "save")
ok = True


def check(name, cond, text):
    global ok
    ok = ok and bool(cond)
    print(f"  {name} {'PASS' if cond else 'FAIL'}: {text}", flush=True)


solve = None
for ln in open(os.path.join(sd, "nk.jsonl")):
    r = json.loads(ln)
    if r.get("event") == "solve":
        solve = r
check("S1", solve and solve["products"] == 2 and all(os.path.exists(os.path.join(sd, f"step_{x}.npz")) for x in ("p2", "final")),
      f"products {solve and solve['products']}, rr {solve and solve['res']!r}")
d2, m2 = fn.load_step(os.path.join(sd, "step_p2.npz"))
df, mf = fn.load_step(os.path.join(sd, "step_final.npz"))
check("S2", all(np.array_equal(a, b) for a, b in zip(d2, df)), f"8 parts equal, meta state {mf['state'][:12]}, kfreeze {mf['kfreeze']}")
rec = [json.loads(x) for x in open(os.path.join(sd, "release_ls.jsonl"))][-1]
check("S3", mf["dDelta"] == rec["dDelta_full"], f"step dDelta {mf['dDelta']!r}, record {rec['dDelta_full']!r}")
kf = int(mf["kfreeze"])
fn.save_step(os.path.join(S, "bad.npz"), df, j=2, state="0" * 40)
base = [sys.executable, "-u", os.path.join(os.path.dirname(fn.__file__), "form_s_nk.py"), "trueres", START, S, "--kf", str(kf),
        "--kmax", "31", "--threads", "8", "--hexp", "140", "--central", "1"]
step = os.path.join(sd, "step_final.npz")
p = subprocess.run(base + ["--items", f"S={step},Sctl={step}@1.001", "--also", "f210"], capture_output=True, text=True)
print(p.stdout[-1500:], p.stderr[-500:])
recs = {}
tf = os.path.join(S, "trueres.jsonl")
if os.path.exists(tf):
    recs = {r["name"]: r for r in map(json.loads, open(tf))}
if p.returncode == 0 and "S" in recs and "Sctl" in recs:
    rho, rc = recs["S"]["rho"], recs["Sctl"]["rho"]
    check("S4", abs(rc - 1e-3) <= 1.01 * rho + 1e-9, f"rho {rho:.3e} (rr {solve['res']:.3e}, rho_f210 {recs['S']['rho_f210']:.3e}), "
          f"control {rc:.6e} against 1e-3")
else:
    check("S4", False, f"trueres rc {p.returncode}, records {sorted(recs)}")
q = subprocess.run(base + ["--items", f"B={os.path.join(S, 'bad.npz')}"], capture_output=True, text=True)
check("S5", q.returncode != 0 and "was made at state" in (q.stdout + q.stderr), f"rc {q.returncode}: {(q.stderr or q.stdout).strip().splitlines()[-1:]}")
print(f"smoke {'PASS' if ok else 'FAIL'}")
sys.exit(0 if ok else 1)
