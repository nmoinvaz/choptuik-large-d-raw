#!/usr/bin/env python3
"""parcheck.py N OUTDIR < jobs: runs each line "WANT_RC NAME COMMAND..." with N at a time under nice 10, output in OUTDIR/NAME.out; exits 1 if any rc differs."""
import os, shlex, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
n, out = int(sys.argv[1]), sys.argv[2]
os.makedirs(out, exist_ok=True)
env = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1")
def one(ln):
    want, name, cmd = ln.split(None, 2)
    t = time.time()
    with open(os.path.join(out, name + ".out"), "w") as f:
        rc = subprocess.run(["nice", "-n", "10", *shlex.split(cmd)], stdout=f, stderr=subprocess.STDOUT, env=env, stdin=subprocess.DEVNULL).returncode
    print(f"{'ok   ' if rc == int(want) else 'WRONG'} {name} rc {rc} want {want} ({time.time() - t:.0f} s)", flush=True)
    return rc == int(want)
jobs = [ln.strip() for ln in sys.stdin if ln.strip() and not ln.startswith("#")]
with ThreadPoolExecutor(n) as ex:
    res = list(ex.map(one, jobs))
print(f"{sum(res)} of {len(res)} as expected")
sys.exit(0 if all(res) else 1)
