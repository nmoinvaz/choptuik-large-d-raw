"""Change of the center's order-J coefficient along the true weak directions, over singular value x 5.66^J:
python3 order.py STATE DUMP SIGMAS.csv Js   (derivative by a move of 1e-60 in 1200 bits)"""
from tail import *
ctx.prec=1200
D,M,z=read(sys.argv[1]); z=z[:3*M]+[z[-1]]; L=open(sys.argv[2]).read().strip().split('\n'); Js=[int(x) for x in sys.argv[3].split(',')]; g=float(sys.argv[4]) if len(sys.argv)>4 else 5.66
f=lambda s: sum((arb(p) for p in s.split('|')),arb(0)); Q=[[f(x) for x in l.split()] for l in L[:-1:3]]; n=len(Q); H1=harm(M,1)
C=Center(D,M); J=max(Js); t0=time.time(); r=arb(1.2)/(D-2)
def T(x): return C.series(x[:M],x[M:2*M],x[2*M:3*M],x[-1],2*J)['d4']
S0=T(z); print('one series %.0f s'%(time.time()-t0),flush=True); big=lambda v:max(abs(float(x)) for x in v)
# xi = 1 on the cone, so the coefficient of xi^(2J) is the size there
print('solution at the cone, order: '+' '.join('%d:%.1e'%(j,big([S0[i][j] for i in range(M)])) for j in Js))
eps=arb(10)**-60
for k in reversed(range(n)):
    q=Q[k]; a=amp(H1,q[2*M:3*M]); S=T([(x+eps*y).mid() for x,y in zip(z,q)]); h=max(a,key=a.get)
    print('dir %2d harmonic %4.1f'%(k,h)+' '.join('  %d: %.1e'%(j,big([(S[i][j]-S0[i][j])/eps for i in range(M)])) for j in Js),flush=True)
