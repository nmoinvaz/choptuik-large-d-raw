import mpmath as mp
mp.mp.dps = 60
al = mp.mpf(1)/5
r = mp.mpf("1.0794043933145569197958924")
g = 1+2*al
# P_s in (W,Z)
R1 = mp.sqrt(g**2*(r-3)**2 - 2*g*(3*r**2-6*r+7) + (9*r**2-14*r+9))
W0 = (g**2*r + (g+1)*R1 - 3*g**2 - 2*g*r + 10*g - 3*r - 3)/(4*(g-1)**2)
Z0 = (g**2*r + (g-3)*R1 - 3*g**2 - 6*g*r + 6*g + 9*r - 7)/(4*(g-1)**2)
S0, T0 = (W0-Z0)/2, (W0+Z0)/2
q0 = S0**2
print("S0,T0,q0", S0, T0, q0)
def c(T): return -(2*al+1)*T**2 + ((al-1)*r - 3*al - 1)*T - r
def Fq(q,T): return 2*q*(al**2*q + c(T))
def FT(q,T): return q*(3*al**2*T + al*(r-1)) - T*(T+1)*(T+r)
print("F at Ps", Fq(q0,T0), FT(q0,T0))
J = mp.matrix(2,2)
J[0,0] = mp.diff(lambda x: Fq(x,T0), q0); J[0,1] = mp.diff(lambda x: Fq(q0,x), T0)
J[1,0] = mp.diff(lambda x: FT(x,T0), q0); J[1,1] = mp.diff(lambda x: FT(q0,x), T0)
E, V = mp.eig(J)
print("eig", E)
# series manifold
def smul(x,y,n): return [mp.fsum(x[i]*y[k-i] for i in range(k+1)) for k in range(n+1)]
ia = 0 if abs(E[0])<abs(E[1]) else 1
la = mp.re(E[ia]); v = [mp.re(V[0,ia]), mp.re(V[1,ia])]
print("la", la, "v", v)
# normalise so that q-component = 1
sc = v[0]
NT = 120
a = [(q0,T0), (v[0]/sc, v[1]/sc)]
for j in range(2, NT+1):
    qc=[x[0] for x in a]+[0]; Tc=[x[1] for x in a]+[0]
    # F nonlinear part R: Fq = 2 q (al^2 q + c(T)); quadratic terms in the shift
    # compute full F(a) series to order j with a_j=0 and subtract J a_j contributions
    n=j
    q2 = smul(qc,qc,n); qT = smul(qc,Tc,n); T2 = smul(Tc,Tc,n); qT2 = smul(qc,T2,n)
    T3 = smul(T2,Tc,n)
    one=[1]+[0]*n
    cT = [-(2*al+1)*T2[k] + ((al-1)*r-3*al-1)*Tc[k] - r*one[k] for k in range(n+1)]
    qcT = smul(qc,cT,n)
    Fq_s = [2*(al**2*q2[k] + qcT[k]) for k in range(n+1)]
    FT_s = [3*al**2*qT[k] + al*(r-1)*qc[k] - (T3[k] + (r+1)*T2[k] + r*Tc[k]) for k in range(n+1)]
    Rj = mp.matrix([Fq_s[j], FT_s[j]])   # with a_j = 0 included: F_j excluding J a_j
    # F_j(a with a_j) = J a_j + Rj ; invariance: j la a_j = J a_j + Rj
    x = mp.lu_solve(j*la*mp.eye(2) - J, Rj)
    a.append((x[0], x[1]))
nq = [abs(x[0]) for x in a]; nT=[abs(x[1]) for x in a]
for j in (20,40,60,80,100,120):
    print(j, mp.nstr(nq[j]**(-mp.mpf(1)/j),6), mp.nstr(nT[j]**(-mp.mpf(1)/j),6), mp.nstr(nq[j],5), mp.nstr(nT[j],5))
print("a_j sample", [mp.nstr(x[0],6) for x in a[:8]])
# stable manifold at P_inf: tau(p)
Tinf = -(r-1)/(3*al)
t=[Tinf]
for j in range(1,NT+1):
    n=j
    tc=t+[0]
    t2=smul(tc,tc,n)
    # T(T+1)(T+r) = T^3 + (r+1)T^2 + r T
    t3=smul(t2,tc,n)
    cT = [-(2*al+1)*t2[k] + ((al-1)*r-3*al-1)*tc[k] - (r if k==0 else 0) for k in range(n+1)]
    # tau'(p) * (-2p)(al^2 + c p) = 3 al^2 tau + al (r-1) - p tau (tau+1)(tau+r)
    # coefficient j of LHS: -2 * [p tau' (al^2 + c p)]_j ;  p tau' coefficients: k t_k
    ptau = [k*tc[k] for k in range(n+1)]
    # (al^2 + c(tau) p) series
    cp = [al**2*(1 if k==0 else 0) + (cT[k-1] if k>=1 else 0) for k in range(n+1)]
    lhs_full = smul(ptau, cp, n)
    # unknown t_j enters lhs via j t_j al^2 (k=j, cp0 = al^2); and rhs via 3 al^2 t_j
    # set tc[j]=0 in the computation above (t has length j) so tc[j]=0 -> ok
    rhs = [3*al**2*tc[k] + (al*(r-1) if k==0 else 0) - (t3[k-1] + (r+1)*t2[k-1] + r*tc[k-1] if k>=1 else 0) for k in range(n+1)]
    # equation: -2*lhs_full[j] = rhs[j]  with t_j unknown: -2*(j t_j al^2 + lhs0) = 3 al^2 t_j + rhs0
    lhs0 = lhs_full[j]; rhs0 = rhs[j]
    tj = (-2*lhs0 - rhs0)/(2*j*al**2 + 3*al**2)
    t.append(tj)
for j in (20,40,60,80,100,120):
    print("inf", j, mp.nstr(abs(t[j])**(-mp.mpf(1)/j),6), mp.nstr(t[j],5))
print("t[:5]", [mp.nstr(x,8) for x in t[:5]], "p_s", 1/q0)
# check tau(p) at p_s vs T0 ?
