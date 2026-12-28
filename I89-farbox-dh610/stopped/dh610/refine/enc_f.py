"""enc_f.py K: the f enclosure (X 1.02, SG 0.2, N 200, L 160) of node K's centre at its own e, as far_box_job.enclosures makes it, normalized for J 90, M 37"""
import os, subprocess, sys
import numpy as np
sys.path.insert(0, "~/Worktrees/choptuik-large-d/wip-i89-far-box/solver/inner_conv")
import far_box_job as j
k = int(sys.argv[1]); O = "~/Source/out-i89box/partF/own_all"; t = f"{O}/tmp{k}"; os.makedirs(t, exist_ok=True)
c = f"{O}/in/c{k}.npz"; e = float(np.load(c)["e"])
if os.path.exists(f"{t}/f.pkl"): print("node", k, "enclosure reused"); sys.exit(0)
cmd = [sys.executable, "-u", f"{j.HERE}/far_box_pilot.py", "enclose", f"--center={c}", f"--ere={e!r}", "--N=200", "--L=160", "--X=1.02", "--SG=0.2", f"--out={t}/f_raw.pkl"]
rc = subprocess.run(cmd, stdout=open(f"{t}/f.log", "w"), stderr=subprocess.STDOUT, cwd=j.HERE).returncode
if rc: raise SystemExit(f"enclosure of node {k} failed, exit {rc}")
j.normalize(f"{t}/f_raw.pkl", f"{t}/f.pkl", dict(J=90, M=37))
print("node", k, "e", e, "enclosure ok")
