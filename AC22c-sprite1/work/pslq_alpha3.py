import sys, mpmath as mp
sys.path.insert(0, '/home/sprite/wac22c/solver/harmony/brownian')
import flint
from flint import acb, ctx
import large_d_hierarchy as H
ctx.prec = 1100
zs = sys.argv[1]
sigma, alphas, L = H.hierarchy(acb(zs), 3, 1200)
mp.mp.dps = 220
zr = mp.mpf(zs)
lz = mp.log(zr)
v = mp.mpf(alphas[3].real.str(230, radius=False))
basis = {'1': mp.mpf(1), 'ln z': lz, 'ln^2 z': lz**2, 'ln^3 z': lz**3, 'pi^2': mp.pi**2, 'Li2(1/z)': mp.polylog(2, 1/zr), 'ln z pi^2': lz*mp.pi**2, 'zeta3': mp.zeta(3), 'Li3(1/z)': mp.polylog(3, 1/zr), 'ln(z-1)': mp.log(zr - 1), 'ln z ln(z-1)': lz*mp.log(zr - 1), 'ln^2(z-1)': mp.log(zr - 1)**2, 'Li2(1-z)':mp.polylog(2, 1-zr)}
for names in (['1', 'ln z', 'ln^2 z', 'pi^2', 'Li2(1/z)'], ['1', 'ln z', 'ln^2 z', 'ln^3 z', 'pi^2', 'Li2(1/z)', 'ln z pi^2', 'zeta3', 'Li3(1/z)'], ['1','ln z','ln^2 z','pi^2','Li2(1/z)','ln(z-1)','ln z ln(z-1)','ln^2(z-1)','Li2(1-z)']):
    rel = mp.pslq([v] + [basis[n] for n in names], maxcoeff=10**25, maxsteps=10**6)
    print(zs, names, '->', rel)
