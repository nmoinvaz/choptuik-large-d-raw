"""Compares my single evaluations of #1272's known-zero cell with the stored records, and writes the cell's grid file
for m7_wind.py read.  usage: ctl_check.py CTL_DIR RAW_PTS_DIR [--mutate=stored|corner]
PASS (exit 0) iff every corner has H step <= 1e-14 and |r1 - stored| <= 1e-6 |stored|, and |r1| at the known zero is
at most 1e-3 of the smallest corner |r1|. --mutate=stored scales the stored r1 by 1 + 1e-4 (must fail);
--mutate=corner gives corner c22 the r1 of c11 in the grid file (read must then count 0)."""
import json
import os
import sys

ctl, raw = sys.argv[1], sys.argv[2]
mut = next((a.split("=")[1] for a in sys.argv[3:] if a.startswith("--mutate=")), None)
z = lambda d: complex(float(d["r1"][0]), float(d["r1"][1]))
corners = [("c11", 0, 0, "i1_j1"), ("c21_rate4", 1, 0, "i2_j1"), ("c12", 0, 1, "i1_j2"), ("c22", 1, 1, "i2_j2")]
ok, lines, small = True, [], None
for name, i, j, stored in corners:
    f = os.path.join(ctl, name + ".json")
    d, s = json.load(open(f)), json.load(open(os.path.join(raw, stored + ".json")))
    assert (d["A"], d["w"]) == (s["A"], s["w"])
    zs = z(s) * (1 + 1e-4 if mut == "stored" else 1)
    rel = abs(z(d) - zs) / abs(zs)
    good = rel <= 1e-6 and d["H_step"] <= 1e-14
    ok &= good
    small = min(small or abs(z(d)), abs(z(d)))
    print(f"{name}: A {d['A']} w {d['w']} r1 {z(d):.9e} stored {z(s):.9e} rel diff {rel:.2e} H step {d['H_step']:.1e} "
          f"steps {d['history'][0]['steps']} against {s['history'][-1]['steps']}: {'PASS' if good else 'FAIL'}")
    v = z(json.load(open(os.path.join(ctl, "c11.json")))) if mut == "corner" and name == "c22" else z(d)
    lines.append({"i": i, "j": j, "A": d["A"], "w": d["w"], "status": "converged", "file": f,
                  "r1": [repr(v.real), repr(v.imag)]})
d = json.load(open(os.path.join(ctl, "zero.json")))
good = abs(z(d)) <= 1e-3 * small and d["H_step"] <= 1e-14
ok &= good
print(f"known zero A {d['A'][:22]} w {d['w'][:22]}: |r1| {abs(z(d)):.2e}, smallest corner |r1| {small:.2e}, H step "
      f"{d['H_step']:.1e}: {'PASS' if good else 'FAIL'}")
with open(os.path.join(ctl, "ctl_cell" + (f"_{mut}" if mut else "") + ".jsonl"), "w") as fh:
    fh.writelines(json.dumps(x) + "\n" for x in lines)
sys.exit(0 if ok else 1)
