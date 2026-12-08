#!/usr/bin/env python3
"""#1222 Amendment 4: checks of the D 300 smoke (smoke_1222d.sh).  smoke_1222d_check.py SMOKEDIR START [--mutate rho|step]

S1 judge off, nk_max 2: the step equals Amendment 3's smoke (smoke_d300_trueres/save) array for array
S0 judge off, nk_max 25: runs to its own stop; reference for S2 and S4
S2 judge on at 1e-26: first judge passes -> the step equals S0's bit for bit, same products, 1 judge; else ends converged or
   stalled and the final judged rho is at most 1e-26
S3 trueres on S2's step: rho_c140 equals the last judged rho to 1e-6 relative; the control s x 1.001 reads 1e-3
S4 --nk_true_mutate skip: the step equals S0's bit for bit, 0 judges
S7 judge on at 1e-32, the judge's h 2^-70 (the replaced path; S6 at 1e-34 failed, Amendment 4e): ends converged (last judged rho <= 1e-32) or true_stalled, <= 25 products (S7a);
   trueres on every judged step equals its record's rho to 1e-6 relative, control reads 1e-3 (S7b, at S7's own judge h); the replacements are
   reported (S7c); at least one judge replaced the residual (S7d)
--mutate rho: every judged rho read from the records is multiplied by 1.001, --mutate step: S0's step is changed in one
part by one ulp; each must exit 1."""
import json
import os
import subprocess
import sys

import numpy as np

import form_s_nk as fn

S, START = sys.argv[1], sys.argv[2]
mut = sys.argv[4] if len(sys.argv) > 4 and sys.argv[3] == "--mutate" else "none"
ok = True


def check(name, cond, text):
    global ok
    ok = ok and bool(cond)
    print(f"  {name} {'PASS' if cond else 'FAIL'}: {text}", flush=True)


def recs(run):
    return [json.loads(x) for x in open(os.path.join(S, run, "nk.jsonl"))]


def solve_of(run):
    return [r for r in recs(run) if r.get("event") == "solve"][-1]


def judges_of(run):
    js = [r for r in recs(run) if r.get("event") == "judge"]
    if mut == "rho":
        for r in js:
            r["rho"] *= 1.001
    return js


def step_of(run, name="final"):
    return fn.load_step(os.path.join(S, run, f"step_{name}.npz"))


def equal(a, b):
    return all(np.array_equal(x, y) for x, y in zip(a, b))


s1, m1 = step_of("S1")
ref, mr = fn.load_step(os.path.join(os.path.dirname(S), "smoke_d300_trueres", "save", "step_final.npz"))
check("S1", equal(s1, ref) and solve_of("S1")["products"] == 2, f"the step equals Amendment 3's: {equal(s1, ref)}, products "
      f"{solve_of('S1')['products']}, rr {solve_of('S1')['res']!r}, dDelta {m1['dDelta']!r}")
s0, m0 = step_of("S0")
if mut == "step":
    s0 = tuple(np.array(p) for p in s0)
    s0[0][-1] = np.nextafter(s0[0][-1], 1.0)
v0 = solve_of("S0")
check("S0", v0["converged"] and "judges" not in v0, f"products {v0['products']}, rr {v0['res']!r}, change {v0['change']:.3e}, "
      f"converged {v0['converged']}, dDelta {m0['dDelta']!r}")
v2, j2 = solve_of("S2"), judges_of("S2")
s2, m2 = step_of("S2")
if j2 and j2[0]["rho"] <= 1e-26:
    check("S2", len(j2) == 1 and equal(s2, s0) and v2["products"] == v0["products"] and v2["converged"],
          f"first judge passes (rho {j2[0]['rho']:.3e}, rr {j2[0]['rr']:.3e}); step equals S0's {equal(s2, s0)}, products "
          f"{v2['products']} against {v0['products']}, judges {len(j2)}")
else:
    check("S2", j2 and (v2["converged"] and j2[-1]["rho"] <= 1e-26 or v2.get("true_stalled")),
          f"first judge failed (rho {j2[0]['rho'] if j2 else None}); {len(j2)} judges, converged {v2['converged']}, stalled "
          f"{v2.get('true_stalled')}, last rho {j2[-1]['rho'] if j2 else None}")
