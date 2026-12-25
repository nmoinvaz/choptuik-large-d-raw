"""fs.py ...: run solver/inner_conv/field_start.py with a numpy-only state loader in place of octo_corrector (no kernel)"""
import json, runpy, sys, types
import numpy as np
def load_o(path):
    d = np.load(path); return [np.asarray(d[k]) for k in ("zh", "zl", "z2", "z3", "z4", "z5", "z6", "z7") if k in d], json.loads(str(d["meta"]))
sys.modules["octo_corrector"] = types.SimpleNamespace(load_o=load_o)
runpy.run_path("field_start.py", run_name="__main__")
