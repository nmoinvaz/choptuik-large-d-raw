"""Largest coefficient of d4 over t at order j in u, times 0.03^j: python3 tail3.py J STATE SIZE[,SIZE] [HMAX]
the state (its d4(0) cut at harmonic HMAX if given), and it with SIZE added to one harmonic of d4(0)"""
import sys; from tail import *
ctx.prec=600
J=int(sys.argv[1]); D,M,z=read(sys.argv[2]); C=Center(D,M); mu=z[-1]; r=arb(.03)*(D-2)/arb(1.2); d4=z[2*M:3*M]; pi=arb.pi()
if len(sys.argv)>4:
    hm=float(sys.argv[4]); H=harm(M,1); d=[arb(0)]*M
    for h,c,s in H:
        if h<=hm:
            a=sum((x*y for x,y in zip(c,d4)),arb(0)); b=sum((x*y for x,y in zip(s,d4)),arb(0)); d=[(v+a*(h*2*pi*j/M).cos()+b*(h*2*pi*j/M).sin()).mid() for j,v in enumerate(d)]
    d4=d
cols={'state':d4}
for e in sys.argv[3].split(','):
    for h in (1.5,2.5,3.5): cols[f'{h}+{e}']=[(v+arb(e)*(h*2*pi*j/M).cos()).mid() for j,v in enumerate(d4)]
T={}
for k,d in cols.items():
    S=C.series(z[:M],z[M:2*M],d,mu,2*J); T[k]=[max(abs(float((S['d4'][i][q]*r**q).mid())) for i in range(M)) for q in range(J+1)]
print(sys.argv[2],'D %.4f M %d, cut at'%(float(D),M),sys.argv[4:] or 'none','; radius 0.069 falls by 0.435 an order; 0.03 is xi^2 = %.3f'%float(r))
print('   j '+''.join(f'{k:>11}' for k in cols))
for q in range(0,J+1,max(1,J//12)): print('%4d '%q+''.join('%11.1e'%T[k][q] for k in cols))
