import sys, json, time
sys.path.insert(0, '/home/sprite/wac22/solver/harmony/brownian')
import flint
from flint import arb, acb
import sp_bvp2 as B
import sweep_circle as C
flint.ctx.prec = 130; prec = 130
j = int(sys.argv[1]); c = float(sys.argv[2]); r = arb('0.05'); M = 64
recs = {json.loads(l)['j']: json.loads(l) for l in open('/home/sprite/outac22/circ05/circ_AB.jsonl')}
sr = recs[j-1]
D = acb(0, 2*arb.pi()*j/M).exp()/r
xm = max(2.0, c*20**0.5)
P = C.ProbC(D, sr['X'], '%.4f' % xm, 28); P.nl = 0
cnt = [0]
F0 = P.F
def F(z, A, al):
    cnt[0] += 1
    return F0(z, A, al)
P.F = F
z0 = acb(arb(sr['z_re']), arb(sr['z_im'])); al0 = acb(arb(sr['alpha_re']), arb(sr['alpha_im'])); A0 = acb(arb(sr['A_re']), arb(sr['A_im']))
tol = arb(2)**(-110)
du = arb(2)**(-prec//4)
u, A, al = z0.log(), A0, al0
t = time.time()
for it in range(8):
    am, _ = C.alpha_of_z_c(P, (u - du).exp(), A, al, tol); n1 = cnt[0]
    a0, A = C.alpha_of_z_c(P, u.exp(), A, al, tol); n2 = cnt[0]
    ap, _ = C.alpha_of_z_c(P, (u + du).exp(), A, al, tol); n3 = cnt[0]
    d1 = (ap - am)/(2*du); d2 = (ap - 2*a0 + am)/(du*du)
    step = B.mid(-d1/d2)
    print('it', it, 'z', u.exp().real.str(8, radius=False), u.exp().imag.str(8, radius=False), 'alpha', a0.real.str(14, radius=False), a0.imag.str(8, radius=False), '|step|', abs(step).str(4, radius=False), 'F evals', n1, n2-n1, n3-n2, '%.0fs' % (time.time()-t), flush=True)
    if abs(step) > arb('0.3'): step = B.mid(step*arb('0.3')/abs(step))
    u = B.mid(u + step); al = a0
    if abs(step) < arb(2)**(-prec//3): break
