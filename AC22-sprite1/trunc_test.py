import sys, json
sys.path.insert(0, '/home/sprite/wac22/solver/harmony/brownian')
import radius as R, mpmath as mp
mp.mp.dps = 100
pts = R.load_points(sys.argv[1], sys.argv[2:], mp.mpf(20))
us = [u for u, _ in pts]
print(len(pts), 'points; max|u|', mp.nstr(max(abs(u) for u in us), 3))
for mode in ('pair', 'real'):
    for rho in ('0.31', '0.15'):
        rho = mp.mpf(rho)
        p = [(u, R.planted_g(u, rho, mp.mpf('2.1'), mode) + mp.mpf('1e-32')*(mp.sin(7*i+1) if mp.im(u) == 0 else mp.mpc(mp.sin(7*i+1), mp.cos(5*i+2)))) for i, u in enumerate(us)]
        r, slope, ks = R.trunc_radius(R.with_conjugates(p), floor=mp.mpf('1e-28'))
        print('planted', mode, 'rho', mp.nstr(rho, 3), '-> trunc_radius', mp.nstr(r, 4) if r else None, 'Ks', ks[0], '..', ks[-1] if ks else None)
