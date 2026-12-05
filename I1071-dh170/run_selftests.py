#!/usr/bin/env python3
"""Run the selftests of the scripts the stack brings in, each with its mutation controls (a control must exit 1)."""
import concurrent.futures as cf
import subprocess
import sys
import time

PY = sys.argv[1]
CWD = sys.argv[2]
LIMIT = 1200
UNITS = [
    ("d18_hybsign_prec", ["d18_hybsign_prec.py", "--selftest"], [["--mutate=class"]]),
    ("ell_b12rs", ["ell_b12rs.py", "selftest"], [["--mutate=nolam"], ["--mutate=harm"]]),
    ("ell_ddm", ["ell_ddm.py", "selftest"], [["--mutate=slices"], ["--mutate=ops"]]),
    ("ell_dd", ["ell_dd.py", "selftest"], [["--mutate=nopivot"]]),
    ("ell_fastdd", ["ell_fastdd.py", "selftest"], [["--mutate=nolam"], ["--mutate=jround"]]),
    ("ell_fastm", ["ell_fastm.py", "selftest"], [["--mutate=nolam"], ["--mutate=coef"], ["--mutate=dcol"]]),
    ("ell_orth", ["ell_orth.py", "selftest"], [["--mutate=keepall"], ["--mutate=cutplus"], ["--mutate=lref"]]),
    ("d18_secant", ["d18_secant.py", "selftest"], [["--mutate=half"], ["--mutate=norobust"], ["--mutate=nosigncheck"]]),
    ("i1101_weakdir", ["i1101_weakdir.py", "order", "selftest"], [["--mutate=kappa"]]),
]


def run(name, cmd, want):
    t = time.time()
    try:
        p = subprocess.run(["nice", "-n", "10", PY, *cmd], cwd=CWD, capture_output=True, text=True, timeout=LIMIT)
        rc, tail = p.returncode, (p.stdout + p.stderr).strip().splitlines()[-1:] or [""]
    except subprocess.TimeoutExpired:
        rc, tail = "timeout", [f"over {LIMIT} s"]
    ok = (rc == 0) if want == 0 else (rc == 1)
    return f"{'ok  ' if ok else 'BAD '} {name:18s} {' '.join(cmd[1:]):38s} want exit {want} got {rc}  {time.time() - t:6.1f} s  {tail[0][:110]}"


jobs = []
for name, cmd, muts in UNITS:
    jobs.append((name, cmd, 0))
    for m in muts:
        jobs.append((name, cmd + m, 1))
with cf.ThreadPoolExecutor(3) as ex:
    for line in ex.map(lambda j: run(*j), jobs):
        print(line, flush=True)
