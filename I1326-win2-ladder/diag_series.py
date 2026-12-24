import sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import mpmath as mp
import numpy as np
from ladder_solve import setup
from octo_corrector import load_o
mp.mp.dps = 60
z8, meta = load_o(sys.argv[1])
z = [np.ascontiguousarray(np.array(q)) for q in z8[:4]]
def F(ks, kc):
    c = setup(dict(meta, kc=kc), meta["D_str"], 5, ks, 2, z[0])
    return c.F(z), c
base, c = F(400, 260)
M, K = c.M, c.K
for ks, kc in ((600, 260), (400, 400)):
    other = F(ks, kc)[0]
    d = sum(np.asarray(other[q]) - np.asarray(base[q]) for q in range(4))
    blocks = [d[:2*M]] + [d[2*M+3*M*i:2*M+3*M*(i+1)] for i in range(K)] + [d[2*M+3*M*K:]]
    print(f"ks {ks} kc {kc} against ks 400 kc 260: max |diff F| by block", " ".join(f"{np.abs(b).max():.1e}" for b in blocks))
