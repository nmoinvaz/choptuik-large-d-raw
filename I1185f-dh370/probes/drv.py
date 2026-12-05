import os, runpy, sys, numpy as np
sys.path.insert(0, os.getcwd())
f = float(sys.argv[1]); script, raw = sys.argv[2:4]
pf = np.polyfit
if f != 1.0:
    np.polyfit = lambda *a, **k: tuple(c * f for c in pf(*a, **k))
sys.argv = [script, raw]
runpy.run_path(script, run_name="__main__")
