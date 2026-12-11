#!/usr/bin/env python3
"""Width of the enclosure against NT (u_m 5.6, 1024 bits): center + enclose for each pair; logs in nt/. 2 workers."""
import os, re, subprocess, json
from concurrent.futures import ThreadPoolExecutor
HOME = os.path.expanduser("~"); OUT = f"{HOME}/outac21"; CODE = f"{HOME}/wac21/solver/proof/implosion_r_enclose.py"
os.makedirs(f"{OUT}/nt", exist_ok=True)
pairs = [(150, 130), (200, 170), (250, 210), (300, 250), (400, 340)]
def sh(cmd, log):
    with open(log, "w") as f:
        return subprocess.run(["nice", "-n", "10", "python3", CODE] + cmd, stdout=f, stderr=subprocess.STDOUT, cwd=f"{HOME}/wac21").returncode
def job(p):
    ns, n0 = p
    c = f"{OUT}/nt/centre_{ns}_{n0}.json"
    r1 = sh(["center", "--nt_s", str(ns), "--nt_0", str(n0), "--out", c], f"{OUT}/nt/center_{ns}_{n0}.log")
    r2 = sh(["enclose", "--nt_s", str(ns), "--nt_0", str(n0), "--center", c, "--box", "1e-14", "--out", f"{OUT}/nt/enclose_{ns}_{n0}.json"], f"{OUT}/nt/enclose_{ns}_{n0}.log")
    return p, r1, r2
with ThreadPoolExecutor(1) as ex:
    for p, r1, r2 in ex.map(job, pairs):
        t = open(f"{OUT}/nt/enclose_{p[0]}_{p[1]}.log").read()
        w = re.findall(r"width (\S+)", t); d = re.findall(r"delta_P_s \[([^ ]+)", t); r25 = re.findall(r"rounds to the table's 25 digits: (\w+)", t)
        print(p, "exit", r1, r2, "width", w[-1] if w else None, "delta_P_s", d[-1] if d else None, "rounds to table 25:", r25[-1] if r25 else None, flush=True)
