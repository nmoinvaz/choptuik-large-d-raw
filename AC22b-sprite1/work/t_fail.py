import sys, time
sys.path.insert(0,'/home/sprite/wac22b/solver/harmony/brownian')
import mpmath as mp, sing
mp.mp.dps=90
cases={c['name']:c for c in sing.planted_cases_center()}
runs=[(mp.mpf('0.05'),mp.mpf('0.04'),'p32 pair2.9'),(mp.mpf('0.07'),mp.mpf('0.06'),'log pair pi/2'),(mp.mpf('0.1'),mp.mpf('0.08'),'p32 pair2.9')]
for c,r,name in runs:
    case=cases[name]; fs=sing.sample_case_center(case,c,r,64,mp.mpf('1e-32'))
    for K,Lmax,depth,tol,frac in ((40,4,2,0.02,0.35),(40,4,2,0.05,0.25),(40,5,2,0.05,0.25),(44,5,3,0.05,0.25),(30,4,2,0.05,0.25)):
        b=sing.cauchy([(r,64,fs)],K)[0]
        res=sing.da_singularity(b,0.15,Lmax=Lmax,depth=depth,tol=tol,frac=frac)
        ok,msg=sing.check_case_center(res,case,c)
        print('c=%s %-14s K=%d Lmax=%d depth=%d tol=%.2f frac=%.2f: %s %s'%(mp.nstr(c,3),name,K,Lmax,depth,tol,frac,'ok  ' if ok else 'FAIL',msg),flush=True)
