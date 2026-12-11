import sys; sys.path.insert(0,'/home/sprite/wac76/solver/harmony/nlw')
import mpmath as mp, nlw_largeD as L
rows=L.load('/home/sprite/outac76/raw/largeD_roots.jsonl')
mp.mp.dps=150
ds=[r['d'] for r in rows]; ys=[mp.mpf(r['lam']) for r in rows]
print('K  dmin  n   L-2            c1                   c2')
for dmin in (20,25,30):
    sel=[(d,y) for d,y in zip(ds,ys) if d>=dmin]
    for K in range(6,min(13,len(sel)-1)):
        Lv,x=L.fit_limit([s[0] for s in sel],[s[1] for s in sel],K,dps=150)
        print('%2d %3d %3d  %s  %s  %s'%(K,dmin,len(sel),mp.nstr(Lv-2,5),mp.nstr(x[1],16),mp.nstr(x[2],10)))
