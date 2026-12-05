#!/usr/bin/env python3
"""R7e: recentred radial bump.  python -I design_margin2.py"""
import sys, csv
sys.argv = ['x']
src = open('/home/sprite/out1216/scripts/design_margin.py').read()
exec(src.split("out = {}")[0])
# original chart march (valid chart, margin > 0), profile C[xi, theta]
hp0, h0 = tilt_Akappa(2.5e-3, 5.5, 26)
sol, dt = march(h0, hp0)
C = sol.y.reshape(4, M, -1)[3].T
X0 = XI[:, None] + h0[None, :]*beta(XI)[:, None]
Gold = C - X0
gstar0 = Gold.min(axis=0)
splines = [CubicSpline(X0[:, jj], Gold[:, jj]) for jj in range(M)]
BETA_ORIG = beta
def make_beta(sp):
    r = (1 - sp)/sp
    f = lambda s: s**2*(1-s)**(2*r)
    s_pk = 1/(1 + r); norm = f(s_pk)
    def b(xi): s = (xi - 0.01)/0.01; return f(np.clip(s, 0, 1))/norm
    def db(xi, e=1e-7): return (b(xi + e) - b(xi - e))/(2*e)
    return b, db
def Gdrift(x, jj, dx, shift):
    """c - x of the shifted profile at radius x, angle jj"""
    return splines[jj](np.clip(x + dx, X0[0, jj], X0[-1, jj])) - shift
def evaluate(b, db, h_n, hp_n, dx, shift):
    Xn = XI[:, None] + h_n[None, :]*b(XI)[:, None]
    Gn = np.empty_like(Xn)
    for jj in range(M): Gn[:, jj] = Gdrift(Xn[:, jj], jj, dx, shift)
    mp = Gn + omega*hp_n[None, :]*b(XI)[:, None]
    xx = 1 + h_n[None, :]*db(XI)[:, None]
    return float(mp.min()), float(xx.min()), np.unravel_index(mp.argmin(), mp.shape)
def design2(b, db, eps0, f, dx, shift, kmax=80):
    ee = eps0 + f
    Gs = np.array([Gdrift(XI, jj, dx, shift) for jj in range(M)]).T     # [xi, theta] in old-x coordinates, h small
    g = Gs.min(axis=0)
    w = ee/4; u = (ee - g)/w; S = w*np.where(u > 30, u, np.log1p(np.exp(np.minimum(u, 30))))
    bm = np.empty(M)
    for jj in range(M):
        sel = Gs[:, jj] < 2*ee
        bm[jj] = b(XI[sel]).min() if sel.any() else 1.0
    bm = np.maximum(bm, 0.2)
    pos = S/(omega*bm)
    wgt = np.clip(g - 5*ee, 0, None)
    if wgt.sum() == 0: wgt = np.clip(g - g.min(), 0, None)
    pt = pos - pos.mean()*wgt/wgt.mean()
    G = np.fft.fft(pt); G[np.abs(q) > kmax] = 0; pt = np.real(np.fft.ifft(G)); pt -= pt.mean()
    return integ(pt), pt
rows = []
for sp in (0.5, 0.3, 0.2):
    b, db = make_beta(sp)
    for Dv in (3.031, 3.025, 3.020, 3.015):
        dx = 0.125*(3.031 - Dv); shift = 0.07*(3.031 - Dv)
        f = 0.0
        for it in range(12):
            hn, hpn = design2(b, db, 5e-4, f, dx, shift)
            mp, xmin, idx = evaluate(b, db, hn, hpn, dx, shift)
            if mp >= 0.9*5e-4: break
            f += 1.5*(0.9*5e-4 - mp)
        ok = (mp >= 0.8*5e-4) and (xmin >= 0.2)
        rows.append(dict(s_peak=sp, D=Dv, dx_valley=dx, gap_shift=shift, margin=mp, min_xxi=xmin, h_max=float(np.abs(hn).max()), omega_hp_peak=float(omega*np.abs(hpn).max()), eps_raise=f, pass_R7=ok))
        print(rows[-1], flush=True)
# control: s_p 0.5 at D 3.025 with the margin evaluated for -h
b, db = make_beta(0.3)
hn, hpn = design2(b, db, 5e-4, 0.0, 0.125*0.006, 0.07*0.006)
print('control -h at s_p 0.3, D 3.025:', evaluate(b, db, -hn, -hpn, 0.125*0.006, 0.07*0.006)[:2])
with open('/home/sprite/out1216/r7e_recentred.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
