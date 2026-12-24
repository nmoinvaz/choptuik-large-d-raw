import os, sys, numpy as np
src = open(os.path.expanduser("~/w361chainrev/solver/inner_conv/chain_review_check.py")).read()
sys.argv = ["chain_review_check.py", os.path.expanduser("~/out361chainrev/run/" + sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5]] + sys.argv[6:] + ["--only=X"]
ns = {"__name__": "chk", "__file__": os.path.expanduser("~/w361chainrev/solver/inner_conv/chain_review_check.py")}
try: exec(compile(src, "chk", "exec"), ns)
except SystemExit: pass
mt, P, chain, wt_real, jj, mc_ = ns["mt"], ns["P"], ns["chain"], ns["wt_real"], ns["jj"], ns["mc_"]
allc = [(int(a), int(b)) for a, b in zip(jj, mc_)] + [None]
g4 = P.g4; first = g4(len(mt.o) + mt.N1 + 2) * 12; g1 = g4(len(mt.v) + mt.N1 + 6)
for t in (1.0, 0.5, 0.3, 0.2, 0.1, 0.05, 0.02, 0.01, 0.005, 0.002, 0.001):
    T = chain(wt_real, allc, t); gam = first + 1.01 * g1 / t
    print(f"t {t:6.3f}: gamma {gam:.3e}, max column of gamma*chain {gam * T.max():.4e}, w column {gam * T[-1]:.3e}")
