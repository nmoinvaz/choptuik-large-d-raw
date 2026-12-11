import sys, time, math; sys.path.insert(0,'/home/sprite/wac75/solver/harmony/implosion')
import euler_radial_checks as C, euler_radial_E as E
from flint import arb, acb
class A: K=60; prec=240; xi_m='0.5'; xi_c='0.2'; delta='0.04'; frac=0.2; S0_guess='3.5'
M,S,R = C.make(A,'')
K=M.K
d = S.delta
Pp = E.horner_at(M.sP[:K+1], d).mid(); Qp = E.horner_at(M.sQ[:K+1], d).mid()
t0=time.time()
xi_end = arb(1000)
nodes = E.build_mesh(M, 1+d, Pp, Qp, xi_end, 0.2)
print('outer nodes', len(nodes), 'time', round(time.time()-t0,1))
nd = nodes[-1]
print('profile at xi=1000: P,Q', nd.P[0].str(8,radius=False), nd.Q[0].str(8,radius=False), ' W=P/(q xi), Z=Q/(q xi):', (nd.P[0]/(M.q*nd.xi)).str(6,radius=False), (nd.Q[0]/(M.q*nd.xi)).str(6,radius=False))
q = M.q
for lam_s in ('0.7271690447665714680216716', '1', '2.5', '0.3'):
    lam = acb(arb(lam_s))
    out=[]
    # smooth solution at the sonic point, continued outward
    Pt,Qt = R.sonic_linear(lam)
    v = (E.horner_at(Pt[:K], d).mid(), E.horner_at(Qt[:K], d).mid())
    res = {}
    for name, v0 in (('smooth', v), ('generic1', (acb(1), acb(0))), ('generic2', (acb(0), acb(1)))):
        Pa, Qa = v0
        pts = []
        xs = [float(n.xi.mid()) for n in nodes]
        for i, nd in enumerate(nodes[:-1]):
            Pa, Qa = E.taylor_step(nd, lam, Pa, Qa)
            pts.append((float(nodes[i+1].xi.mid()), abs(Pa).mid(), abs(Qa).mid()))
        # log-slope between xi ~ 100 and 1000
        a = [p for p in pts if p[0] >= 90][0]; b = pts[-1]
        mag = lambda p: float((p[1]**2 + p[2]**2).sqrt().mid())
        slope = (math.log(mag(b)) - math.log(mag(a))) / (math.log(b[0]) - math.log(a[0]))
        res[name] = slope
    pred = float(((q - 1 - lam.real) / q).mid())
    print('lam', lam_s[:10], ' predicted exponent (q-1-lam)/q =', round(pred, 5), ' measured slopes xi in [~100,1000]:', {k: round(v_, 5) for k, v_ in res.items()})
