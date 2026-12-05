#!/usr/bin/env python3
"""R7: designed tilt on the stored D 3.031 state.  python -I design_margin.py [--mutate chart|D|sign]"""
import sys, json, time, csv
sys.path.insert(0, '/home/sprite/out1216/scripts')
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from spectra import load

mut = sys.argv[sys.argv.index('--mutate') + 1] if '--mutate' in sys.argv else ''
STATE = '/home/sprite/raw1216/I1153-dh610/pilot/p5x_D3.0310_M320.npz'
meta, z = load(STATE); z = np.array(z, float)
M = meta['M']; D = meta['D']; Delta = float(z[-1]); n = D - 2.0 + (0.01 if mut == 'D' else 0.0); omega = 2*np.pi/Delta
nodes = meta['nodes']; ia, ib = nodes.index(0.01), nodes.index(0.02)
def node(i): return z[2*M + 4*M*i: 2*M + 4*M*(i+1)].reshape(4, M)
y0, y1 = node(ia), node(ib)
j = np.arange(M); th = np.pi*j/M
q = np.fft.fftfreq(M, d=1.0/M)
tw = np.exp(-1j*np.pi*j/M)
def op(factor, twist):
    I = np.eye(M)
    if twist: return np.real(np.diag(1/tw) @ np.fft.ifft(factor[:, None]*np.fft.fft(np.diag(tw) @ I, axis=0), axis=0))
    return np.real(np.fft.ifft(factor[:, None]*np.fft.fft(I, axis=0), axis=0))
