from rtser2 import *
P=sys.argv[1]; H=int(sys.argv[2]); rho=float(sys.argv[3]); ref=float(sys.argv[5]) if len(sys.argv)>5 else 1.7450264844328231
for J in [int(v) for v in sys.argv[4].split(',')]:
    s,x=start(P,H,J,rho,min(J,int(sys.argv[6]) if len(sys.argv)>6 else 4)); r,A=s.res(x); c=np.linalg.norm(A,axis=0); U,S,V=np.linalg.svd(A/c)
    i=len(S)-1; q=np.abs(V[i]/c); k=np.argsort(-q)[:3]; nm=lambda j: 'tau' if j==s.n-1 else ['d2','d3','d4'][min(2,(j%s.m)//s.n0)]+'[%d]h%g'%(j//s.m,np.concatenate([s.fr[0],s.fr[0],s.fr[1]])[j%s.m])
    y=s.newton(x); print(f'H {H} J {J} |r0| {np.abs(r).max():.0e} sv',' '.join('%.0e'%v for v in S[-6:]),'weakest:',' '.join('%s %.2f'%(nm(j),V[i][j]) for j in np.argsort(-np.abs(V[i]))[:5]),f'| Delta-ref {s.Delta(y)-ref:.2e} r {s.r:.0e} steps',' '.join(s.tr[:9]),flush=True)
