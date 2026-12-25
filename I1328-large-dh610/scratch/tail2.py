import sys; from tail import *
ctx.prec=500
for p in sys.argv[2:]:
    J=int(sys.argv[1]); D,M,z=read(p); C=Center(D,M); H=harm(M,1); S=C.series(z[:M],z[M:2*M],z[2*M:3*M],z[-1],2*J)
    show=[.5,1.5,2.5,3.5,4.5,5.5,7.5,10.5,M/2-.5]; print(p,'D %.3f M %d; |coefficient of d4| at order j in xi^2, by harmonic'%(float(D),M)); print('   j '+''.join(f'{h:>9}' for h in show))
    for q in range(0,J+1,max(1,J//12)):
        a=amp(H,[S['d4'][i][q] for i in range(M)]); print('%4d '%q+''.join('%9.1e'%a[h] for h in show))
