"""estimate.py OUT RAW: wall time of one M = 9 box run, an extrapolation from M = 7 and the M = 9 runs as far as they
got.  RAW is the raw-data clone, read with git show.
  s/step ratio = M = 9 at (NTAY, NJAC) / M = 7 at 28/16 on this Mac, steps 25-325, four processes each
  step ratio   = steps of the M = 9 32/18 run / M = 7 steps at the same ray t
  M = 7 box    = I360-dh610/ord28 (dh610, rho 0.2, 4849 steps) or the certificate of record's steps at rho 0.15
32/20 is interpolated between 32/18 and 32/22.  The arc is assumed to scale as the ray does; no M = 9 arc step ran."""
import re
import subprocess
import sys

O, RAW = sys.argv[1:3]
STEP = re.compile(r"(ray|arc|real) t ([0-9.]+) .*steps (\d+) .*\[(\d+) s\]")


def rows(name):
    return [(m[1], float(m[2]), int(m[3]), int(m[4])) for m in map(STEP.search, open(f"{O}/pilots/{name}.steps.log")) if m]


def per_step(name):
    d = {n: s for leg, _, n, s in rows(name) if leg == "ray"}
    return (d[325] - d[25]) / 300


ps = {k: per_step(v) for k, v in (("M7 28/16", "growth7"), ("28/16", "growth28"), ("32/18", "growth32"),
                                  ("36/20", "growth36"), ("32/22", "growth32j22"))}
ps["32/20"] = (ps["32/18"] + ps["32/22"]) / 2
print("s/step on this Mac: " + "  ".join(f"{k} {v:.2f}" for k, v in ps.items()))

t9, n9 = max((t, n) for leg, t, n, _ in rows("growth32") if leg == "ray")
ref = [(t, n) for leg, t, n, _ in rows("ref_m7_cert_main") if leg == "ray"]
n7 = min(ref, key=lambda r: abs(r[0] - t9))[1]
print(f"steps to ray t = {t9:.3f}: M = 9 {n9}, M = 7 {n7}, ratio {n9 / n7:.2f}")

log = subprocess.run(["git", "-C", RAW, "show", "origin/main:I360-dh610/ord28/logs/A_M2_box_M7_main.steps.log"],
                     capture_output=True, text=True, check=True).stdout
legs = re.findall(r"leg (\w+) done: (\d+) steps, (\d+) s", log)
n, sec = sum(int(a) for _, a, _ in legs), sum(int(b) for _, _, b in legs)
print("dh610 M = 7 28/16 box: " + ", ".join(f"{leg} {a} steps {int(b) / int(a):.2f} s/step" for leg, a, b in legs)
      + f"; {n} steps, {sec} s")
g = rows("growth7")
ray_end = max(r[2] for r in g if r[0] == "ray")
done = ray_end + max(r[2] for r in g if r[0] == "arc")
mac = (max(r[3] for r in g) - min(r[3] for r in g)) / (done - min(r[2] for r in g))
box7 = mac * (3043 + 1429 + 126)  # ray and arc steps of the certificate of record, real leg as dh610's
print(f"this Mac M = 7 28/16: {mac:.2f} s/step over {done} steps; box of 4598 steps {box7:.0f} s")
for k in ("32/18", "32/20"):
    r = ps[k] / ps["M7 28/16"] * n9 / n7
    print(f"M = 9 box at {k}: {r:.2f} times M = 7's; dh610 {sec * r / 3600:.0f} h; this Mac {box7 * r / 3600:.0f} h"
          "")
