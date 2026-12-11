import sys; sys.path.insert(0,'/home/sprite/wac76/solver/harmony/nlw')
import mpmath as mp, time
import nlw_ss as S
def Ev(lam,N,dps,xm=None,d=7,ell=2):
    mp.mp.dps=dps
    pr=S.Prob(mp.mpf(d),ell,1,N,xm)
    return pr.E(mp.mpmathify(lam))
for lam in ['3+2j','10+10j','20+20j','25+25j','30+30j','30+0j','0.1+30j']:
    lam=complex(lam)
    ref=Ev(lam,1200,200)
    out=[]
    for (N,dps) in [(260,40),(400,60),(800,100)]:
        v=Ev(lam,N,dps)
        mp.mp.dps=30
        out.append(mp.nstr(abs(v/ref-1),3))
    mp.mp.dps=30
    print(lam,'|E_ref|=',mp.nstr(abs(ref),4),'rel err (260/40,400/60,800/100):',out)
