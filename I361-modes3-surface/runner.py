#!/usr/bin/env python3
"""runner.py JOBS.txt: run one lane of jobs one after another. A job line is NAME CENTRE CMD [options]; CENTRE is inputs/CENTRE.
Each job logs to logs/NAME.log, writes json to res/NAME/ and appends a line to runs.tsv: name, start UTC, wall s, peak GB, exit, command."""
import ctypes
import ctypes.wintypes as wt
import datetime
import os
import subprocess
import sys
import time

OUT = os.path.dirname(os.path.abspath(__file__))
PY = sys.executable
PROG = "C:/Users/nathan/Source/choptuik-361ms2/solver/inner_conv/mode_second.py"


class PMC(ctypes.Structure):
    _fields_ = [("cb", wt.DWORD), ("faults", wt.DWORD)] + [(n, ctypes.c_size_t) for n in
                ("peak_ws", "ws", "qpp", "qp", "qpnp", "qnp", "pf", "peak_pf")]


def peak_gb(proc):
    pmc = PMC(); pmc.cb = ctypes.sizeof(pmc)
    ok = ctypes.windll.psapi.GetProcessMemoryInfo(wt.HANDLE(int(proc._handle)), ctypes.byref(pmc), pmc.cb)
    return pmc.peak_ws / 2 ** 30 if ok else float("nan")


env = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", MKL_NUM_THREADS="1")
os.makedirs(f"{OUT}/logs", exist_ok=True)
for line in open(sys.argv[1]):
    f = line.split()
    if not f or f[0].startswith("#"):
        continue
    name, centre, rest = f[0], f[1], f[2:]
    os.makedirs(f"{OUT}/res/{name}", exist_ok=True)
    cmd = [PY, "-I", "-B", "-u", PROG, f"{OUT}/inputs/{centre}", *rest, f"--out={OUT}/res/{name}"]
    start = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%S"); t = time.time()
    with open(f"{OUT}/logs/{name}.log", "w") as log:
        log.write(f"# {start} UTC: mode_second.py inputs/{centre} {' '.join(rest)}\n"); log.flush()
        p = subprocess.Popen(cmd, stdout=log, stderr=subprocess.STDOUT, env=env, cwd=OUT)
        rc = p.wait()
        log.write(f"# exit {rc}\n")
    with open(f"{OUT}/runs.tsv", "a") as r:
        r.write(f"{name}\t{start}\t{time.time() - t:.0f}\t{peak_gb(p):.2f}\t{rc}\tinputs/{centre} {' '.join(rest)}\n")
