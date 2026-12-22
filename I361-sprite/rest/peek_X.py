import json, sys, mpmath as mp
sys.path.insert(0,'.')
mp.mp.dps=40
w=2*mp.pi/mp.mpf("1.64389375")
d=json.load(open('/home/sprite/out361c/dump_K11_J800.json'))
J=d['J']
a=(1+1j*w)/2; b=(2+1j*w)/2
a=mp.mpc(0.5,w/2); b=mp.mpc(1,w/2)
t=[mp.mpf(1)]
for l in range(J+1):
    t.append(t[-1]*abs((l+a)*(l+b)/(l+1)))
print('t1',t[1])
cx=lambda q: mp.mpc(mp.mpf(q[0]),mp.mpf(q[1]))
for nu in range(3,12,2):
    X=[cx(q) for q in d[str(nu)]['X']]
    m=nu-2
    r=[abs(X[l])/t[l] for l in range(len(X))]
    mx=max(r); lm=r.index(mx)
    print(m, 'X_m=sup|x|/t', mp.nstr(mx,6),'at l',lm,' late(l=J)',mp.nstr(r[-1],6),' x_0',mp.nstr(abs(X[0]),6))
