import mpmath as mp
exec(open('explore3.py').read().split("# stable manifold at P_inf")[0].replace("NT = 120","NT = 250"))
for u in (2,3,4,5,6,6.5):
    uu = mp.mpf(u)
    q = mp.fsum(x[0]*uu**j for j,x in enumerate(a)); T = mp.fsum(x[1]*uu**j for j,x in enumerate(a))
    print("u",u,"q",mp.nstr(q,8),"p",mp.nstr(1/q,6),"T",mp.nstr(T,8), " tail terms", mp.nstr(abs(a[250][0])*uu**250,3))
# radius estimates
for j in (100,150,200,250):
    print(j, mp.nstr(abs(a[j][0])**(-mp.mpf(1)/j),6), mp.nstr(abs(a[j][1])**(-mp.mpf(1)/j),6), mp.nstr(a[j][0],5), mp.nstr(a[j][1],5))
# P_0 manifold in s (conjugacy param): vector field (p,T) sigma time
Tinf = -(r-1)/(3*al)
mu = -2*al**2
def cfun(T): return -(2*al+1)*T**2 + ((al-1)*r-3*al-1)*T - r
# shifted y=(p, T-Tinf). F1 = -2 al^2 p - 2 c(T) p^2 ; F2 = 3 al^2 (T) + al(r-1) - p T(T+1)(T+r)
NP = 200
b = [(0, Tinf), (1, 0)]   # a0 = (0,Tinf), a1 = (1, tau1?) eigenvector of J for mu
# Jacobian at (0,Tinf): [[-2al^2, 0],[ -Tinf(Tinf+1)(Tinf+r), 3 al^2]]
k = -Tinf*(Tinf+1)*(Tinf+r)
# eigvec for mu: (1, x) : k*1 + 3al^2 x = mu x -> x = k/(mu-3al^2)
x1 = k/(mu - 3*al**2)
b = [(mp.mpf(0), Tinf), (mp.mpf(1), x1)]
J0 = mp.matrix([[-2*al**2, 0],[k, 3*al**2]])
for j in range(2, NP+1):
    pc=[x[0] for x in b]+[0]; Tc=[x[1] for x in b]+[0]
    n=j
    p2 = smul(pc,pc,n); T2 = smul(Tc,Tc,n); T3 = smul(T2,Tc,n); pT = smul(pc,Tc,n); pT2 = smul(pc,T2,n); pT3=smul(pc,T3,n)
    one=[1]+[0]*n
    cT = [-(2*al+1)*T2[kk] + ((al-1)*r-3*al-1)*Tc[kk] - r*one[kk] for kk in range(n+1)]
    pcT = smul(pc,cT,n); p2cT = smul(pc,pcT,n)
    F1 = [-2*al**2*pc[kk] - 2*p2cT[kk]/1 if False else -2*al**2*pc[kk] - 2*smul(pc, smul(pc,cT,n), n)[kk] for kk in range(n+1)] if j<3 else None
    F1 = [-2*al**2*pc[kk] - 2*p2cT[kk] for kk in range(n+1)]
    F2 = [3*al**2*Tc[kk] + (al*(r-1) if kk==0 else 0) - (pT3[kk] + (r+1)*pT2[kk] + r*pT[kk]) for kk in range(n+1)]
    # F includes J b_j? pc[j]=0 here so F_j excludes the J b_j part
    Rj = mp.matrix([F1[j], F2[j]])
    # linear part: J0 b_j; F_j = J0 b_j + Rj'. F1 above included -2al^2 pc[j]=0, F2: 3al^2 Tc[j]=0, and p*T.. terms involve pc[j]=0 ->excluded J's off-diag k*p_j. So Rj is the nonlinear + (linear terms of earlier) correct? 
    # NOTE: F_j = J b_j + R_j where R_j = [F(b with b_j=0)]_j minus nothing (linear part with b_j=0 gives 0): ok
    x = mp.lu_solve(j*mu*mp.eye(2) - J0, Rj)
    b.append((x[0], x[1]))
for j in (50,100,150,200):
    print("P0", j, mp.nstr(abs(b[j][0])**(-mp.mpf(1)/j),6), mp.nstr(abs(b[j][1])**(-mp.mpf(1)/j),6), mp.nstr(b[j][0],5))
for s in (0.02,0.03,0.04,0.05):
    ss=mp.mpf(s); p=mp.fsum(x[0]*ss**j for j,x in enumerate(b)); T=mp.fsum(x[1]*ss**j for j,x in enumerate(b))
    print("s",s,"p",mp.nstr(p,8),"q",mp.nstr(1/p,8),"T",mp.nstr(T,10))
