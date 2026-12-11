import sys
sys.argv=['x']
sys.path.insert(0,'REVIEW_CHECKOUT/solver/harmony/implosion')
import mpmath as mp
import shoot_mp as sh
sh.configure("7/5",60,20,60)
mp.mp.dps=60
r=mp.mpf("1.0794043933145569197958924373")
W0,Z0=sh.P_s(r)
print("W0,Z0",mp.nstr(W0,25),mp.nstr(Z0,25))
al=sh.al
NW=-(r+sh.aW*W0+sh.bW*Z0)*W0+al/2*Z0**2
NZ=-(r+sh.aZ*W0+sh.bZ*Z0)*Z0+al/2*W0**2
DW=1+sh.cWw*W0+sh.cWz*Z0; DZ=1+sh.cZw*W0+sh.cZz*Z0
print("NW,NZ,DW,DZ",[mp.nstr(x,5) for x in (NW,NZ,DW,DZ)])
print("S,T",mp.nstr((W0-Z0)/2,20),mp.nstr((W0+Z0)/2,20))
