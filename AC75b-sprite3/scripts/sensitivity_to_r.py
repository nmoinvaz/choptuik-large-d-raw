# sensitivity of the polar roots to the 25-digit r^(3): r shifted by +-1e-12 and +1e-10 (a decimal string, exactly), roots of E_l from the
# unshifted values; the translation root must follow q = 1/r exactly (slope -1/r^2), a consistency check of the whole chain.
import sys, json
sys.path.insert(0, '/home/sprite/wac75b/solver/harmony/implosion')
import euler_radial_E as E0, euler_nonradial_E as NE, euler_nonradial_checks as C
from flint import arb, acb
from decimal import Decimal, getcontext
getcontext().prec = 60
base = E0.table_r('7/5', 3)
targets = [(1, '0.7188230980035892', None), (1, '0.9264368444242406', None), (2, '0.6807988612912122', '0.1191924154258369')]
res = {}
for d in ('0', '1e-12', '-1e-12', '1e-10'):
    rs = str(Decimal(base) + Decimal(d))
    M = E0.Model(K=60, rstr=rs); S = E0.Setup(M); S.tune(M.sP[0])
    for (l, re, im) in targets:
        R = NE.Polar(S, l, '')
        z0 = acb(arb(re), arb(im or '0')); za = z0; zb = z0 + acb('0.001', '0.001' if im else '0')
        fa = R.E(za); fb = R.E(zb)
        for it in range(60):
            zc = (zb - fb * (zb - za) / (fb - fa)).mid(); za, fa, zb = zb, fb, zc; fb = R.E(zb)
            if abs(zb - za) < arb('1e-26'): break
        res[(d, l, re)] = zb
        print(json.dumps({'dr': d, 'l': l, 'start': re + ('+' + im + 'i' if im else ''), 're': zb.real.str(22, radius=False), 'im': zb.imag.str(8, radius=False)}), flush=True)
for (l, re, im) in targets:
    b = res[('0', l, re)]
    for d in ('1e-12', '-1e-12', '1e-10'):
        sl = (res[(d, l, re)] - b) / arb(d)
        print(json.dumps({'slope_dlam_dr': 'from dr=' + d, 'l': l, 'root': re, 're': sl.real.str(8, radius=False), 'im': sl.imag.str(8, radius=False)}))
