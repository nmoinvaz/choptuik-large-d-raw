import os, sys, time
sys.path.insert(0, os.path.expanduser("~/Source/choptuik-1236/hp"))
import numpy as np
from multidouble import dd_add, dd_norm, dd_matvec
import complexd_check as cc
import complexd as cd
W = os.path.expanduser("~/Source/i1236-dh370-work/s7")
M = 32
s, zh, zl = cc.fixture(M, W)
d = np.load(f"{W}/complexd_cstate_M32_eta0.01.npz")
lh, ll = cd.lift(s, zh, zl)
states = [(0.0, lh, ll), (0.01, d["zh"], d["zl"])]


def rot_res(h, l):
    """i times a residual vector: K+1 blocks of 8M [4M re | 4M im], then the two phase rows (re, im)"""
    h, l = np.array(h, float), np.array(l, float)
    oh, ol = h.copy(), l.copy()
    n = len(h) - 2
    for a in range(0, n, 8 * M):
        b = a + 4 * M
        oh[a:b], oh[b:b + 4 * M] = -h[b:b + 4 * M], h[a:b]
        ol[a:b], ol[b:b + 4 * M] = -l[b:b + 4 * M], l[a:b]
    oh[n], oh[n + 1] = -h[n + 1], h[n]
    ol[n], ol[n + 1] = -l[n + 1], l[n]
    return oh, ol


def relb(ah, al, bh, bl, sl):
    dh, dl = dd_add(ah[sl], al[sl], -bh[sl], -bl[sl])
    nb = float(dd_norm(bh[sl], bl[sl]))
    return float(dd_norm(dh, dl)) / nb if nb > 0 else float(dd_norm(dh, dl))


rhs = {}
for eta, ch, cl in states:
    Hr, Lr = s.residual_jet_c([np.asarray(ch)], [np.asarray(cl)], 2, eta, 0.0, 0, 0)
    Hi, Li = s.residual_jet_c([np.asarray(ch)], [np.asarray(cl)], 2, eta, 0.0, 1, 0)
    fr = (np.asarray(Hr[1]), np.asarray(Lr[1]))
    fi = (np.asarray(Hi[1]), np.asarray(Li[1]))
    rh, rl = rot_res(*fr)
    n = len(rh) - 2
    blocks = [slice(a, a + 8 * M) for a in range(0, n, 8 * M)] + [slice(n, n + 2)]
    per = [relb(fi[0], fi[1], rh, rl, sl) for sl in blocks]
    print(f"eta {eta}: |dF/dD| {float(dd_norm(*fr)):.3e}; i dF/dD vs dF/d(iD): whole {relb(fi[0], fi[1], rh, rl, slice(None)):.3e}; per block (centre, nodes.., right+, tail): "
          + " ".join(f"{x:.1e}" for x in per), flush=True)
    rhs[eta] = (fr, fi)

for eta, ch, cl in states:
    t0 = time.time()
    ch, cl = np.asarray(ch), np.asarray(cl)
    s.factor_c(ch, cl, eta, 0.0)
    out = s.jacobian_c(ch, cl, eta, 0.0)
    Jh, Jl = np.asarray(out[0]), np.asarray(out[1])
    nrm = float(np.abs(Jh).sum(axis=1).max())
    for name, (fr, fi) in (("re", rhs[eta][0:1][0:1] and (rhs[eta][0], None)), ("im", (rhs[eta][1], None))):
        pass
    for name, f in (("re-direction", rhs[eta][0]), ("im-direction", rhs[eta][1])):
        bh, bl = -f[0], -f[1]
        xh, xl = s.lu_solve(bh, bl)
        xh, xl = np.asarray(xh), np.asarray(xl)
        best = None
        for orient, (Ah, Al) in (("J", (Jh, Jl)), ("J^T", (Jh.T.copy(), Jl.T.copy()))):
            yh, yl = dd_matvec(Ah, Al, xh, xl)
            dh, dl = dd_add(yh, yl, -bh, -bl)
            r = float(np.abs(dh).max())
            if best is None or r < best[0]:
                best = (r, orient, Ah)
        r, orient, Ah = best
        be = r / (float(np.abs(Ah).sum(axis=1).max()) * float(np.abs(xh).max()) + float(np.abs(bh).max()))
        print(f"eta {eta} {name}: backward error |Jx-b|/(|J||x|+|b|) {be:.3e} (orientation {orient}), |x| {float(np.abs(xh).max()):.3e}, |b| {float(np.abs(bh).max()):.3e}, {time.time() - t0:.0f} s", flush=True)
