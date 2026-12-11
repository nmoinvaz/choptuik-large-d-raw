import sys; sys.path.insert(0,'/home/sprite/wac76/solver/harmony/nlw')
import mpmath as mp
import nlw_ss as S
def Ev(lam,N,dps,d,ell):
    mp.mp.dps=dps
    return S.Prob(mp.mpf(d),ell,1,N).E(mp.mpmathify(lam))
for d,ell in ((5,0),(6,2),(5,6)):
  for lam in ['0.1+0.5j','3+2j','20+20j','30+30j']:
    lam=complex(lam)
    ref=Ev(lam,1500,200,d,ell); out=[]
    for (N,dps) in [(260,40),(400,60)]:
        v=Ev(lam,N,dps,d,ell); mp.mp.dps=30; out.append(mp.nstr(abs(v/ref-1),3))
    mp.mp.dps=30
    print('d',d,'l',ell,lam,'|E|=',mp.nstr(abs(ref),3),'rel err (260/40, 400/60):',out)
