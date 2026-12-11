#!/usr/bin/env python3
"""Third matrix (final code): planted target (honesty of B at z_0, containment of z_0) for the bound/Krawczyk/dual/new mutations,
and selftest --quick + baseline-centre enclose for the four mutations added late. Logs in mut3/."""
import os, re, subprocess
from concurrent.futures import ThreadPoolExecutor
HOME = os.path.expanduser("~"); OUT = f"{HOME}/outac21"; CODE = f"{HOME}/wac21/solver/proof/implosion_r_enclose.py"
CEN = f"{OUT}/runs/centre_600.json"
os.makedirs(f"{OUT}/mut3", exist_ok=True)
planted = ["none", "mtail_x01", "lip_x01", "delta_x1", "enorm_x01", "b_drop_q", "skip_ztail", "jnorm_drop", "ps_root", "evec_sign", "k_sign", "dat_j"]
newm = ["ps_root", "evec_sign", "k_sign", "dat_j"]
def sh(cmd, log):
    with open(log, "w") as f:
        return subprocess.run(["nice", "-n", "10", "python3", CODE] + cmd, stdout=f, stderr=subprocess.STDOUT, cwd=f"{HOME}/wac21").returncode
def job(kind, name):
    mut = [] if name == "none" else ["--mutate", name]
    if kind == "planted":
        rc = sh(["enclose", "--center", CEN, "--box", "1e-10", "--rounds", "8", "--plant", "1.0790", "--displace", "3e-11"] + mut, f"{OUT}/mut3/{name}.planted.log")
    elif kind == "selftest":
        rc = sh(["selftest", "--quick"] + mut, f"{OUT}/mut3/{name}.selftest.log")
    else:
        rc = sh(["enclose", "--center", CEN, "--box", "1e-14", "--rounds", "2"] + mut, f"{OUT}/mut3/{name}.enclose.log")
    return kind, name, rc
jobs = [("planted", n) for n in planted] + [(k, n) for n in newm for k in ("selftest", "baseline")]
with ThreadPoolExecutor(3) as ex:
    for kind, name, rc in ex.map(lambda a: job(*a), jobs):
        log = f"{OUT}/mut3/{name}.{'planted' if kind == 'planted' else ('selftest' if kind == 'selftest' else 'enclose')}.log"
        t = open(log).read()
        z = re.findall(r"planted z_0 in the enclosure: (\w+)", t)
        hon = re.findall(r"B >= \|eps\|: (\[[^\]]*\])", t)
        w = re.findall(r"width (\S+)", t)
        bad = [l.strip()[:70] for l in t.splitlines() if ": FAIL" in l and l.strip().startswith("S")]
        print(kind, name, "exit", rc, "z0:", z[-1] if z else None, "honest:", hon[-1] if hon else None, "width", w[-1] if w else None,
              "failed items:", [b.split(":")[0] for b in bad], flush=True)
