"""hist_runs.py OUTDIR: the five failing self-checks at the commit that added each, the last commit that changed it, and main; each output and exit
status to OUTDIR/<check>_<commit>.txt (below-normal priority). The commit trees are in scratchpad/hist/<commit>/ (git archive of hp and solver)."""
import os
import subprocess
import sys
import time

S = os.path.dirname(os.path.abspath(__file__))
HIST = os.path.join(S, "hist")
PY = "C:/Users/nathan/Source/venv-i1167fa/Scripts/python.exe"
RAW = "D:/choptuik-large-d-raw"
out = sys.argv[1]
os.makedirs(out, exist_ok=True)
MAIN = "D:/choptuik-i1167"
jobs = [
    ("l2_c2_checks", "solver/inner_pert", ["l2_c2.py", "--checks"], ["4a391a20", "3de4637e", "f2626f7d", "e75ba9fa", "main"]),
    ("second_order_fits_planted", "solver/inner_pert", ["second_order_fits.py", "--planted"], ["c8dba298", "00173bf9", "main"]),
    ("finiteD_ratios", "solver/eeg_profile", ["finiteD_ratios.py"], ["5931bee9", "main"]),
    ("fold_cancel_planted", "hp", ["fold_cancel.py", "planted", RAW], ["403d9dae", "e7cec5c2", "2380c015", "main"]),
    ("stall_margin_selftest", "hp", ["stall_margin.py", "--selftest"], ["e536666f", "main"]),
]
stub = ("import sys, runpy\nimport hpkernel.driver as d\nfrom multidouble import dd_add\n"
        "if not hasattr(d, 'zadd'): d.zadd = lambda s, zh, zl, dh, dl: dd_add(zh, zl, dh, dl)\n"
        "sys.argv = ['stall_margin.py', '--selftest']\nrunpy.run_path('stall_margin.py', run_name='__main__')\n")
env = dict(os.environ, PYTHONUTF8="1", OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", PYTHONUNBUFFERED="1")


def run(name, cwd, cmd, c):
    base = MAIN if c == "main" else os.path.join(HIST, c)
    t0 = time.time()
    args = [PY] + cmd
    if name == "stall_margin_selftest":
        args = [PY, "-c", stub]      # the first two commits import zadd from the wip/qd-horizon driver; e536666f's fallback is dd_add
        if c == "main":
            args = [PY] + cmd
    p = subprocess.run(args, cwd=os.path.join(base, cwd), env=env, capture_output=True, creationflags=0x00004000)
    with open(os.path.join(out, f"{name}_{c}.txt"), "wb") as fh:
        fh.write(p.stdout + p.stderr)
        fh.write(f"\nEXIT {p.returncode} after {time.time() - t0:.0f} s\n".encode())
    print(name, c, p.returncode, f"{time.time() - t0:.0f} s", flush=True)


import concurrent.futures as cf
with cf.ThreadPoolExecutor(3) as pool:
    fs = [pool.submit(run, n, w, cmd, c) for n, w, cmd, cs in jobs for c in cs]
    for f in fs:
        f.result()
# the first two stall_margin commits through the same stub
for c in ("42930597", "939c4876"):
    run("stall_margin_selftest", "hp", ["stall_margin.py", "--selftest"], c)
