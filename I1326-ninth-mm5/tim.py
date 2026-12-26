import time,numpy as np,scipy.linalg as sl,os
from conv_v import ConvV
z=np.load(os.path.expanduser('~/Source/out-1326n9/raw/I1326-series-win2/states/table/i8_D74_17_150.npz'));s=ConvV(17,150,0.03,float(z['e']));x=z['x']
def t(n,f):
    t0=time.time();r=f();print(n,round(time.time()-t0,1),flush=True);return r
R,J=t('jac',lambda:s.res(x,True));t('res',lambda:s.res(x))
D=np.linalg.norm(J,axis=0)
t('inv',lambda:np.linalg.inv(J/D));t('solve',lambda:np.linalg.solve(J,R));t('svd',lambda:np.linalg.svd(J/D));H=np.concatenate([J/D,1e-3*np.eye(len(x))])
t('npqr',lambda:np.linalg.qr(H));t('spqr_mult',lambda:sl.qr_multiply(H,np.concatenate([R,0*x]),mode='right'));t('chol',lambda:np.linalg.cholesky((J/D).T@(J/D)+1e-6*np.eye(len(x))));t('lu',lambda:sl.lu_factor(J/D))
