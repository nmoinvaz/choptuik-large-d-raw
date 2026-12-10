"""Run a check script with a given hpkernel/driver.py in place of the installed one (the installed package's compiled
kernel, _hpkernel, stays): python3 run_with_driver.py DRIVER.py SCRIPT.py [args...], from the script's directory."""
import importlib.util
import os
import runpy
import sys

drv_path, script = sys.argv[1], sys.argv[2]
import hpkernel  # noqa: E402,F401  (the installed package and its kernel)

spec = importlib.util.spec_from_file_location("hpkernel.driver", drv_path)
drv = importlib.util.module_from_spec(spec)
sys.modules["hpkernel.driver"] = drv
spec.loader.exec_module(drv)
hpkernel.driver = drv
print(f"run_with_driver: hpkernel.driver from {os.path.abspath(drv_path)}, kernel {hpkernel.__file__}", flush=True)
sys.argv = [script] + sys.argv[3:]
sys.path[0] = os.getcwd()  # this file's folder out, the run's folder in, as for python3 SCRIPT.py
sys.path.insert(0, os.path.dirname(os.path.abspath(script)))
runpy.run_path(script, run_name="__main__")
