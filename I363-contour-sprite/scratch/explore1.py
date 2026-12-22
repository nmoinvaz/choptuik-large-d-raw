import sys, json, numpy as np, time
sys.path.insert(0, '/home/sprite/w363f/solver/inner_stokes')
import inner_np as I, complex_amp as C, complex_amp_jac as J
recs = [q for q in J.records(sys.argv[1]) ]
k = int(sys.argv[2])
q = recs[k]
x, A, F3, Fm3, r1 = J.rec_point(q)
print("x", x, "arg", np.angle(x), "r1", r1, "rho", q["rho"], "S", q["S"])
Fh = C.Fh_make(A, {3: (F3, Fm3)}, 3)
m = C.CInner(3, I.W0, Fh)
r0 = C.r0_adapt(3, I.W0, C.f2mean_arr(m.F))
phi = (np.pi/2 + I.DELTA)/2
sgn = int(sys.argv[3])
Jn = int(1.2/(2*r0*r0)) + 40
Y0, jt, terr = m.series_at(r0*np.exp(1j*sgn*phi), J=Jn)
print("r0", r0, "jt", jt)
def Qfun(Y, xi):
    D,S,Cc = m.unpack(Y)
    dY = m.rhs(xi, Y)
    dD,_,_ = m.unpack(dY)
    Q = np.sum(D*D[::-1]); dQ = 2*np.sum(D[::-1]*dD)
    return Q, dQ
rs = np.linspace(0.3*r1, 1.4*r1, 23)
ths = sgn*np.linspace(phi, 0, 31)   # decreasing |th|
out = np.zeros((len(rs), len(ths)), complex)
Y = Y0; rp = r0
t0=time.time()
for i, r in enumerate(rs):
    Y = m.integrate(Y, "ray", rp, r, sgn*phi); rp = r
    Ya = Y; thp = sgn*phi
    for j, th in enumerate(ths):
        if j>0:
            Ya = m.integrate(Ya, "arc", thp, th, r); thp = th
        xi = r*np.exp(1j*th)
        Q, dQ = Qfun(Ya, xi)
        out[i, j] = Q/dQ
print("time", time.time()-t0)
dist = np.abs(out)
np.save(sys.argv[4], out)
for i, r in enumerate(rs):
    print(f"{r/r1:5.2f} " + " ".join(f"{dist[i,j]/r1:5.2f}" for j in range(0, len(ths), 2)))
