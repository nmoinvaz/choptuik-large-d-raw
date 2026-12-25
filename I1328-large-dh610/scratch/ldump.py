from tail import *
ctx.prec=300; L=open('log/dump_c12.txt').read().strip().split('\n'); f=lambda s: arb(s.split('|')[0])+arb(s.split('|')[1]); R=[[f(x) for x in l.split()] for l in L]
D,M,z=read('st/n_100_qd.rts'); n=len(R)//3; H1=harm(M,1); H0=harm(M,0)
print('n',n,'value',['%.0e'%float(x) for x in R[-1]])
for k in list(range(4))+list(range(n-6,n)):
    q,c,d=R[3*k:3*k+3]
    a=amp(H1,q[2*M:3*M]); b=amp(H0,q[:M]); print(k,'d4',{h:'%.0e'%v for h,v in a.items() if v>1e-2*max(a.values())},'max %.0e d2 %.0e mu %.0e'%(max(a.values()),max(b.values()),float(q[-1])))
    print('   jvp-fd rel %.0e'%(max(abs(float(x-y)) for x,y in zip(c,d))/max(abs(float(x)) for x in c)), ['%.0e'%float(x) for x in c[:8]],'..',['%.0e'%float(x) for x in c[-4:]])
A=arb_mat([[R[3*j+1][i] for j in range(n)] for i in range(M)]); y=A.solve(arb_mat([[-x] for x in R[-1]])); print('step',['%.0e'%float(x) for x in y.entries()])
# compare: python series value
C=Center(D,M); S=C.series(z[:M],z[M:2*M],z[2*M:3*M],z[-1],24); v=[S['d4'][i][12] for i in range(M)]; 
print('py value',['%.0e'%amp(H1,v)[h] for h in (.5,1.5,2.5,3.5,14.5,15.5)], 'rust pair', ['%.0e'%(math.hypot(float(R[-1][2*i]),float(R[-1][2*i+1]))) for i in (0,1,2,3,14,15)])
