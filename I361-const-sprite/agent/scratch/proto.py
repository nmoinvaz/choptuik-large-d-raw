from mpmath import mp, mpf, sqrt, pi
mp.dps=30
w=2*pi/mpf('1.64389375'); c=w*w/4
N=400
r=[sqrt(((m+mpf(1)/2)**2+c)*((m+1)**2+c))/(m+1) for m in range(N+5)]
t=[mpf(1)]
for m in range(N+4): t.append(t[-1]*r[m])
print('t1',t[1],'r1',r[1],'w',w, 'r mono',all(r[m+1]>=r[m] for m in range(1,N)))
def S(n,s,pmin,wf):
    return sum(wf(p,n-s-p)*t[p]*t[n-s-p] for p in range(pmin,n-s+1))/t[n]
cS=max(S(i-1,1,0,lambda p,q:mpf(1)/(p+1)) for i in range(2,N))
Ba=max(S(l,1,1,lambda p,q:mpf(2*q+1)/(p+1)) for l in range(2,N))
Bb=max(S(l,1,1,lambda p,q:mpf(1)/(p+1)) for l in range(2,N))
print(cS,Ba,Bb)
U=lambda j:S(j+1,2,1,lambda p,q:mpf(2*q+1)/(p+1))
Vp=lambda j:S(j+1,2,1,lambda p,q:mpf(1)/(p+1))
V=lambda j:S(j+1,1,1,lambda p,q:mpf(1)/(p+1))
for j in (10,11,12,20,50,100,300):
    print(j, j*j*U(j)+(w/2)*j**3*Vp(j), j*j*Vp(j), j*j*V(j))
print(max(j*j*U(j)+(w/2)*j**3*Vp(j) for j in range(10,N-5)),max(j*j*Vp(j) for j in range(10,N-5)),max(j*j*V(j) for j in range(10,N-5)))
