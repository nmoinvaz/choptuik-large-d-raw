"""float norms of the second solution in the rho norm, and the point bounds that need no matrices (forecast only)"""
import sys
import numpy as np
from scipy.signal import fftconvolve
sys.path.insert(0, "/home/nathan/Source/choptuik-361nk/solver/inner_conv")
import conv
q, x = conv.load(sys.argv[1]); D, w = q.unpack(x); L = q.L; J = q.J
print("solution: M", q.M, "J", J, "L", L, "rho", q.rho, "omega", w, "Delta", 2 * np.pi / w, flush=True)
def norms(rho, Jt, Mt):
    Jt = min(Jt, J); Y = np.zeros((Jt + 1, 2 * Mt + 1), complex)
    l = min(Mt, L); Y[:, Mt - l:Mt + l + 1] = D[:Jt + 1, L - l:L + l + 1] * ((rho / q.rho) ** np.arange(Jt + 1))[:, None]
    n = lambda f: float(np.abs(f).sum())
    Y2 = fftconvolve(Y, Y)[:Jt + 1, Mt:3 * Mt + 1 + 0] if False else None
    return Y
def algebra(rho, Jt, Mt):
    Y = norms(rho, Jt, Mt); H = Mt
    def mul(a, b):
        r = fftconvolve(a, b)            # rows 0..2Jt, harmonics -2H..2H
        c = r[:Jt + 1, :]; k = (c.shape[1] - 1) // 2
        return c[:, k - H:k + H + 1] if k >= H else c
    Y2 = mul(Y, Y)
    cc = np.zeros_like(Y); cc[0, H] = 1
    for _ in range(60):
        P = mul(Y2, cc); G = np.zeros_like(cc)
        G[1:] = P[:-1] * (rho / np.arange(1, Jt + 1))[:, None] / 4; G[0, H] = 1
        d = np.abs(G - cc).sum(); cc = G
        if d < 1e-14: break
    mu = np.arange(-H, H + 1)
    W = mul(cc, Y); Z = np.zeros_like(W)
    jj = np.arange(1, Jt + 1)[:, None]
    Z[:-1] = W[1:] * 2 * jj / (2 * jj + 1j * mu[None] * w) / rho
    G = mul(cc, Z)
    n = lambda f: float(np.abs(f).sum())
    return n(Y), n(cc), n(W), n(G), float(np.abs(Y[-1]).sum()), float(np.abs(Y[:, :3]).sum() + np.abs(Y[:, -3:]).sum())
print("rho | |Y| |c| |cY| |cZ|")
for den in (36, 32, 30, 28, 27):
    rho = 1 / den; nY, nc, nW, nG, top, _ = algebra(rho, 90, 61)
    print(f"1/{den} {rho:.5f}  {nY:8.3f} {nc:9.4f} {nW:9.3f} {nG:9.3f}   last row of Y {top:.1e}", flush=True)
    for J_ in (60, 90, 120):
        hj = nc ** 2 / rho / (2 * J_ + 3) + rho / 2 * nY / (J_ + 3) * (nc * nW / rho + nG) / (2 * J_ + 5)
        print(f"     J {J_}: high-power bound {hj:.3f}")
    for M2 in (81, 101, 121, 141, 161):
        k = M2 // 2; a = (M2 + 2 - k) * w; g = 1 / (2 * a) + 1 / a ** 2
        hm = g * (nc ** 2 / rho + nc * nW * nY / 2 + rho * nY * nG / 2)
        print(f"     M2 {M2}: high-harmonic bound (k = M2/2) {hm:.3f}")
