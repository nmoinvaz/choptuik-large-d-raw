"""hpert.py STATE.npz: whether the horizon series converges for data with a planted harmonic in m_h. For hmob 8 and 4,
m_h gets 1e-8 cos(h theta); prints max |F(ks) - F(1200)| over the horizon block at ks 300, 500, 900."""
import sys
import numpy as np
import form_s as fs
from octo_corrector import load_o
from mpmath import mp

z, meta = load_o(sys.argv[1])
M, nodes = int(meta["M"]), list(meta["nodes"])
K = len(nodes)
with mp.workdps(60):
    D = mp.mpf(meta["D_str"])
mh = fs.groups_s(M, K)["mh"]
th = np.pi * np.arange(M) / M
for h in (13, 25, M - 7):
    zz = [np.array(q, copy=True) for q in z]
    zz[0][mh] += 1e-8 * np.cos(h * th)
    for hmob in (8.0, 4.0):
        F = {}
        for ks in (300, 500, 900, 1200):
            s = fs.make_solver_s(D, M, nodes, segs=meta["segs"], mob=hmob, kt=int(meta["kt"]), kc=int(meta["kc"]), ks=ks,
                                 threads=5, kfreeze=int(meta["kfreeze"]))
            v = s.residual_s(zz)
            F[ks] = (np.asarray(v[0]) + np.asarray(v[1]))[3 * M * K:-1]
        print(f"harmonic {h}, hmob {hmob:g}: horizon max |F| {np.abs(F[1200]).max():.2e}; |F(ks) - F(1200)| "
              + " ".join(f"{ks}:{np.abs(F[ks] - F[1200]).max():.1e}" for ks in (300, 500, 900)), flush=True)
