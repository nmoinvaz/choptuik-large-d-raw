import sys, os
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import numpy as np
from form_s import scale_s
from octo_corrector import load_o
def y(p):
    z, m = load_o(p)
    z = sum(np.asarray(q) for q in z[::-1]); M, K = int(m["M"]), len(m["nodes"])
    return scale_s(z, float(m["D"]), M, K), m, M, K
a, ma, M, K = y(sys.argv[1]); b, mb, _, Kb = y(sys.argv[2])
print("nodes", ma["nodes"], "against", mb["nodes"])
def blocks(v, M, nodes):
    out = {"p1": v[:M], "c0": v[M:2*M]}
    for i, x in enumerate(nodes):
        at = 2*M + 3*M*i
        for j, n in enumerate(("p", "m", "c")):
            out[f"{n}@{x:g}"] = v[at+M*j:at+M*(j+1)]
    at = 2*M + 3*M*len(nodes)
    out["mh"] = v[at:at+M]
    return out
A, B = blocks(a, M, ma["nodes"]), blocks(b, M, mb["nodes"])
for k in A:
    if k in B:
        print(f"{k:8s} max|diff| {np.abs(A[k]-B[k]).max():.2e} of {np.abs(B[k]).max():.2e}")
print(f"Delta {a[-1]-b[-1]:+.2e}")
th = np.pi*np.arange(M)/M
h = lambda v, n: 2/M*complex(v[:M]@np.cos(n*th), v[:M]@np.sin(n*th))
print("p1 harmonic |diff|/|truth|:", " ".join(f"{n}: {abs(h(a,n)-h(b,n))/abs(h(b,n)):.1e}" for n in range(1,16,2)))
