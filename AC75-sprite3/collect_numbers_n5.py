"""n = 5 numbers appended to radial_numbers_n5.csv."""
import sys, csv
sys.path.insert(0, '/home/sprite/wac75/solver/harmony/implosion')
import mpmath as mp
import euler_radial_E as E
import euler_radial_checks as C
from flint import arb, acb

class A:
    n = 5; K = 60; prec = 240; xi_m = '0.5'; xi_c = '0.2'; delta = '0.04'; frac = 0.2; S0_guess = 'auto'
class B(A):
    K = 80; prec = 300; xi_m = '0.6'; xi_c = '0.25'; delta = '0.03'; frac = 0.15

rows = []
def add(name, val, note=''):
    rows.append((name, val, note)); print(name, val, note)
def s(x, n=30):
    return x.mid().str(n, radius=False)
def root(R, guess, scale_at):
    sc = R.E(acb(arb(scale_at)), detail=True)[1]
    f = lambda x: (R.E(acb(x)).real / sc).mid()
    x0, x1 = arb(guess), arb(guess) + arb('0.01'); f0, f1 = f(x0), f(x1)
    for _ in range(80):
        if f1 == f0: break
        x2 = (x1 - f1 * (x1 - x0) / (f1 - f0)).mid(); x0, f0, x1 = x1, f1, x2; f1 = f(x1)
        if abs(f1) < arb('1e-40'): break
    return x1
res = {t: C.make(c, '') for t, c in (('A', A), ('B', B))}
M, S, R = res['A']
add('n5_r', M.rstr, 'data/implosion_rn.csv'); add('n5_q', s(M.q, 40), '1/r')
P0, Q0 = M.sonic_point(0)
add('n5_sonic_P0', s(P0, 35)); add('n5_sonic_Q0', s(Q0, 35))
kap0, C21, b1 = R.kappa(acb(0))
add('n5_kappa_0', s(kap0.real, 30), 'equals shoot_mp lb/la'); add('n5_b1', s(b1, 30))
add('n5_S0', s(S.S0, 30)); add('n5_profile_mismatch_P_A', s(S.mismatch[0], 5)); add('n5_profile_mismatch_P_B', s(res['B'][1].mismatch[0], 5))
for tag in ('A', 'B'):
    Mx, Sx, Rx = res[tag]
    for guess, sc in ((0.05, 0.3), (0.45, 0.3), (0.66, 0.3), (0.86, 0.3), (0.95, 0.3), (-0.2, -0.1), (-0.37, -0.1), (-0.57, -0.1)):
        add('n5_real_zero_from_%g_%s' % (guess, tag), s(root(Rx, guess, sc), 25), 'secant on E/scale; resolution %s' % tag)
with open('/home/sprite/outac75/radial_numbers_n5.csv', 'w', newline='') as fh:
    cw = csv.writer(fh); cw.writerow(['quantity', 'value', 'note']); cw.writerows(rows)