Dodd = op(1j*(2*q+1), True)
fe = 1j*2*q; fe[np.abs(q) == M//2] = 0
Deven = op(fe, False)
# check the operators on analytic functions
assert np.abs(Dodd @ np.sin(th) - np.cos(th)).max() < 1e-11 and np.abs(Deven @ np.cos(2*th) + 2*np.sin(2*th)).max() < 1e-11
def integ(hp):
    G = np.fft.fft(hp); f = np.zeros(M, complex); nz = q != 0
    f[nz] = G[nz]/(1j*2*q[nz]); f[np.abs(q) == M//2] = 0
    return np.real(np.fft.ifft(f))
def beta(xi):
    s = (xi - 0.01)/0.01; return 16*s**2*(1-s)**2
def dbeta(xi):
    s = (xi - 0.01)/0.01; return (32/0.01)*s*(1-s)*(1-2*s)
def tilt_Akappa(A, kappa, iv):
    ph = np.exp(kappa*(np.cos(2*(th - th[iv])) - 1)); hp = A*(ph - ph.mean()); return hp, integ(hp)
def rhs_factory(h, hp, chart=True):
    def rhs(xi, y):
        p, m, a, c = y.reshape(4, M)
        b, db = beta(xi), dbeta(xi)
        x = xi + h*b; xx = 1 + h*db; xt = hp*b if chart else 0*hp
        G = (n-1)*c*(a*a-1); H = a*(p*p+m*m) + (n-1)*(a - a**3)
        pt, mt = Dodd @ p, Dodd @ m
        gp = x*(x - c - omega*xt); gm = x*(x + c - omega*xt)
        dp = xx*(-omega*x*pt + G*p - c*p + 0.5*n*c*(p+m))/gp
        dm = xx*(-omega*x*mt - G*m + c*m - 0.5*n*c*(p+m))/gm
        da = xx*H/(2*x); dc = xx*G/x
        return np.concatenate([dp, dm, da, dc])
    return rhs
XI = np.linspace(0.01, 0.02, 801)
def march(h, hp, chart=True):
    t0 = time.time()
    sol = solve_ivp(rhs_factory(h, hp, chart), (0.01, 0.02), y0.ravel(), method='DOP853', rtol=1e-10, atol=1e-12, t_eval=XI)
    return sol, time.time() - t0
def end_err(sol):
    if sol.y.shape[1] < len(XI) or not np.all(np.isfinite(sol.y)): return np.inf
    e = sol.y[:, -1].reshape(4, M) - y1
    return float(np.max(np.abs(e)/np.abs(y1).max(axis=1, keepdims=True)))
def margins(C, h, hp, newh=None, newhp=None):
    """margin of chart (newh, newhp) from the profile C[xi, theta] marched in chart (h, hp)"""
    X = XI[:, None] + h[None, :]*beta(XI)[:, None]
    Xn = XI[:, None] + newh[None, :]*beta(XI)[:, None]
    Cn = np.empty_like(Xn)
    for jj in range(M):
        cs = CubicSpline(X[:, jj], C[:, jj]); Cn[:, jj] = cs(np.clip(Xn[:, jj], X[0, jj], X[-1, jj]))
    mp = Cn - Xn + omega*newhp[None, :]*beta(XI)[:, None]
    mm = Cn + Xn - omega*newhp[None, :]*beta(XI)[:, None]
    xx = 1 + newh[None, :]*dbeta(XI)[:, None]
    return float(mp.min()), np.unravel_index(mp.argmin(), mp.shape), float(mm.min()), float(xx.min())
out = {}
last = [json.loads(l) for l in open('/home/sprite/raw1216/I1153-dh610/pilot/p5x_D3.0310_M320.jsonl')][-1]
print('logged final state: gap_min', last['gap_min'], 'margin_min', last['margin_min'], 'gap idx', last['gap_theta_index'], 'margin idx', last['margin_theta_index'])
# --- march in a valid chart: original form A 2.5e-3, kappa 5.5; scan the valley angle index
best = None
for iv in ([26] if len(sys.argv) < 2 or '--scan' not in sys.argv else range(14, 52, 4)):
    hp, h = tilt_Akappa(2.5e-3, 5.5, iv)
    if mut == 'sign': hp, h = -hp, -h
    sol, dt = march(h, hp, chart=(mut != 'chart'))
    e = end_err(sol)
    print(f'iv {iv}: march {dt:.0f} s, steps {sol.t.size}, end rel err {e:.2e}', flush=True)
    if np.isfinite(e) and (best is None or e < best[0]): best = (e, iv, h, hp, sol)
if best is None: print('no finite march'); sys.exit(1)
e, iv, h, hp, sol = best
C = sol.y.reshape(4, M, -1)[3].T          # c[xi, theta]
X = XI[:, None] + h[None, :]*beta(XI)[:, None]
gap = float((C - X).min()); print(f'R7a: end rel err {e:.2e} (rule <= 1e-5); R7b: marched min(c-x) {gap:.4e} vs logged final {last["gap_min"]:.4e}: rel {abs(gap/last["gap_min"]-1):.3f} (rule <= 0.05)')
m_orig = margins(C, h, hp, h, hp)
print('original chart: margin', m_orig[0], 'at (xi idx, theta idx)', m_orig[1], ' m-margin', m_orig[2], 'min x_xi', m_orig[3], ' logged margin', last['margin_min'])
if mut: sys.exit(0)
gstar = (C - X).min(axis=0)               # per theta
def design(eps0, f=0.0, kmax=80, shift=0.0):
    """f: additive increase of the softplus threshold (eps_eff = eps0 + f)"""
    ee = eps0 + f
    g = gstar - shift
    w = ee/4; u = (ee - g)/w; S = w*np.where(u > 30, u, np.log1p(np.exp(np.minimum(u, 30))))
    bm = np.empty(M)
    for jj in range(M):
        gg = (C[:, jj] - X[:, jj]) - shift
        sel = gg < 2*ee
        bm[jj] = beta(XI[sel]).min() if sel.any() else 1.0
    bm = np.maximum(bm, 0.2)
    pos = S/(omega*bm)
    wgt = np.clip(g - 5*ee, 0, None)
    neg = pos.mean()*wgt/wgt.mean()
    pt = pos - neg
    G = np.fft.fft(pt); G[np.abs(q) > kmax] = 0; pt = np.real(np.fft.ifft(G)); pt -= pt.mean()
    return integ(pt), pt
rows = []
for shift_label, shift in [('D 3.031 (as stored)', 0.0)] + [(f'D {Dv:.3f}', 0.07*(3.031 - Dv)) for Dv in (3.030, 3.025, 3.020, 3.015, 3.010)]:
    for eps0 in (5e-4, 1e-3):
        f = 0.0; hn = hpn = None
        for it in range(12):
            hn, hpn = design(eps0, f, shift=shift)
            # margins with g* lowered by `shift`: subtract shift from c in the evaluation
            mp, idx, mmn, xmin = margins(C - shift, h, hp, hn, hpn)
            if mp >= 0.9*eps0: break
            f += 1.5*(0.9*eps0 - mp)
        rows.append(dict(case=shift_label, eps0=eps0, f=f, margin=mp, mmargin=mmn, min_xxi=xmin, h_max=float(np.abs(hn).max()), hp_peak=float(omega*np.abs(hpn).max()),
                         h_abs_dbeta_max=float(np.abs(hn).max()*np.abs(dbeta(XI)).max())))
        print(rows[-1], flush=True)
# control: sign flip
hn, hpn = design(1e-3)
print('control h -> -h:', margins(C, h, hp, -hn, -hpn)[0])
with open('/home/sprite/out1216/r7_design.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
