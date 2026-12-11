import sys, mpmath as mp
sys.path.insert(0, '/home/sprite/wac22c/solver/harmony/brownian')
import flint
from flint import arb, ctx
import large_d_hierarchy as H
ctx.prec = 500
K = 4
A = H.cauchy_z(K, 500, 64, arb('0.5'))
mp.mp.dps = 60
val = lambda x: mp.mpf(x.str(70, radius=False))
l2 = mp.log(2)
L2 = mp.polylog(2, mp.mpf(1)/4)
basis = {'1': mp.mpf(1), 'ln2': l2, 'ln2^2': l2**2, 'pi^2': mp.pi**2, 'Li2(1/4)': L2, 'ln2^3': l2**3, 'zeta3': mp.zeta(3), 'ln2*pi^2': l2*mp.pi**2, 'Li3(1/4)': mp.polylog(3, mp.mpf(1)/4), 'ln2 Li2(1/4)': l2*L2}
for name, v in (('A31 = alpha_3\'(4)', val(A[3][1])), ('A22 = alpha_2\'\'(4)/2', val(A[2][2])), ('A40 = alpha_4(4)', val(A[4][0]))):
    for names in (['1', 'ln2', 'ln2^2', 'pi^2', 'Li2(1/4)'], ['1', 'ln2', 'ln2^2', 'ln2^3', 'pi^2', 'Li2(1/4)', 'ln2*pi^2', 'ln2 Li2(1/4)', 'zeta3', 'Li3(1/4)']):
        rel = mp.pslq([v] + [basis[n] for n in names], maxcoeff=10**9, maxsteps=10**6)
        print(name, mp.nstr(v, 30), names, '->', rel)
print('--- A40 in Q[ln 2]')
v = val(A[4][0])
for names in (['1', 'ln2', 'ln2^2', 'ln2^3'], ['1', 'ln2', 'ln2^2', 'ln2^3', 'ln2^4'], ['1', 'ln2', 'ln2^2', 'ln2^3', 'pi^2', 'ln2*pi^2']):
    bb = dict(basis); bb['ln2^4'] = l2**4
    rel = mp.pslq([v] + [bb[n] for n in names], maxcoeff=10**12, maxsteps=10**6)
    print(names, '->', rel)
# a_4 from the exact pieces: a_4 = A40 + A31 z1 + A22 z1^2 + A13 z1^3,  A13 = alpha_1'''/6 = 1/64
z1 = mp.mpf(41)/2 - 6*l2
A13 = mp.mpf(1)/64
a4 = v + val(A[3][1])*z1 + val(A[2][2])*z1**2 + A13*z1**3
print('a_4 =', mp.nstr(a4, 40), ' -3889/1024 =', mp.nstr(mp.mpf(-3889)/1024, 40))
print('alpha_1 Taylor about 4: A13 =', mp.nstr(val(A[1][3]), 20))
