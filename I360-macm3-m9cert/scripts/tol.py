import os, runpy, sys
sys.path.insert(0, ".")
import certify_M as CM
CM.NUM_TOL = float(os.environ["CERTIFY_M9_TOL"])
runpy.run_path("m7_zero_mp.py", run_name="__main__")
