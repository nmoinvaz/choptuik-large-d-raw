#!/usr/bin/env python3
"""Second mutation matrix: planted target (1.0790, centre displaced 3e-11, box 1e-10) for the bound/Krawczyk/dual mutations,
plus chart_Tinf with the baseline centre. Logs in mut2/."""
import os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
HOME = os.path.expanduser("~"); OUT = f"{HOME}/outac21"; CODE = f"{HOME}/wac21/solver/proof/implosion_r_enclose.py"
CEN = f"{OUT}/runs/centre_600.json"
os.makedirs(f"{OUT}/mut2", exist_ok=True)
names = ["none", "mtail_x01", "lip_x01", "delta_x1", "enorm_x01", "b_drop_q", "k_noB", "k_pointJ", "skip_ztail", "dual_r", "dual_div", "jnorm_drop", "chart_Tinf"]
def job(name):
    cmd = ["nice", "-n", "10", "python3", CODE, "enclose", "--center", CEN, "--box", "1e-10", "--rounds", "8"]
    if name != "chart_Tinf":
        cmd += ["--plant", "1.0790", "--displace", "3e-11"]
    if name != "none":
        cmd += ["--mutate", name]
    log = f"{OUT}/mut2/{name}.log"
    with open(log, "w") as f:
        rc = subprocess.run(cmd, stdout=f, stderr=subprocess.STDOUT, cwd=f"{HOME}/wac21").returncode
    return name, rc, log
with ThreadPoolExecutor(3) as ex:
    for name, rc, log in ex.map(job, names):
        t = open(log).read()
        z = re.findall(r"planted z_0 in the enclosure: (\w+)", t)
        w = re.findall(r"width (\S+)", t)
        print(name, "exit", rc, "z0 in enclosure:", z[-1] if z else None, "width", w[-1] if w else None,
              "|", [l[:110] for l in t.splitlines() if "FAIL" in l or "does not close" in l][-1:], flush=True)
