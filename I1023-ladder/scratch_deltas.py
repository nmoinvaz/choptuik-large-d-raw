# Delta of the 320-bit roots against the finest one
import sys; sys.path.insert(0,'/Users/nathan/Source/choptuik-sa-i1023/solver/rt')
import flint, os, rt_ladder as R
flint.ctx.prec=R.PREC
d={n:R.RTsys(f'cloud/roots/{n}.npz') for n in ('101x86','101k7','121','121b','141','161') if os.path.exists(f'cloud/roots/{n}.npz')}
f=d['161'].delta()
for n,s in d.items(): print(n,'K',s.K,s.delta().str(45,radius=False),'minus 161: %.3e'%float((s.delta()-f).mid()),'max|F| %.1e'%s.maxF,'tau %.2e'%s.tau())
# hp's Delta at this D
sys.path.insert(0,'/Users/nathan/Source/choptuik-sa-i1023/hp')
import csv, dd_parts, mpmath as mp
mp.mp.dps=50
rows=[r for r in csv.DictReader(open('/Users/nathan/Source/choptuik-sa-i1023/hp/data/delta_all.csv')) if abs(float(r['D'])-40.020065)<1e-6]
for r in rows:
    names=['Delta_q0','Delta_q1','Delta_q2','Delta_q3']
    h=dd_parts.total(r,names); print('hp',r['D'],names,mp.nstr(h,34),{k:v for k,v in r.items() if 'err' in k.lower()},'161 minus hp: %.3e'%float(mp.mpf(f.str(45,radius=False))-h))
