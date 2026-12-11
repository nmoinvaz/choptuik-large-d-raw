import sys, json, time
sys.path.insert(0, '/home/sprite/wac22/solver/harmony/brownian')
import flint
from flint import arb, acb
import sp_bvp2 as B
import sweep_circle as C
flint.ctx.prec = 130; prec = 130
j = int(sys.argv[1]); r = arb('0.05'); M = 64
recs = {json.loads(l)['j']: json.loads(l) for l in open('/home/sprite/outac22/circ05/circ_AB.jsonl')}
sr = recs[j-1]
theta = 2*arb.pi()*j/M
D = acb(0, theta).exp()/r
Dabs = 20.0
xm = max(2.0, float(sys.argv[2])*Dabs**0.5)
X = float(sr['X'])
P = C.ProbC(D, '%.2f' % X, '%.4f' % xm, 28); P.nl = 0
cnt = [0, 0.0]
F0 = P.F
def F(z, A, al):
    cnt[0] += 1
    return F0(z, A, al)
P.F = F
z0 = acb(arb(sr['z_re']), arb(sr['z_im'])); al0 = acb(arb(sr['alpha_re']), arb(sr['alpha_im']))
A0 = acb(arb(sr['A_re']), arb(sr['A_im'])) if 'A_re' in sr else P.A_guess(z0, al0)
tol = arb(2)**(-110)
t = time.time()
al, A = C.alpha_of_z_c(P, z0, A0, al0, tol)
print('alpha_of_z_c at seed z:', al.real.str(15, radius=False), al.imag.str(8, radius=False), 'F evals', cnt[0], '%.1fs' % (time.time()-t), 'seed alpha', sr['alpha_re'][:17], sr['alpha_im'][:10], flush=True)
