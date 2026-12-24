import sys, math, numpy as np
sys.path.insert(0, '/home/sprite/out361trunc2rev/scratch')
from sysmap import *
TAUS = (0.05, 0.1, 0.15, 0.2, 0.25, 0.35, 0.5, 0.7, 1.0, 1.5, 2.0, 3.0, 4.0, 6.0); SIG = [0.05 * i for i in range(1, 13)]
def case(M, rho, w, amp, mY, j0=0, m=None, n=6, decay=0.5, phase=0.3):
    """Y: harmonics +-mY at power 0..n-1, amplitude amp decaying in power; e: unit column at power j0, harmonic m (default M)"""
    m = M if m is None else m; H = max(3 * M + 8, 2 * mY + M + 6)
    Y = np.zeros((n, 2 * H + 1), complex)
    for j in range(n): v = amp * decay ** j * np.exp(1j * phase * j); Y[j, H + mY] = v; Y[j, H - mY] = np.conj(v)
    full = Sys(n, H, None, rho, w); sy = Sys(n, H, M, rho, w); e = np.zeros_like(Y); e[j0, H + m] = 1
    Kf, _ = full.tangent(Y, e); Km, _ = sy.tangent(Y, e); act = n0(Km - Kf)
    bs = bu = math.inf; arg_u = None
    for sg in SIG:
        y = wn(Y, sg, H); y1 = intn(Y, sg, H); e1 = intn(full.E(Y), sg, H); f = math.exp(-sg * (M + 1 - m))
        for tau in TAUS:
            bs = min(bs, f * theta(y + tau, e1 + y1 * tau + tau * tau / 2, rho)[0] / tau)
            v = f * theta(y, e1, rho)[0] / tau
            if v < bu: bu, arg_u = v, (sg, tau)
    return act, bs, bu, arg_u
best = (0, None)
for M in (1, 3):
  for rho in (0.04, 0.1, 0.3, 0.6, 0.9):
    for mY in (1, 3):
      for amp in (0.3, 1, 3, 10, 30):
        for w in (0.5, 2.0):
          a, bs, bu, au = case(M, rho, w, amp, mY)
          if a / bu > best[0]: best = (a / bu, (M, rho, mY, amp, w), a, bs, bu, au)
          if a > bs: print('SHIFTED VIOLATED', M, rho, mY, amp, w, a, bs)
print('best unshifted ratio', best)
