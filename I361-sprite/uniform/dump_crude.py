import sys, json, time
sys.path.insert(0,'.')
import route3_super as R
N=int(sys.argv[1])
t0=time.time()
Cr=R.Crude(N)
out={}
up=lambda a: float(a.upper().mid().str(15, radius=False)) if False else float(a.mid().str(17,radius=False))
for nu in range(3,N+1,2):
    Cr.add_order(nu)
    P=Cr.parts[nu]
    out[nu]=dict(X=up(Cr.X[nu]),vs=up(Cr.vs[nu]),eps=up(Cr.eps[nu]),Q=up(Cr.Q[nu]),C2=up(P['C2']),lam=up(P['lam']),tq=up(P['tail_q']),td=up(P['tail_d']),psi=up(P['psi']),
      gam=up(Cr.gam[nu-1]),G=up(Cr.G[nu-1]))
    if nu%50==1: print(nu, time.time()-t0, flush=True)
json.dump(out,open(sys.argv[2],'w'))
