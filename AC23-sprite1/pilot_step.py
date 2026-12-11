"""Pilot of the first continuation step D = 3 -> D1 for one non-explicit profile (alpha = 2 crossing), 110 bits.
   python3 pilot_step.py PROFILE(2|3) D1
Not the final continuation: one step, zeroth-order predictor (z, A of D = 3), X fixed at 13, xm = 2."""
import sys, time
sys.path.insert(0, '/home/sprite/wac23/solver/harmony/brownian')
import flint
from flint import arb
import sp_bvp2 as B
flint.ctx.prec = 110
tol = arb(2)**(-110 + 20)
prof, D1 = sys.argv[1], sys.argv[2]
z0, A0 = {'2': ('2300', '1.6'), '3': ('150000', '1.3')}[prof]
t = time.time()
P3 = B.Prob('3', '13', '2', 26)
z3, A3 = B.z_of_alpha(P3, arb(2), arb(A0), arb(z0), tol)
print('D=3   profile', prof, 'z =', z3.str(25, radius=False), 'A =', A3.str(12, radius=False), '[%.0fs]' % (time.time() - t), flush=True)
P1 = B.Prob(D1, '13', '2', 26)
z1, A1 = B.z_of_alpha(P1, arb(2), A3, z3, tol)
print('D=%s profile' % D1, prof, 'z =', z1.str(25, radius=False), 'A =', A1.str(12, radius=False), '[%.0fs]' % (time.time() - t), flush=True)
