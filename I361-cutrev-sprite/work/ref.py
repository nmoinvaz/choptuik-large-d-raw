"""scratch: my own M-system at D = infinity (own code, plain convolutions), to explore the propagator."""
import numpy as np

class Ref:
    def __init__(s, n, M, rho, w):
        s.n, s.M, s.rho, s.w, s.H = n, M, rho, w, M + 1; s.mu = np.arange(-s.H, s.H + 1); s.j = np.arange(n)[:, None]
    def pi(s, a): return a * (np.abs(s.mu) <= s.M + 1)[None]
    def hc(s, a, b): return np.convolve(a, b)[s.H:3 * s.H + 1]
    def mul(s, a, b):
        out = np.zeros((s.n, 2 * s.H + 1), complex)
        for k in range(s.n):
            for l in range(k + 1):
                if a[l].any() and b[k - l].any(): out[k] += s.hc(a[l], b[k - l])
        return s.pi(out)
    def E(s, Y): return 0.5 * s.mul(Y, Y)
    def c(s, E):
        c = np.zeros_like(E); c[0, s.H] = 1
        for k in range(1, s.n):
            acc = np.zeros(2 * s.H + 1, complex)
            for l in range(k): acc += s.hc(c[l], E[k - 1 - l])
            c[k] = s.pi(acc[None])[0] * s.rho / (2 * k)
        return c
    def dc(s, E, c, dE):
        d = np.zeros_like(E)
        for k in range(1, s.n):
            acc = np.zeros(2 * s.H + 1, complex)
            for l in range(k): acc += s.hc(d[l], E[k - 1 - l]) + s.hc(c[l], dE[k - 1 - l])
            d[k] = s.pi(acc[None])[0] * s.rho / (2 * k)
        return d

def ratio(R, Y):
    E = R.E(Y); c = R.c(E); nc = np.abs(c).sum(); nY = np.abs(Y).sum(); nE = np.abs(E).sum(); best = 0; arg = None
    for l in range(R.n - 1):
        for nu in range(-R.M - 1, R.M + 2, 2):
            if abs(nu) > R.M + 1: continue
            d = np.zeros_like(E); d[l, nu + R.H] = 1
            dc = R.dc(E, c, d); W = R.mul(dc, Y); r = np.abs(W).sum() / (R.rho / 2) / (nc * nY)
            if r > best: best, arg = r, (l, nu)
    return best, arg, nc, nY, nE
