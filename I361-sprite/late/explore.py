import json, sys
import mpmath as mp
mp.mp.dps = 40
D = json.load(open(sys.argv[1]))
K, J = D["K"], D["J"]
w = mp.mpf(D["w"])
c = lambda p: mp.mpc(mp.mpf(p[0]), mp.mpf(p[1]))
x = {int(m): [c(p) for p in v] for m, v in D["x"].items()}
g = {int(k): [c(p) for p in v] for k, v in D["g"].items()}
a, b = (1 + 1j*w)/2, (2 + 1j*w)/2
T = [mp.mpc(1)]
for l in range(J + 3):
    T.append(T[-1]*(a + l)*(b + l)/(l + 1))
t = [abs(z) for z in T]
# q from P
P = {k: 2*g[k][1]/(1j*k*w) for k in g}
Gs = [mp.mpc(1)] + [mp.mpc(0)]*K        # e^P in eps, by n G_n = sum_m m P_m G_{n-m}
for n in range(1, K + 1):
    Gs[n] = sum(m*P.get(m, 0)*Gs[n-m] for m in range(2, n + 1, 2))/n
q = {n + 1: -1j*Gs[n] for n in range(0, K, 2)}
print("q_m exact vs late u_m(J):")
for m in sorted(x):
    u = [x[m][l]/T[l] for l in range(J + 1)]
    late = u[J]
    print(m, mp.nstr(q.get(m, 0), 6), mp.nstr(late, 6), "rel", mp.nstr(abs(late - q[m])/abs(q[m]), 3) if m in q else "")
for m in sorted(x):
    if m > 9: continue
    u = [x[m][l]/T[l] for l in range(J + 1)]
    print("m =", m, " |u(l)| l=0..12:", [mp.nstr(abs(u[l]), 4) for l in range(13)])
    print("   |u|/|q| l=0..12:", [mp.nstr(abs(u[l])/abs(q[m]), 4) for l in range(13)])
    print("   |u|/|q| l=20,50,100,200,400,800:", [mp.nstr(abs(u[l])/abs(q[m]), 4) for l in (20, 50, 100, 200, 400, 800)])
    print("   (l+1)|u-q| l=0..8,20,50,100,400,800:", [mp.nstr((l+1)*abs(u[l]-q[m]), 4) for l in list(range(9)) + [20, 50, 100, 400, 800]])
