import os, sys, numpy as np
src = open(os.path.expanduser("~/w361chainrev/solver/inner_conv/chain_review_check.py")).read()
sys.argv = ["x", os.path.expanduser("~/out361chainrev/run/c5.json"), "1/36", "125", "5", "5", "--Jc=175", "--Mc=5", "--dN=160", "--d1=70", "--only=X"]
ns = {"__name__": "chk", "__file__": "x"}
try: exec(compile(src, "chk", "exec"), ns)
except SystemExit: pass
mt = ns["mt"]
for k, f in mt.f.items():
    a = np.abs(f); a = a[a > 0]; print(k, f.shape, "min nonzero", a.min(), "zeros", int((np.abs(f) == 0).sum()), "of", f.size)
V = np.abs(mt.V); print("V min nonzero", V[V > 0].min(), "zero entries", int((V == 0).sum()), "of", V.size)
