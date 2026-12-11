#!/usr/bin/env python3
"""Mutation matrix: for each mutation, selftest --quick --mutate M and enclose --mutate M (production NT) with the baseline
centre. Writes mut/<name>.selftest.log, mut/<name>.enclose.log and mutation_matrix.md. At most 3 processes at a time."""
import os, re, subprocess, sys, time, json
from concurrent.futures import ThreadPoolExecutor
HOME = os.path.expanduser("~")
OUT = f"{HOME}/outac21"
CODE = f"{HOME}/wac21/solver/proof/implosion_r_enclose.py"
CEN = f"{OUT}/runs/centre_final.json"
os.makedirs(f"{OUT}/mut_final", exist_ok=True)
sys.path.insert(0, f"{HOME}/wac21/solver/proof")
import implosion_r_enclose as m
names = [n for n in m.MUTATIONS]
COMMON = ["--u_m", "5.6", "--nt_s", "600", "--nt_0", "500", "--prec", "1024"]
def run(cmd, log):
    with open(log, "w") as f:
        p = subprocess.run(["nice", "-n", "10", "python3", CODE] + cmd, stdout=f, stderr=subprocess.STDOUT, cwd=f"{HOME}/wac21")
    return p.returncode
def job(name):
    r1 = run(["selftest", "--quick", "--u_m", "5.6", "--mutate", name], f"{OUT}/mut_final/{name}.selftest.log")
    r2 = run(["enclose"] + COMMON + ["--center", CEN, "--box", "1e-14", "--rounds", "2", "--mutate", name], f"{OUT}/mut_final/{name}.enclose.log")
    return name, r1, r2
rows = []
with ThreadPoolExecutor(3) as ex:
    for name, r1, r2 in ex.map(job, names):
        st = open(f"{OUT}/mut_final/{name}.selftest.log").read()
        en = open(f"{OUT}/mut_final/{name}.enclose.log").read()
        failed_items = re.findall(r"^  (S[0-9a-z]+[^:]*): FAIL", st, re.M)
        mres = re.search(r"RESULT: r in \[([0-9.]+), ([0-9.]+)\]\s+width (\S+)", en)
        last = [l for l in en.strip().splitlines() if "FAIL" in l or "does not close" in l or "inconsistent" in l]
        rows.append(dict(name=name, selftest_exit=r1, enclose_exit=r2, failed_items=failed_items,
                         interval=(mres.group(1), mres.group(2), mres.group(3)) if mres else None, note=(last[-1][:160] if last else "")))
        print(rows[-1], flush=True)
json.dump(rows, open(f"{OUT}/mutation_matrix_final.json", "w"), indent=1)
