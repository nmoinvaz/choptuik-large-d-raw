import sys, numpy as np
R='/home/sprite/outmodeheat/rawrepo/raw/'
files={3:'I361-ladder-dh610/states3/s3_Dinf_M21_J140.npz',4:'I361-ladder-dh610/states4/s4_Dinf_M21_J120.npz',5:'I361-ladder-dh610/states5c/s5_Dinf_M25_J120.npz',6:'I1326-series-win2/states/walk6c/Dinf.npz',7:'I1326-series-win2/states/walk7/Dinf.npz'}
for k,f in files.items():
    z=np.load(R+f); M,J,a,x=int(z['M']),int(z['J']),float(z['a']),z['x']; K=(M+1)//2; n=4*K*(J+1)
    h=x[:n].reshape(2,J+1,K,2); Yc=h[0,...,0]+1j*h[0,...,1]; w=x[n]
    v=np.linspace(0,0.97,3000)[1:]; V=v[:,None]**np.arange(J+1)[None]   # (nv,J+1)
    mus=2*np.arange(K)+1; out=[]
    for tau in np.linspace(0,np.pi/w,17)[:-1]:
        ph=np.exp(1j*mus*w*tau); Yv=(V@Yc*ph).sum(1).real*2
        s=np.sign(Yv); out.append(int(np.sum(s[1:]*s[:-1]<0)))
    # also radial profile first zero positions at tau=0 for reference
    print(k,'M',M,'J',J,'omega %.5f'%w,'radial sign changes of y/xi over v in (0,.97):',out)
