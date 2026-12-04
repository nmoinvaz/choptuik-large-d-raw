import json, os, sys, numpy as np
sys.path.insert(0, os.path.expanduser("~/Source/choptuik-1158pl/solver/proof"))
import la
from flint import arb
d = json.load(open(sys.argv[1])); M = d["M"]
D = np.array([[float(arb(x).mid()) for x in r] for r in d["history"][-1]["Dg"]])
o, H = [0, 1], list(range(2, M + 1))
DHH, DHo, DoH, Doo = D[np.ix_(H, H)], D[np.ix_(H, o)], D[np.ix_(o, H)], D[np.ix_(o, o)]
S = la.inv(la.inv(D)[np.ix_(o, o)])
T = np.block([[S, DoH], [np.zeros((M - 1, 2)), DHH]])
sv = lambda A: np.linalg.svd(A, compute_uv=False)[0]
ex = lambda A: sv(A) * sv(la.inv(A))
print(f"numpy cond D {np.linalg.cond(D):.3e} exact {ex(D):.6e}; numpy cond T {np.linalg.cond(T):.3e} exact {ex(T):.6e}")
