"""The slope at each radius's own point after full Newton steps: the last evaluated iterate of out-1326t/zfull (full step below 1e-30)."""
import json
import os
import subprocess
import sys

import mpmath as mp

mp.mp.dps = 60
OUT = os.path.expanduser("~/Source/out-1326t")
CODE = os.path.expanduser("~/Source/choptuik-1326t/solver/inner_pert/first_order_mp.py")
PY = os.path.expanduser("~/Source/venv-1274/bin/python")
pts = {}
for z in ("z1", "z2"):
    for rho in ("0.10", "0.09"):
        h = json.load(open(f"{OUT}/zfull/full_{z}_r{rho}.json"))["history"][-1]
        assert h["mode"] == "none" and h["full_step_outer"] < 1e-30 and h["full_step_inner"] < 1e-30 and h["g_max"] < 1e-32
        pts[z, rho] = h["p_in"]
        print(z, rho, "it", h["it"], "g_max %.2g step %.2g %.2g" % (h["g_max"], h["full_step_outer"], h["full_step_inner"]))
    print(z, "p at 0.09 minus p at 0.10:", " ".join(mp.nstr(mp.mpf(a) - mp.mpf(b), 3) for a, b in zip(pts[z, "0.09"], pts[z, "0.10"])))
if "--launch" in sys.argv:
    for (z, rho), p in pts.items():
        name = f"{OUT}/slopes/tuned_{z}_r{rho}"
        r = subprocess.run([sys.executable, os.path.join(OUT, "run/launch.py"), name + ".stdout", OUT + "/slopes", PY, "-B", CODE, "point", "--M=7",
                            "--p=" + ",".join(p), f"--rho={rho}", f"--out={name}.json", f"--log={name}.log"], capture_output=True, text=True)
        print(z, rho, r.stdout.strip(), r.stderr.strip())
