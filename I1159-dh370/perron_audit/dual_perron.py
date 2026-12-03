import sys, os, runpy, json, atexit, importlib.util
import numpy as np
work, log, oldfile = sys.argv[1:4]
script, rest = sys.argv[4], sys.argv[5:]
os.chdir(work); sys.path.insert(0, work); sys.argv = [script] + rest
import la
spec = importlib.util.spec_from_file_location("detla_old", oldfile)
old = importlib.util.module_from_spec(spec); spec.loader.exec_module(old)
orig = la.perron_vector
st = dict(script=script, args=rest, calls=0, bit_identical=0, differ=0, old_raised=0, max_entry=0.0, min_entry=1e300, min_component=1.0, worst_diff=0.0, examples=[])
def dual(a):
    new = orig(a)
    a = np.asarray(a); st["calls"] += 1
    st["max_entry"] = max(st["max_entry"], float(a.max())); st["min_entry"] = min(st["min_entry"], float(a.min())); st["min_component"] = min(st["min_component"], float(new.min()))
    try:
        o = old.perron_mid(a)[1]
    except ValueError as e:
        st["old_raised"] += 1; return new
    d = float(abs(o - new).max())
    if d == 0.0: st["bit_identical"] += 1
    else:
        st["differ"] += 1; st["worst_diff"] = max(st["worst_diff"], d)
        if len(st["examples"]) < 5: st["examples"].append(dict(max_entry=float(a.max()), n=int(a.shape[0]), diff=d, rel=float((abs(o - new) / new).max())))
    return new
la.perron_vector = dual
def dump():
    json.dump(st, open(log, "w"), indent=1)
atexit.register(dump)
try:
    runpy.run_path(script, run_name="__main__")
except SystemExit as e:
    st["exit"] = e.code
