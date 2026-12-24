import sys, math, numpy as np
sys.path.insert(0, '/home/sprite/out361trunc2rev/scratch')
from sysmap import *
rng = np.random.default_rng(5)
def inst(n, M, My, rho, amp, decay):
    H = 2 * M + 6 + My; Y = np.zeros((n, 2 * H + 1), complex)
    for j in range(n):
        for m in range(1, My + 1, 2):
            v = amp * (rng.normal() + 1j * rng.normal()) * decay ** j / (1 + 0.3 * m); Y[j, H + m] = v; Y[j, H - m] = np.conj(v)
    return Y, H
worst_s = worst_u = 0; viol = 0; cnt = 0
for it in range(400):
    n = 8; M = int(rng.choice([1, 3, 5])); My = int(rng.choice([3, 5, 7])); rho = float(rng.choice([0.04, 0.1, 0.3])); amp = float(rng.choice([0.5, 1, 2, 4, 8])); w = float(rng.uniform(0.3, 4))
    Y, H = inst(n, M, My, rho, amp, 0.6); full = Sys(n, H + 2 * M + 8, None, rho, w); 
    # pad
    H2 = H + 2 * M + 8; Yp = np.zeros((n, 2 * H2 + 1), complex); Yp[:, H2 - H:H2 + H + 1] = Y
    sy = Sys(n, H2, M, rho, w); ff = full.fields(Yp); fm = sy.fields(Yp)
    j0 = int(rng.integers(0, 2)); m = int(rng.choice([x for x in range(1, M + 1, 2)]))
    e = np.zeros_like(Yp); e[j0, H2 + m] = 1
    Kf, _ = full.tangent(Yp, e, ff); Km, _ = sy.tangent(Yp, e, fm); act = n0(Km - Kf)
    bs = bu = math.inf
    for sg in (0.05, 0.1, 0.2, 0.3, 0.5):
        y = wn(Yp, sg, H2); y1 = intn(Yp, sg, H2); e1 = intn(full.E(Yp), sg, H2)
        for tau in (0.05, 0.1, 0.25, 0.5, 1, 2, 4, 8):
            f = math.exp(-sg * (M + 1 - m))
            bs = min(bs, f * theta(y + tau, e1 + y1 * tau + tau * tau / 2, rho)[0] / tau)
            bu = min(bu, f * theta(y, e1, rho)[0] / tau)
    cnt += 1; worst_s = max(worst_s, act / bs); worst_u = max(worst_u, act / bu)
    if act > bu: viol += 1
print('instances', cnt, 'worst actual/bound shifted', worst_s, 'unshifted', worst_u, 'unshifted violated in', viol)
