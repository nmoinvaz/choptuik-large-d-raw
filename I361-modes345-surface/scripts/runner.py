#!/usr/bin/env python3
"""runner.py JOBS.txt: run one lane of jobs one after another, one BLAS thread each. A job line is NAME SCRIPT ARGS...; SCRIPT is taken from
ladder/solver/inner_conv (the files of wip/i361-conv-ladder 916bc9b1b) unless it starts with repo:, then from the task's worktree. The working folder is
this one. Each job logs to logs/NAME.log and appends a line to runs.tsv: name, start UTC, wall s, peak working set GB, exit, command. A remake or center job that fails
stops the lane."""
import datetime
import os
import subprocess
import sys
import time

OUT = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
LADDER = f"{OUT}/ladder/solver/inner_conv"
REPO = "C:/Users/nathan/Source/choptuik-361ms345/solver/inner_conv"
WRAP = """
import atexit, ctypes, ctypes.wintypes as wt, os, runpy, sys
class PMC(ctypes.Structure):
    _fields_ = [("cb", wt.DWORD), ("faults", wt.DWORD)] + [(n, ctypes.c_size_t) for n in ("peak_ws", "ws", "qpp", "qp", "qpnp", "qnp", "pf", "peak_pf")]
def peak():
    k = ctypes.windll.kernel32; k.GetCurrentProcess.restype = wt.HANDLE; p = PMC(); p.cb = ctypes.sizeof(p)
    f = ctypes.windll.psapi.GetProcessMemoryInfo; f.argtypes = [wt.HANDLE, ctypes.c_void_p, wt.DWORD]; f(k.GetCurrentProcess(), ctypes.byref(p), p.cb)
    print(f"# peak_gb {p.peak_ws / 2 ** 30:.2f}", flush=True)
atexit.register(peak)
script = sys.argv[1]; sys.argv = sys.argv[1:]; sys.path.insert(0, os.path.dirname(script)); runpy.run_path(script, run_name="__main__")
"""
env = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", MKL_NUM_THREADS="1", PYTHONDONTWRITEBYTECODE="1")
os.makedirs(f"{OUT}/logs", exist_ok=True)
for line in open(sys.argv[1]):
    f = line.split()
    if not f or f[0].startswith("#"):
        continue
    name, script, rest = f[0], f[1], f[2:]
    path = f"{REPO}/{script[5:]}" if script.startswith("repo:") else f"{LADDER}/{script}"
    start = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%S"); t = time.time()
    with open(f"{OUT}/logs/{name}.log", "w") as log:
        log.write(f"# {start} UTC: {script} {' '.join(rest)}\n"); log.flush()
        rc = subprocess.call([sys.executable, "-B", "-u", "-c", WRAP, path, *rest], stdout=log, stderr=subprocess.STDOUT, env=env, cwd=OUT)
        log.write(f"# exit {rc}\n")
    text = open(f"{OUT}/logs/{name}.log", errors="replace").read()
    peak = text.rsplit("# peak_gb ", 1)[1].split()[0] if "# peak_gb " in text else "nan"
    with open(f"{OUT}/runs.tsv", "a") as r:
        r.write(f"{name}\t{start}\t{time.time() - t:.0f}\t{peak}\t{rc}\t{script} {' '.join(rest)}\n")
    if rc and name.startswith(("seed", "walk", "ladder", "conv", "nk")):
        sys.exit(rc)