v4, j4 = solve_of("S4"), judges_of("S4")
s4, m4 = step_of("S4")
check("S4", equal(s4, s0) and not j4 and v4["products"] == v0["products"] and not v4.get("true_converged"),
      f"skip: step equals S0's {equal(s4, s0)}, judges {len(j4)}, products {v4['products']}")
v6, j6 = solve_of("S7"), judges_of("S7")
last = j6[-1]["rho"] if j6 else None
check("S7a", j6 and v6["products"] <= 25 and ((v6["converged"] and last <= 1e-32) or v6.get("true_stalled")),
      f"{len(j6)} judges, {v6['products']} products, converged {v6['converged']}, true_stalled {v6.get('true_stalled')}, judged rho "
      f"{', '.join(f'{r['rho']:.3e}' for r in j6)}")
check("S7d", any("rr_after" in r for r in j6), f"{sum('rr_after' in r for r in j6)} of {len(j6)} judges replaced the residual")
for k, r in enumerate(j6):
    print(f"      S7c judge {k}: at product {r['j']}, rr {r['rr']:.3e}, rho {r['rho']:.3e}"
          + (f", after the replacement rr {r['rr_after']:.3e}, update {r['dx']:.3e}" if "rr_after" in r else ", no replacement"), flush=True)
# trueres on S2's final step at the solve's judge (2^-140) and on every S7 judged step at S7's judge (2^-70, J7H), each with a control
kf = int(m2["kfreeze"])
J7H = 70
items = ["S2=" + os.path.join(S, "S2", "step_final.npz"), "S2ctl=" + os.path.join(S, "S2", "step_final.npz") + "@1.001"]
items7 = []
for k in range(len(j6)):
    p = os.path.join(S, "S7", f"step_j{k}.npz")
    items7 += [f"S7j{k}={p}"] + ([f"S7ctl={p}@1.001"] if k == len(j6) - 1 else [])
tf = os.path.join(S, "trueres.jsonl")
if os.path.exists(tf):
    os.rename(tf, f"{tf}.{int(os.path.getmtime(tf))}")
rcs = []
for hexp, its in ((140, items), (J7H, items7)):
    p = subprocess.run([sys.executable, "-u", os.path.join(os.path.dirname(fn.__file__), "form_s_nk.py"), "trueres", START, S, "--kf",
                        str(kf), "--kmax", "31", "--threads", "8", "--hexp", str(hexp), "--central", "1", "--items", ",".join(its),
                        "--also", "f210"], capture_output=True, text=True)
    rcs.append(p.returncode)
    print(p.stdout[-2500:], p.stderr[-500:])
p.returncode = max(rcs)
tr = {r["name"]: r for r in map(json.loads, open(tf))} if os.path.exists(tf) else {}


def close(a, b):
    return abs(a - b) <= 1e-6 * max(abs(a), abs(b)) + 1e-60


if p.returncode == 0 and "S2" in tr and "S2ctl" in tr and j2:
    rho = tr["S2"]["rho"]
    check("S3", close(rho, j2[-1]["rho"]) and abs(tr["S2ctl"]["rho"] - 1e-3) <= 1.01 * rho + 1e-9,
          f"trueres rho {rho:.6e} against the last judged {j2[-1]['rho']:.6e}; control {tr['S2ctl']['rho']:.6e}")
else:
    check("S3", False, f"trueres rc {p.returncode}, records {sorted(tr)}")
good = p.returncode == 0 and all(f"S7j{k}" in tr for k in range(len(j6))) and "S7ctl" in tr
bad = [k for k in range(len(j6)) if good and not close(tr[f"S7j{k}"]["rho"], j6[k]["rho"])]
check("S7b", good and not bad and abs(tr["S7ctl"]["rho"] - 1e-3) <= 1.01 * tr[f"S7j{len(j6) - 1}"]["rho"] + 1e-9,
      "trueres rho of each judged step: " + (", ".join(f"{tr[f'S7j{k}']['rho']:.6e}" for k in range(len(j6))) if good else "missing")
      + f"; mismatches {bad}")
print(f"smoke {'PASS' if ok else 'FAIL'}")
sys.exit(0 if ok else 1)
