#!/usr/bin/env python3
"""Run certify_M.py's `plan` on the stored centres under four OpenBLAS kernels, with the code under test (the worktree) and with the
code before the change (git archive of OLD), and with the code under test in --la=numpy mode. Logs go to plan/.
    run_plan.py WORKTREE OLD_COMMIT [--out=plan]
Each run is one process, nice 10, OPENBLAS_NUM_THREADS=1."""
import os
import subprocess
import sys
import tarfile
import tempfile

wt, old = sys.argv[1], sys.argv[2]
out = "plan"
for a in sys.argv[3:]:
    if a.startswith("--out="):
        out = a[6:]
os.makedirs(out, exist_ok=True)
PY = os.path.expanduser("~/Source/choptuik-large-d/.venv/bin/python")
tree = tempfile.mkdtemp(prefix="plan_old_")
tar = subprocess.run(["git", "-C", wt, "archive", old, "solver/proof/*.py"], check=True, capture_output=True).stdout
with open(os.path.join(tree, "old.tar"), "wb") as fh:
    fh.write(tar)
with tarfile.open(os.path.join(tree, "old.tar")) as t:
    t.extractall(tree)
oldproof = os.path.join(tree, "solver", "proof")
newproof = os.path.join(wt, "solver", "proof")
CENTRES = {"M3_c": "A_M_refine_M3_c.json", "M5_a": "A_M_refine_M5_a.json"}
KERNELS = ["default", "Haswell", "Prescott", "Nehalem"]
for k in KERNELS:
    env = dict(os.environ, OPENBLAS_NUM_THREADS="1")
    env.pop("OPENBLAS_CORETYPE", None)
    if k != "default":
        env["OPENBLAS_CORETYPE"] = k
    for c, fn in CENTRES.items():
        centre = os.path.join(newproof, "data", fn)
        for label, proof, extra in (("new", newproof, []), ("numpy", newproof, ["--la=numpy"]), ("old", oldproof, [])):
            r = subprocess.run(["nice", "-n", "10", PY, os.path.join(proof, "certify_M.py"), "plan", f"--centre={centre}"] + extra,
                               capture_output=True, text=True, env=env)
            with open(os.path.join(out, f"{label}_{c}_{k}.log"), "w") as fh:
                fh.write(r.stdout)
            print(label, c, k, "rc", r.returncode, "stderr bytes", len(r.stderr), flush=True)
