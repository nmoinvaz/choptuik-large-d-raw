"""B_h columns: complex-step images of the horizon series (K = 60) at node K-1 for low-harmonic (m_h, a_h) columns.
Usage: hor_jac.py STATE_REL OUT_PREFIX [--kh=23]"""
import sys, time
import numpy as np
sys.path.insert(0, "/home/sprite/out1217")
import lib1217 as L
RAW = "/home/sprite/raw1217/"
rel, outp = sys.argv[1], sys.argv[2]
kh = int(next((a.split("=")[1] for a in sys.argv if a.startswith("--kh=")), "23"))
KS = 60
S = L.load(RAW + rel)
M = S["M"]; mh, ah = L.horizon_unknowns(S)
u = 1.0 - S["nodes"][-1]
V, labels = L.basis_vectors(M, kh, kh + 1)       # same layout: first M rows odd (m_h), last M rows even (a_h)
V = V / np.linalg.norm(V, axis=0)
d = V.shape[1]
Dop = L._dop(2 * M)
eps = 1e-30
imgs = np.zeros((d, 4, 2 * M))
t0 = time.time()
for j in range(d):
    m_c = L.odd(mh) + 1j * eps * L.odd(V[:M, j])
    a_c = L.even(ah) + 1j * eps * L.even(V[M:, j])
    P, Mm, A, C = L.ssh_series(m_c, a_c, S["omega"], S["n"], KS, Dop)
    for f, F in enumerate((P, Mm, A, C)):
        imgs[j, f] = sum(F[k] * u ** k for k in range(KS + 1)).imag / eps
    if j % 10 == 0:
        print(f"col {j}/{d} ({time.time()-t0:.0f} s)", flush=True)
np.savez(outp + ".npz", B=imgs, V=V, labels=np.array([f"{a}_{b}_{c}" for a, b, c in labels]))
print("done", imgs.shape, f"max |B v| {np.abs(imgs).max():.3e}")
