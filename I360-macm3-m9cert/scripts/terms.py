import os, runpy, sys
sys.path.insert(0, ".")
import certify_M as CM
CM.NUM_N = int(os.environ["CERTIFY_M9_TERMS"])
runpy.run_path("m7_zero_mp.py", run_name="__main__")
