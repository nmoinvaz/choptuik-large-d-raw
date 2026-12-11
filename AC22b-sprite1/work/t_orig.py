import sys
sys.path.insert(0,'/home/sprite/wac22b/solver/harmony/brownian')
import mpmath as mp, sing
mp.mp.dps=90
cases={c['name']:c for c in sing.planted_cases_center()}
c=mp.mpf('0.07'); r=mp.mpf('0.06'); case=cases['log pair pi/2']
fs=sing.sample_case_center(case,c,r,64,mp.mpf('1e-32'))
b=sing.cauchy([(r,64,fs)],40)[0]
cs=[b[k]*mp.mpf('0.15')**k for k in range(len(b))]
pts=sing.da_family(cs,Lmax=4,depth=2)
o=-c/mp.mpf('0.15')
near=[p for p in pts if abs(p[0]-o)<0.2*abs(o)]
print(len(pts),'origin-near zeros',len(near))
for p in sorted(near,key=lambda t:abs(t[0]-o))[:8]: print(mp.nstr(p[0],8), mp.nstr(p[1],6))
# smallest |s| zeros overall
for p in sorted(pts,key=lambda t:abs(t[0]))[:6]: print('small',mp.nstr(p[0]*mp.mpf('0.15'),6), mp.nstr(p[1],6), p[2:])
res=sing.da_singularity(b,0.15,origin_s=-c)
print('with skip:',mp.nstr(c+res['s'],6),mp.nstr(res['e'],5),res['support'],res['napprox'])
res=sing.da_singularity(b,0.15)
print('no skip:',mp.nstr(c+res['s'],6),mp.nstr(res['e'],5),res['support'],res['napprox'])
import inspect
print(inspect.getsource(sing.da_singularity)[:900])
