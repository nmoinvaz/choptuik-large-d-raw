import sys, time
sys.path.insert(0,'.')
import route3_super as R
from flint import arb
L0=int(sys.argv[1]); mu=R.parse_q(sys.argv[2]); nu=int(sys.argv[3]); qs=sys.argv[4] if len(sys.argv)>4 else "1/50"
M=R.make_arb(L0)
for n in range(3,100,2): M.add_order(n)
Q,xN,u,C=R.lz_consts(M,99,qs,2,1.02)
for l in range(25,M.N-1): u[l+1]=mu*M.w*M.w/(4*(l+1))*u[l]
rho=R.parse_q("6/5"); eps=rho*Q.sqrt()**(-1); W=arb(99)**2/(2*99)
S_=4/(rho*rho-1)+arb(nu)**3*rho**(-(nu//2))/(2*101**2)
B1,B2,D,bt,Sw,B0=R.lz_bound(M,u,C,Q,99,2,nu,rho,eps,W,Sw=S_)
first=None
for l in list(range(20,L0,10))+[L0-1]:
    f=lambda v: float((v/D[l]).upper().mid().str(5,radius=False))
    print(l, 'B0/D',f(B0[l]),'B1/D',f(B1[l]),'B2/D',f(B2[l]))
for l in range(L0):
    if (B2[l]/D[l]).lower()>=1: print('B2/D >= 1 first at l =',l); break
