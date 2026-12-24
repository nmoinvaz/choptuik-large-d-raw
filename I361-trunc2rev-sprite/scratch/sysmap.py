import math, numpy as np
class Sys:
    """D = inf M-system of A_all_truncation.md section 2 (M None: the full map): arrays a[j, mu + H], coefficients scaled by rho^j, n powers."""
    def __init__(s, n, H, M=None, rho=41/1024, w=1.0):
        s.n, s.H, s.M, s.rho, s.w = n, H, M, rho, w; s.L1 = None if M is None else M + 1; s.mu = np.arange(-H, H + 1); s.j = np.arange(n)[:, None]
    def cut(s, a, L=None):
        L = s.L1 if L is None else L
        return a if L is None else a * (np.abs(s.mu) <= L)[None]
    def hc(s, a, b): return np.convolve(a, b)[s.H:3 * s.H + 1]
    def mul(s, a, b, L=None):
        out = np.zeros_like(a)
        for k in range(s.n):
            for l in range(k + 1):
                if a[l].any() and b[k - l].any(): out[k] += s.hc(a[l], b[k - l])
        return s.cut(out, L)
    def E(s, Y, L=None): return 0.5 * s.mul(Y, Y, L)
    def solve_c(s, E):
        c = np.zeros_like(E); c[0, s.H] = 1
        for k in range(1, s.n):
            acc = np.zeros(2 * s.H + 1, complex)
            for l in range(k):
                if c[l].any() and E[k - 1 - l].any(): acc += s.hc(c[l], E[k - 1 - l])
            c[k] = s.cut(acc[None])[0] * s.rho / (2 * k)
        return c
    def Bop(s, W):
        Z = np.zeros_like(W); j = np.arange(s.n - 1)[:, None]; Z[:-1] = 2 * (j + 1) / (s.rho * (2 * j + 2 + 1j * s.mu[None] * s.w)) * W[1:]; return Z
    def Aop(s, f): return f / (2 * s.j + 1 + 1j * s.mu[None] * s.w)
    def fields(s, Y):
        E = s.E(Y); c = s.solve_c(E); W = s.mul(c, Y); Z = s.Bop(W); Phi = s.mul(c, Z); return dict(E=E, c=c, W=W, Z=Z, Phi=Phi)
    def tangent(s, Y, e, f=None):
        f = f or s.fields(Y); dE = s.mul(Y, e); dc = np.zeros_like(Y)
        for k in range(1, s.n):
            acc = np.zeros(2 * s.H + 1, complex)
            for l in range(k):
                if l and dc[l].any() and f["E"][k - 1 - l].any(): acc += s.hc(dc[l], f["E"][k - 1 - l])
                if f["c"][l].any() and dE[k - 1 - l].any(): acc += s.hc(f["c"][l], dE[k - 1 - l])
            dc[k] = s.cut(acc[None])[0] * s.rho / (2 * k)
        dW = s.cut(s.mul(dc, Y, 10 ** 9) + s.mul(f["c"], e, 10 ** 9)); dZ = s.Bop(dW)
        dPhi = s.cut(s.mul(dc, f["Z"], 10 ** 9) + s.mul(f["c"], dZ, 10 ** 9)); return s.Aop(dPhi), dc
def n0(a): return float(np.abs(a).sum())
def wn(a, sg, H): return float((np.abs(a) * np.exp(sg * np.abs(np.arange(-H, H + 1)))[None]).sum())
def psin(a, sg, H, M): mu = np.abs(np.arange(-H, H + 1)); return float((np.abs(a) * np.exp(sg * np.maximum(M + 1, 2 * M + 2 - mu))[None]).sum())
def intn(a, sg, H, wt=None):
    """<f>_sigma = sum_k ||f_k||/(k+1)"""
    w = np.exp(sg * np.abs(np.arange(-H, H + 1)))[None] if wt is None else wt
    return float(((np.abs(a) * w).sum(1) / (np.arange(a.shape[0]) + 1)).sum())
def theta(y, e1, rho, mode="note"):
    if rho * e1 / 2 > 300: return math.inf, math.inf, math.inf, math.inf
    C = math.exp(rho * e1 / 2); ac = rho * C * e1; aW = ac * y + C * y; return ((ac * C * y + C * aW) / rho + C * C * y / rho), C, ac, aW
