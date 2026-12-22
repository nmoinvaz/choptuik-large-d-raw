import sys,time,os
sys.path.insert(0,'solver/lit_gaps_dss')
import slaving_bound as sb, numpy as np
from scipy.integrate import solve_ivp
meta,y=sb.load(os.path.expanduser('~/states/release_ls_h31_D250.0000.npz'))
fl=sb.fields(meta,y); name,x,p,m,c,q=fl[0]
n1=247.0; om=2*np.pi/y[-1]; T=sb.Trig(q)
for meth in ("Radau","LSODA","BDF"):
  for rt in (1e-12,):
    t=time.time()
    ext=np.pi+40*om/n1
    sol=solve_ivp(lambda t,u:(n1+T(t)[0])*u/om+T(t)[0]/om,(ext,0.0),[0.0],method=meth,rtol=rt,atol=1e-30,dense_output=True,jac=lambda t,u:np.array([[(n1+T(t)[0])/om]]))
    th=np.linspace(0,np.pi,5)
    print(meth,rt,time.time()-t,sol.nfev,1+sol.sol(th)[0],flush=True)
