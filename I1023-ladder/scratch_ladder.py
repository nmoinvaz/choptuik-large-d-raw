import numpy as np, sys
sys.path.insert(0,'/Users/nathan/Source/choptuik-sa-i1023/solver/rt')
from rt_xcount import read_x, count
I=S=sys.argv[1]
for f in ('I1023-mac/grids/x/X_101.npz','I985-win/x/T1_c.npz','I1006-win/x/T1_c24.npz','I1023-mac/grids/x/X_141.npz','I985-win/x/T2_35.npz','I985-win/x/T2_20.npz'):
    X,V,b,m=read_x(I+'/'+f); r=count(X,V)
    N=m['N'];Nt=m['Nt']
    print(f,X.shape,'gains',' '.join(f'{g:.1e}' for g in r['gain_estimate']))
    # harmonic content of w4 of each direction
    from rt_model import RT
    rt=RT(m['D'],Nt,N)
    k=np.fft.fftfreq(Nt,1/Nt)+.5
    for j in range(8):
        w1,w2,w3,w4,mu=rt.unpack(r['P'][:,j])
        G=np.fft.fft(w4[0]*np.exp(-.5j*rt.t)[:,None],axis=0)/Nt
        p=(abs(G)**2).sum(1); tot=p.sum()
        print('   dir',j+1,'mu %.2f'%mu[0,0,0],'w4 share %.2f'%((w4**2).sum()),'by |k| 1/2,3/2,..:',' '.join(f'{p[np.abs(np.abs(k)-kk)<1e-9].sum()/tot:.2f}' for kk in (.5,1.5,2.5,3.5,4.5,5.5)))
