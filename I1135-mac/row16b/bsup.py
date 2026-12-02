import mpmath as mp
mp.mp.dps = 40
w = 2*mp.pi/mp.mpf('1.64389375')
om = abs(w)
r = lambda m: mp.sqrt(((m+mp.mpf(1)/2)**2 + w*w/4)*((m+1)**2 + w*w/4))/(m+1)
t1 = r(0); t2 = t1*r(1); t3 = t2*r(2)
gam = 3*(2+t1)/8
def inv(x,k):
    p = mp.mpf(1)
    for q in range(k+1): p *= 1 - (q - mp.mpf(1)/2)*x
    return 1/p
def B(x):
    cj = (2 + 2*x + om*x)/(4*(1+x))
    a_ = (gam/3*t2*(2 - 5*x + om*x)*inv(x,3) + gam/4*(2 + om*x)*(1 - 6*x)*t3*inv(x,4)
          + gam*(5+om)*t2*x*x/(1-2*x)*inv(x,3) + gam*(3+om)*t1*x/(1-x)*inv(x,2) + gam*(1+om)*inv(x,1))*cj
    b_ = (gam/3*t2*inv(x,2) + gam/4*t3*(1-5*x)*inv(x,3) + gam*t2*x/(1-x)*inv(x,2) + gam*t1*inv(x,1))
    c_ = mp.mpf(3)/8/(1+x)*(2*t1*inv(x,1) + (1-3*x)*t2*inv(x,2))
    return a_+b_+c_
print('w', w, 't', t1, t2, t3)
for J in [10, 200, 800, 1600]:
    xs = [mp.mpf(k)/(1000*J) for k in range(1001)]
    v = [B(x) for x in xs]
    print(J, 'B(0)', mp.nstr(B(0), 10), 'B(1/J)', mp.nstr(B(mp.mpf(1)/J), 10), 'max', mp.nstr(max(v), 10), 'argmax', v.index(max(v)))
