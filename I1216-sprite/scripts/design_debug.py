import sys
sys.argv = ['x']
src = open('/home/sprite/out1216/scripts/design_margin.py').read()
head = src.split("out = {}")[0]
exec(head)
hp0, h0 = tilt_Akappa(2.5e-3, 5.5, 26)
sol, dt = march(h0, hp0)
C = sol.y.reshape(4, M, -1)[3].T
X = XI[:, None] + h0[None, :]*beta(XI)[:, None]
G = C - X
gstar = G.min(axis=0)
print('g* min', gstar.min(), 'at theta idx', gstar.argmin(), ' g* at idx 12', gstar[12], ' mean of g*', gstar.mean())
print('x of min per theta (xi idx of min), a few:', [(jj, int(G[:, jj].argmin()), float(gstar[jj])) for jj in (0, 12, 26, 46, 100, 200)])
eps0 = 5e-4
w = eps0/4; u = (eps0 - gstar)/w; S = w*np.where(u > 30, u, np.log1p(np.exp(np.minimum(u, 30))))
print('S mean', S.mean(), 'S max', S.max(), ' #theta with g*<eps0', int((gstar < eps0).sum()))
bm = np.empty(M)
for jj in range(M):
    sel = G[:, jj] < 2*eps0
    bm[jj] = beta(XI[sel]).min() if sel.any() else 1.0
print('bm range', bm.min(), bm.max())
pt = (S - S.mean())/(omega*np.maximum(bm, 0.2))
hn = integ(pt - pt.mean())
print('omega*h\' peak', omega*np.abs(pt).max(), ' h range', hn.min(), hn.max())
mp, idx, mm, xmin = margins(C, h0, hp0, hn, pt - pt.mean())
print('designed margin', mp, 'at (xi idx, th idx)', idx, ' xi', XI[idx[0]], ' g*(th)', gstar[idx[1]], ' omega h\' there', omega*(pt - pt.mean())[idx[1]], 'min x_xi', xmin)
jj = idx[1]; ii = idx[0]
Xn = XI[ii] + hn[jj]*beta(XI[ii]); print('x old', X[ii, jj], 'x new', Xn)
