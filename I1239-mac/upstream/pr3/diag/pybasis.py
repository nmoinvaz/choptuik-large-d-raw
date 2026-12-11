"""newton_qd_check.py with weak_subspace_q and junk_subspace_q forced onto their Python iteration in both engines (the
basis before multisolver's subspace became their default): run through run_with_driver.py, from hp, with the check's
arguments."""
import os
import runpy
import sys

from hpkernel import driver as drv

drv._weak_rust = lambda *a, **k: None
print("pybasis: _weak_rust disabled, the directions come from the Python iteration in both engines", flush=True)
sys.argv = ["newton_qd_check.py"] + sys.argv[1:]
runpy.run_path(os.path.join(os.getcwd(), "newton_qd_check.py"), run_name="__main__")
