import sys; sys.path.insert(0,'/home/sprite/w363f/solver/inner_stokes')
import numpy as np, complex_amp_sing as S, complex_amp_jac as J
from scipy.integrate import solve_ivp
recs=[q for q in J.records(sys.argv[1]) if q['stage']!='fail']
q=recs[int(sys.argv[2])]; x,A,F3,Fm3,r1=J.rec_point(q)
f=float(sys.argv[3]); be=float(sys.argv[4])
lat=S.Lateral(A,F3,Fm3,r1,-1,fa=f)
m=lat.m; ra=f*r1
segs=[("ray",ra,r1,be) ]
Y=lat.ray(ra)
pts=[]
def run(Y,kind,a,b,par,n=200):
    tt=np.linspace(a,b,n)
    if kind=="arc": fun=lambda t,Z: m.rhs(par*np.exp(1j*t),Z)*1j*par*np.exp(1j*t); xi=lambda t: par*np.exp(1j*t)
    else: u=np.exp(1j*par); fun=lambda t,Z: m.rhs(t*u,Z)*u; xi=lambda t: t*u
    sol=solve_ivp(fun,(a,b),Y,method="DOP853",rtol=1e-12,atol=1e-16,t_eval=tt)
    for t,Z in zip(sol.t,sol.y.T):
        Q,dQ=lat.Q_dQ(xi(t),Z); pts.append((kind,t,abs(Q/dQ)/r1,abs(Q),xi(t)/r1))
    return sol.y[:,-1]
Y=run(Y,"arc",-S.PHI,be,ra)
Y=run(Y,"ray",ra,r1,be)
Y=run(Y,"arc",be,0.0,r1)
Qs=np.array([p[3] for p in pts]); med=np.median(Qs)
for i,p in enumerate(pts):
    if 0<i<len(pts)-1 and p[2]<pts[i-1][2] and p[2]<pts[i+1][2] and p[2]<0.08 and p[3]>3*med:
        print(f"nearest approach {p[2]:.4f} r1 on the {p[0]} at xi/r1 = {p[4]:.4f} |Q|={p[3]:.2e}")
print("done", len(pts))
