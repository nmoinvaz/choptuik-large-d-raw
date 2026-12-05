#!/usr/bin/env python3
"""Run checks of the l = 1 stack, one BLAS thread per job, each with its mutation controls (a control must exit 1)."""
import concurrent.futures as cf
import os
import subprocess
import sys
import time

PY, CWD, OUT = sys.argv[1:4]
WORKERS = int(sys.argv[4])
LIMIT = 1200
ENV = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", VECLIB_MAXIMUM_THREADS="1", MKL_NUM_THREADS="1")
UNITS = [
    (["ell_fastm.py", "selftest"], ["nolam", "coef", "dcol"]),
    (["ell_orth.py", "selftest"], ["keepall", "cutplus", "lref"]),
    (["d18_secant.py", "selftest"], ["half", "norobust", "nosigncheck"]),
    (["i1101_weakdir.py", "order", "selftest"], ["kappa"]),
    (["ell_coll.py", "planted"], ["plain"]),
    (["ell_eig.py", "planted_ill"], ["nolift", "sizelift"]),
    (["ell_eig.py", "planted_hyb"], ["sizelift", "nolift"]),
    (["ell_eigs.py", "planted"], ["beyn"]),
    (["ell_eigs.py", "planted_ill"], []),
    (["ell_overlap.py", "planted", "--out", OUT + "/overlap_planted.jsonl"], []),
    (["ell_delta.py", "planted"], ["window"]),
    (["ell_delta.py", "fold", "--planted"], ["sigma"]),
    (["i1103_extrap.py", OUT + "/extrap.json", "--planted"], ["noRK"]),
    (["i1103_twovar.py", OUT + "/twovar.json"], ["zeroB"]),
]
# ell_coll planted (no mutation) and the other baselines done in the first run are not repeated
SKIP_BASE = {("ell_coll.py", "planted"), ("ell_eig.py", "planted_ill")}


def run(cmd, want):
    t = time.time()
    try:
        p = subprocess.run(["nice", "-n", "10", PY, *cmd], cwd=CWD, capture_output=True, text=True, timeout=LIMIT, env=ENV)
        rc = p.returncode
        so = p.stdout.strip().splitlines()
        se = p.stderr.strip().splitlines()
        tail = (so or se or [""])[-1]
        if want == 1 and rc not in (0, 1):
            tail = "CRASH " + tail
        if want == 1 and se and se[-1].startswith("Traceback") is False and any(s.startswith("Traceback") for s in se):
            tail = "TRACEBACK " + tail
    except subprocess.TimeoutExpired:
        rc, tail = "timeout", f"over {LIMIT} s"
    ok = (rc == 0) if want == 0 else (rc == 1) and not tail.startswith(("CRASH", "TRACEBACK"))
    cmd_s = " ".join(c.replace(OUT, "OUT") for c in cmd)
    return f"{'ok  ' if ok else 'BAD '} want exit {want} got {rc}  {time.time() - t:6.1f} s  {cmd_s[:70]:70s}  {tail[:110]}"


jobs = []
for cmd, muts in UNITS:
    if tuple(cmd[:2]) not in SKIP_BASE:
        jobs.append((cmd, 0))
    for m in muts:
        jobs.append((cmd + [f"--mutate={m}"], 1))
with cf.ThreadPoolExecutor(WORKERS) as ex:
    futs = [ex.submit(run, *j) for j in jobs]
    for f in cf.as_completed(futs):
        print(f.result(), flush=True)
