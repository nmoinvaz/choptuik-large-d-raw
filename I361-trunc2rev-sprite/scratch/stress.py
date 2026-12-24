import sys, math, numpy as np
sys.path.insert(0, '/home/sprite/w361trunc2rev/solver/inner_conv')
sys.argv = [sys.argv[0]]
import trunc_review2_check as R
rng = np.random.default_rng(99); worst = dict(dc0=0, dcs=0, ac=0, aW=0, th=0, col=0); arg = {}
for it in range(1500):
    n = int(rng.choice([4, 6, 8])); M = int(rng.choice([1, 3, 5])); My = int(rng.choice([1, 3, 5, 7])); rho = float(rng.choice([0.04, 0.2, 0.5, 0.9, 0.99])); amp = float(rng.choice([0.2, 0.7, 1.5, 3])); w = float(rng.uniform(0.2, 4)); sg = float(rng.choice([0.0, 0.1, 0.3, 0.6]))
    Y, H = R.instance(rng, n, M, My, rho, amp, decay=float(rng.choice([0.3, 0.6, 1.0])))
    H2 = H + 2 * M + 12; Y = R.pad(Y, H2); H = H2
    sF, sM, fF, fM, y, e1 = R.pieces(Y, H, M, rho, w, sg)
    th, C, ac, aW = R.theta(y, e1, rho)
    if not math.isfinite(th): continue
    for k, num, den in (('ac', R.psin(fF['c'] - fM['c'], sg, H, M), ac), ('aW', R.psin(fF['W'] - fM['W'], sg, H, M), aW), ('th', R.psin(fF['Phi'] - fM['Phi'], sg, H, M), th)):
        if num / den > worst[k]: worst[k] = num / den; arg[k] = (n, M, My, rho, amp, w, sg)
    # D'
    e10 = R.intn(sF.E(Y), 0.0, H); C0 = math.exp(rho * e10 / 2); y0 = R.n0(Y); D0 = rho / 2 * C0 * y0; e1s = R.intn(sF.E(Y), sg, H); Cs = math.exp(rho * e1s / 2) if rho * e1s / 2 < 600 else math.inf; Ds = rho / 2 * Cs * R.wn(Y, sg, H)
    m1 = int(rng.choice([M + 2, M + 4, 2 * M + 3])); j0 = int(rng.integers(0, 3)); e = np.zeros_like(Y); e[j0, H + m1] = 1.0
    if m1 + 2 * M + 4 < H or True:
        K, dc = sM.tangent(Y, e, fM)
        if D0 > 0:
            r0 = R.n0(dc) / D0
            if r0 > worst['dc0']: worst['dc0'] = r0; arg['dc0'] = (n, M, My, rho, amp, w, j0, m1)
        if math.isfinite(Ds):
            rs = float((np.abs(dc) * np.exp(sg * np.abs(np.arange(-H, H + 1) - m1))[None]).sum()) / Ds
            if rs > worst['dcs']: worst['dcs'] = rs; arg['dcs'] = (n, M, My, rho, amp, w, sg, j0, m1)
print(worst); print(arg)
