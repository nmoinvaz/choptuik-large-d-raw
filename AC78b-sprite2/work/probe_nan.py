import sys
sys.path.insert(0,'/home/sprite/wac78b/solver/matter')
import numpy as np
import fluid_css_det as fd, fluid_css_count as cnt, fluid_css_counts_run as cr
sol='/home/sprite/outac78b/ec/sol/ec_k0.888.json'
kmax=float(np.hypot(64,24))+3
m,_=fd.build_model(sol,'R1',None,kmax); pres=cr.partner_res('R1'); mp,_=fd.build_model(sol,pres,None,kmax)
poles=m.poles(400)
box=cnt.Box(m,-0.0324923,64.0,24.0,poles)
cs=box.corners()
pts=[]
for p,q in zip(cs[:-1],cs[1:]):
    n=int(abs(q-p)/0.5)+2
    pts+=list(p+(q-p)*np.arange(n)/n)
pts=np.array(pts)
s1,l1=cnt.eval_W(m,pts); s2,l2=cnt.eval_W(mp,pts)
r=np.abs(s1*np.exp(l1-l2)/s2-1)
bad=~np.isfinite(r)
print('points',len(pts),'nan',bad.sum(),'max finite',np.nanmax(r))
for i in np.nonzero(bad)[0][:5]: print(pts[i], s1[i], l1[i], s2[i], l2[i])
big=np.argsort(-np.nan_to_num(r))[:5]
for i in big: print('largest',pts[i],r[i])
