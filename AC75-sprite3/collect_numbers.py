"""Collect the radial numbers into radial_numbers.csv (run from anywhere; imports the worktree code)."""
import sys, csv, os
sys.path.insert(0, '/home/sprite/wac75/solver/harmony/implosion')
import mpmath as mp
import euler_radial_E as E
import euler_radial_checks as C
import shoot_mp
from flint import arb, acb

class A:
    K = 60; prec = 240; xi_m = '0.5'; xi_c = '0.2'; delta = '0.04'; frac = 0.2; S0_guess = '3.5'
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
    x0, x1 = arb(guess), arb(guess) + arb('0.01')
    f0, f1 = f(x0), f(x1)
    for _ in range(60):
        if f1 == f0:
            break
        x2 = (x1 - f1 * (x1 - x0) / (f1 - f0)).mid()
        x0, f0, x1 = x1, f1, x2
        f1 = f(x1)
        if abs(f1) < arb('1e-40'):
            break
    return x1

res = {}
for tag, cls in (('A', A), ('B', B)):
    M, S, R = C.make(cls, '')
    res[tag] = (M, S, R)
M, S, R = res['A']
add('r_table_gamma7/5_n3', M.rstr, 'data/implosion_rn.csv (25 digits; bisection bracket of shoot_mp, not an enclosure)')
add('q=1/r', s(M.q, 40), 'xi = x/(-t)^q')
add('alpha', s(M.al, 10), '(gamma-1)/2')
P0, Q0 = M.sonic_point(0)
add('sonic_P0_xi1', s(P0, 40), 'P = U + Sigma at the sonic point, xi_s = 1')
add('sonic_Q0_xi1', s(Q0, 40), 'Q = U - Sigma')
add('sonic_U_xi1', s((P0 + Q0) / 2, 40), 'U at the sonic point')
add('sonic_Sigma_xi1', s((P0 - Q0) / 2, 40), 'Sigma at the sonic point')
add('slope_Q1', s(M.sQ[1], 30), "Q'(xi_s), slow-manifold root")
add('slope_P1', s(M.sP[1], 30), "P'(xi_s)")
kap0, C21, b1 = R.kappa(acb(0))
add('kappa_0', s(kap0.real, 30), 'local exponent of the non-smooth solution at the sonic point for lam = 0; equals shoot_mp lb/la')
add('b1', s(b1, 30), "b'(xi_s) = d/dxi (q xi + U - al Sigma)")
add('kappa_1', s(R.kappa(acb(1))[0].real, 30), 'lam = 1 (time translation)')
add('kappa(lam) slope', s(-1 / b1, 30), 'kappa = kappa_0 - lam / b1')
add('S0_centre', s(S.S0, 30), 'Sigma(0) with xi_s = 1')
add('profile_mismatch_P_at_xi_m_A', s(S.mismatch[0], 5), 'centre-regular vs sonic profile at xi=0.5 (Q matched by tuning S0); independent test of r^(3)')
add('profile_mismatch_P_at_xi_m_B', s(res['B'][1].mismatch[0], 5), 'same at xi=0.6, K=80')
for tag in ('A', 'B'):
    Mx, Sx, Rx = res[tag]
    for guess, sc in ((-0.2, -0.1), (0.05, 0.3), (0.7, 0.3), (0.95, 0.3)):
        add('real_zero_from_%g_%s' % (guess, tag), s(root(Rx, guess, sc), 25), 'secant on E/scale; resolution %s' % tag)
w = [r for r in rows if r[0].startswith('real_zero_from_0.7_')]
a, b = [mp.mpf(r[1]) for r in w]
add('real_zero_0.72_A_minus_B', mp.nstr(abs(a - b), 3), 'two resolutions (K, xi_m, frac, prec changed)')
with open('/home/sprite/outac75/radial_numbers.csv', 'w', newline='') as fh:
    cw = csv.writer(fh); cw.writerow(['quantity', 'value', 'note']); cw.writerows(rows)
