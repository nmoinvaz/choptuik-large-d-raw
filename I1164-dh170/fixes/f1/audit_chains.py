"""runs the 24 commands of la_chain_hashes' chains through pow_audit, each chain in its own scratch copy of solver/"""
import os, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.expanduser("~/Source/choptuik-1164/solver/proof"))
from la_chain_hashes import CHAINS
SP = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.expanduser("~/Source/choptuik-1164/solver")
PY = os.path.expanduser("~/Source/choptuik-large-d/.venv/bin/python")
def run(ch):
    w = f"{SP}/chains/{ch}"; shutil.rmtree(w, ignore_errors=True); os.makedirs(w)
    shutil.copytree(SRC, w + "/solver", ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    env = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", PYTHONHASHSEED="0", DETLA_LA="flint")
    for n, cmd in CHAINS[ch]:
        a = cmd.split()
        r = subprocess.run(["nice", "-n", "10", PY, f"{SP}/pow_audit.py", f"{SP}/audit_{ch}.{n}.json"] + a, cwd=w + "/solver/proof", env=env, capture_output=True, text=True)
        print(ch, n, cmd, "rc", r.returncode, flush=True)
with ThreadPoolExecutor(7) as ex:
    list(ex.map(run, "ABCDEFG"))
print("DONE")
