import sys, math, numpy as np
sys.path.insert(0,'/home/sprite/w361k/solver/proof')
import route3_signed as RS, route3_open as RO
from flint import acb
path=sys.argv[1]
tab=RO.Tab(path); K=tab.K; J=tab.J; I=acb(0,1); w=tab.wacb
print('K',K,'J',J)
def a(lam,j):
    al,be=(1+I*lam*w)/2,(2+I*lam*w)/2
    return (j+al)*(j+be)/(j+1)
worst={}
for nu in range(3,K+1,2):
    wc=0.0
    for l in range(0,min(J-2,120)):
        c=(2*l+2+I*nu*w)/(4*(l+1))
        b=acb(0)
        for k in range(2,nu,2):
            m=nu-k
            for i in range(1,l+1): b+= c*tab.g[k][i]*tab.s[m][l-i]
            for i in range(1,l+2): b+= tab.g[k][i]*tab.x[m][l+1-i]
        res=tab.x[nu][l+1]-a(nu,l)*tab.x[nu][l]+b
        scale=max(RS.fl(tab.x[nu][l+1]),RS.fl(a(nu,l)*tab.x[nu][l]),RS.fl(b))
        wc=max(wc,RS.fl(res)/scale if scale>0 else 0)
    worst[nu]=wc
    print(nu,'max rel defect of x_{l+1}=a_l x_l-b_l over l<120:',f'{wc:.2e}')
# mutation: flip sign of b
nu=7; l=3; c=(2*l+2+I*nu*w)/(4*(l+1)); b=acb(0)
for k in range(2,nu,2):
    m=nu-k
    for i in range(1,l+1): b+= c*tab.g[k][i]*tab.s[m][l-i]
    for i in range(1,l+2): b+= tab.g[k][i]*tab.x[m][l+1-i]
res=tab.x[nu][l+1]-a(nu,l)*tab.x[nu][l]-b
print('control (sign of b flipped), nu=7 l=3 rel defect', RS.fl(res)/RS.fl(tab.x[nu][l+1]))
