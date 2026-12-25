from rtser2 import *
s,x=start('st/n_100_48_dd.rts',6,20,3.,3); t=time.time(); r,A=s.res(x); print('res',time.time()-t); v=np.random.default_rng(2).normal(size=s.n); e=1e-6
print(np.abs((s.res(x+e*v,False)[0]-s.res(x-e*v,False)[0])/2/e-A@v).max()/np.abs(A@v).max()); t=time.time(); s.res(x,False); print('no jac',time.time()-t); t=time.time(); np.linalg.svd(A); print('svd',s.n,time.time()-t)
