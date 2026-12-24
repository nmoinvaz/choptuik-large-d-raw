import sys
import numpy as np
import scipy.linalg as sl
sys.path.insert(0, "C:/Users/nathan/Source/choptuik-361ms2/solver/inner_conv")
J, M = int(sys.argv[2]), int(sys.argv[3])
sys.argv = [sys.argv[0]]
import mode_second as ms

centre = sys.argv_c if False else None
import os
path = os.environ["CENTRE"]
F = ms.fld(path)
om, rho = F["om"], F["rho"]


def block(F):
    Lam = ms.lam_nu(F, J, 2 * M + 4)
    L = ms.hill(Lam, om, J, M)[0]
    return ms.scaling(L, J, M, rho)[0]


Ls = block(F)
print("n", len(Ls), "|Ls|_2", np.linalg.norm(Ls, 2), "|Ls|_1", np.linalg.norm(Ls, 1))
w, vl, vr = sl.eig(Ls, left=True, right=True)
sel = []
for z in (0, 1, 2, 2.21 + 1.18j):
    i = np.argmin(np.abs(w - z))
    l, r = vl[:, i], vr[:, i]
    d = abs(l.conj() @ r)
    cond = np.linalg.norm(l) * np.linalg.norm(r) / d
    best = np.abs(l * r).sum() / d
    res = np.linalg.norm(Ls @ r - w[i] * r) / np.linalg.norm(r)
    absres = abs(l.conj()) @ (np.abs(Ls) @ np.abs(r)) / d
    sel.append(i)
    print(f"z={z}: lambda={w[i]:.10f} err={abs(w[i] - z):.2e} cond={cond:.2e} best-diagonal cond={best:.2e} residual={res:.1e} |l|^T|A||r|/|l r|={absres:.2e}")
# balanced matrix
B, (sc, perm) = sl.matrix_balance(Ls, separate=True)
wb = np.linalg.eigvals(B)
print("eigvals of balanced copy:", [f"{abs(wb[np.argmin(np.abs(wb - z))] - z):.2e}" for z in (0, 1, 2)])
# sensitivity to the data: relative noise of 1e-16 on every field coefficient
rng = np.random.default_rng(5)
F2 = dict(F)
for k in ("Y", "c", "W", "Z", "G"):
    F2[k] = F[k] * (1 + 2.2e-16 * rng.standard_normal(F[k].shape))
w2 = np.linalg.eigvals(block(F2))
print("eigvals with fields perturbed by 2e-16 relative:", [f"{abs(w2[np.argmin(np.abs(w2 - z))] - w[i]):.2e}" for z, i in zip((0, 1, 2), sel)])
# the matrix itself perturbed
E = Ls * (1 + 2.2e-16 * rng.standard_normal(Ls.shape))
w3 = np.linalg.eigvals(E)
print("eigvals with entries perturbed by 2e-16 relative:", [f"{abs(w3[np.argmin(np.abs(w3 - z))] - w[i]):.2e}" for z, i in zip((0, 1, 2), sel)])
# fields by direct convolution instead of FFT
def mul2d(a, b):
    from scipy.signal import convolve
    return convolve(a, b, method="direct")[:ms.JF + 1, ms.MF:3 * ms.MF + 1]
ms.mul2 = mul2d
F3 = ms.fld(path)
for k in ("Y", "c", "W", "Z", "G"):
    print(f"field {k}: max abs difference FFT vs direct {np.abs(F3[k] - F[k]).max():.1e}, max relative where |x|>1e-12 {(np.abs(F3[k] - F[k]) / np.maximum(np.abs(F3[k]), 1e-12)).max():.1e}")
w4 = np.linalg.eigvals(block(F3))
print("errors of 0,1,2 with direct-convolution fields:", [f"{abs(w4[np.argmin(np.abs(w4 - z))] - z):.2e}" for z in (0, 1, 2)])
