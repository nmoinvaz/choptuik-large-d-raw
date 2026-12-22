import sys, json, numpy as np, time
sys.path.insert(0, '/home/sprite/w363f/solver/inner_stokes')
import inner_np as I, complex_amp as C, complex_amp_jac as J
recs = J.records(sys.argv[1]); q = recs[int(sys.argv[2])]
sgn = int(sys.argv[3])
x, A, F3, Fm3, r1 = J.rec_point(q)
Fh = C.Fh_make(A, {3: (F3, Fm3)}, 3)
m = C.CInner(3, I.W0, Fh)
r0 = C.r0_adapt(3, I.W0, C.f2mean_arr(m.F)); phi = (np.pi/2+I.DELTA)/2
Y0, jt, terr = m.series_at(r0*np.exp(1j*sgn*phi), J=int(1.2/(2*r0*r0))+40)
def ev(xi):
    r = abs(xi); th = np.angle(xi)
    Y = m.integrate(Y0, "ray", r0, r, sgn*phi, 1e-12)
    Y = m.integrate(Y, "arc", sgn*phi, th, r, 1e-12)
    D,S,Cc = m.unpack(Y)
    dD,_,_ = m.unpack(m.rhs(xi, Y))
    Q = np.sum(D*D[::-1]); dQ = 2*np.sum(D[::-1]*dD)
    return Q, dQ, Y
starts = [(0.95,-0.39),(1.0,-0.39),(1.0,-0.2),(1.05,-0.1),(1.0,-0.7),(0.9,-0.5),(1.2,-0.15),(1.15,-0.1)]
if sgn==1: starts=[(a,-b) for a,b in starts]
for f, th in starts:
    xi = f*r1*np.exp(1j*th)
    print("start", f, th)
    for it in range(12):
        try: Q,dQ,Y = ev(xi)
        except Exception as e: print("  fail", e); break
        step = Q/dQ
        print(f"  xi={xi/r1:.5f}*r1 |Q|={abs(Q):.3e} |step|/r1={abs(step)/r1:.3e}")
        if abs(step) > 0.1*r1: step *= 0.1*r1/abs(step)
        xi = xi + step
        if abs(step) < 1e-9: break
