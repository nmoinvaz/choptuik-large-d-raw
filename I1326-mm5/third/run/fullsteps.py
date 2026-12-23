"""Full Newton steps of the M = 7 inner zero (m7_zero_mp.py run, full system) from p_out of each zero's record, at R 0.10 and 0.09."""
import json
import os
import subprocess
import sys

OUT = os.path.expanduser("~/Source/out-1326t")
Y = os.path.expanduser("~/Source/out-1326y")
CODE = os.path.expanduser("~/Source/choptuik-1326t/solver/proof/m7_zero_mp.py")
PY = os.path.expanduser("~/Source/venv-1274/bin/python")
RECS = {"z1": "z1/f7_r010.json", "z2": "z2/m7/y2_r010.json"}
for z, rec in RECS.items():
    p = json.load(open(os.path.join(Y, rec)))["history"][-1]["p_out"]
    for rho in ("0.10", "0.09"):
        name = f"{OUT}/zfull/full_{z}_r{rho}"
        r = subprocess.run([sys.executable, os.path.join(OUT, "run/launch.py"), name + ".stdout", OUT + "/zfull", PY, "-u", "-B", CODE, "run", "--M=7",
                            f"--rho={rho}", f"--xi1={rho}", "--mixed", "--modes=full", "--max_iters=4", "--p=" + ",".join(p),
                            f"--out={name}.json", f"--log={name}.log"], capture_output=True, text=True)
        print(z, rho, rec, r.stdout.strip(), r.stderr.strip())
