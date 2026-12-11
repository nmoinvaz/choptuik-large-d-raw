"""Step 3: true quantities (my own long series, mpmath, non-validated) against the code's bounds.
Usage: bounds_test.py [series.json]"""
import sys, json
import mpmath as mp
mp.mp.dps = 130

S = json.load(open(sys.argv[1] if len(sys.argv) > 1 else 'REVIEW_OUT/runs/my_series_rc.json'))
CODE = json.load(open('REVIEW_OUT/runs/code_internal.json'))
r = mp.mpf(S['r'])
al = mp.mpf(1)/5
c2, c1, c0 = -(2*al + 1), (al - 1)*r - 3*al - 1, -r


def L(a): return [mp.mpf(x) for x in a]


def pmul(a, b, deg=None):
    n = len(a) + len(b) - 1 if deg is None else min(len(a) + len(b) - 1, deg + 1)
    out = [mp.mpf(0)]*n
    for i, x in enumerate(a):
        if x == 0:
            continue
        for j, y in enumerate(b):
            if i + j >= n:
                break
            out[i + j] += x*y
    return out


def padd(*ps):
    n = max(len(p) for p in ps)
    out = [mp.mpf(0)]*n
    for p in ps:
        for i, x in enumerate(p):
            out[i] += x
    return out


def pscale(a, c): return [c*x for x in a]


def const(c, n=1): return [mp.mpf(c)] + [mp.mpf(0)]*(n - 1)


def lnorm(a, R, theta=1, lo=0, hi=None):
    hi = len(a) - 1 if hi is None else hi
    return mp.fsum(abs(a[j])*R**j for j in range(lo, hi + 1))


def inorm_theta(B, th):
    """induced norm of a 2x2 matrix [[B11,B12],[B21,B22]] for |x1| + th |x2|"""
    return max(abs(B[0][0]) + th*abs(B[1][0]), abs(B[0][1])/th + abs(B[1][1]))


def inv2(m11, m12, m21, m22):
    d = m11*m22 - m12*m21
    return [[m22/d, -m12/d], [-m21/d, m11/d]]


def fmt(x, n=5): return mp.nstr(x, n)


report = {}

# ------------------------------------------------------------------------------------------- slow side (P_s)
NT, R, th = 600, mp.mpf(28)/5, mp.mpf(100)
A = [L(S['A'][0]), L(S['A'][1])]
qs, Ts = [mp.mpf(x) for x in S['xeq']]
mu = mp.mpf(S['mu'])
J = [[mp.mpf(S['J'][i][j]) for j in range(2)] for i in range(2)]
P1, P2 = A[0][:NT + 1], A[1][:NT + 1]
Q = [qs + P1[0]] + P1[1:]
X = [Ts + P2[0]] + P2[1:]
n1, n2 = lnorm(P1, R), lnorm(P2, R)
JN = inorm_theta(J, th)
# M: true max over j > NT of the induced norm of (j mu - J)^-1, scan j = NT+1 .. NT+200
Mtrue = max(inorm_theta(inv2(j*mu - J[0][0], -J[0][1], -J[1][0], j*mu - J[1][1]), th) for j in range(NT + 1, NT + 201))
Mbound_formula = 1/((NT + 1)*abs(mu) - JN)
# E
QQ = pmul(Q, Q); QX = pmul(Q, X); X2 = pmul(X, X); X3 = pmul(X2, X); QX2 = pmul(Q, X2)
Fq = padd(pscale(QQ, 2*al*al), pscale(QX2, 2*c2), pscale(QX, 2*c1), pscale(Q, 2*c0))
FT = padd(pscale(QX, 3*al*al), pscale(Q, al*(r - 1)), pscale(X3, -1), pscale(X2, -(r + 1)), pscale(X, -r))
Enorm = mp.fsum((abs(Fq[j]) if j < len(Fq) else 0)*R**j + th*(abs(FT[j]) if j < len(FT) else 0)*R**j for j in range(NT + 1, max(len(Fq), len(FT))))
# also: the low orders of F(x_eq + P) - (J P) must vanish up to NT: residual of the truncated recursion
res_low = max(max(abs(Fq[j] - (J[0][0]*P1[j] + J[0][1]*P2[j])) for j in range(1, NT + 1)),
              max(abs(FT[j] - (J[1][0]*P1[j] + J[1][1]*P2[j]) - 0) for j in range(1, NT + 1)))
# the recursion: F(x_eq+P)_j = mu j a_j for j <= NT
res_rec = max(max(abs(Fq[j] - mu*j*P1[j]) for j in range(1, NT + 1)), max(abs(FT[j] - mu*j*P2[j]) for j in range(1, NT + 1)))
# Lipschitz at h = 0: derivative of N at P as multiplication operators
dN11 = padd(pscale(Q, 4*al*al), pscale(X2, 2*c2), pscale(X, 2*c1))
dN11[0] += 2*c0 - J[0][0]
dN12 = padd(pscale(QX, 4*c2), pscale(Q, 2*c1))
dN12[0] -= J[0][1]
dN21 = pscale(X, 3*al*al)
dN21[0] += al*(r - 1) - J[1][0]
dN22 = padd(pscale(Q, 3*al*al), pscale(X2, -3), pscale(X, -2*(r + 1)))
dN22[0] += -r - J[1][1]
for nm, d in (("dN11", dN11), ("dN12", dN12), ("dN21", dN21), ("dN22", dN22)):
    print("  const term of", nm, fmt(d[0]), "(must be ~0)")
nn = lambda d: lnorm(d, R, lo=1)
L0 = max(nn(dN11) + th*nn(dN21), (nn(dN12) + th*nn(dN22))/th)
# true tail norm
delta_true = mp.fsum((abs(A[0][j]) + th*abs(A[1][j]))*R**j for j in range(NT + 1, len(A[0])))
tail_above_2NT = mp.fsum((abs(A[0][j]) + th*abs(A[1][j]))*R**j for j in range(2*NT + 1, len(A[0])))
cs = CODE['s']['bounds']
rows = [("n1", n1, cs['n1']), ("n2", n2, cs['n2']), ("||J||_theta", JN, CODE['s']['JN']),
        ("M (true max_j>NT of ||(j mu-J)^-1||)", Mtrue, cs['Mtail']),
        ("M (formula 1/((NT+1)|mu|-||J||))", Mbound_formula, cs['Mtail']),
        ("E_norm", Enorm, cs['Enorm']), ("Lipschitz (derivative norm at h=0)", L0, cs['Lth']),
        ("delta (true tail ||h||_R)", delta_true, cs['delta'])]
print("=== slow side P_s: NT 600, R 5.6, theta 100, r =", S['r'])
print(f"{'quantity':45s} {'mine (true)':>14s} {'code bound':>14s} {'bound/true':>11s}")
for nm, t, c in rows:
    print(f"{nm:45s} {fmt(t,8):>14s} {c[:12]:>14s} {fmt(mp.mpf(c)/t,6):>11s}")
print("recursion residual max_j<=NT |F(x_eq+P)_j - mu j a_j| =", fmt(res_rec), "; tail of true series beyond 2NT:", fmt(tail_above_2NT))
print("kappa_true = M_true*L0 =", fmt(Mtrue*L0), " code kappa", cs['kappa_c'][:8], " 2*M*E =", fmt(2*Mtrue*Enorm), "(delta_true must be <= code delta)")
report['s'] = dict(n1=n1, n2=n2, JN=JN, M=Mtrue, E=Enorm, L=L0, delta=delta_true)

# ------------------------------------------------------------------------------------------- P_0 side
NT0, R0, th0 = 500, mp.mpf(36)/1000, mp.mpf(1)
A0 = [L(S['A0'][0]), L(S['A0'][1])]
Ts0 = mp.mpf(S['xeq0'][1])
mu0 = mp.mpf(S['mu0'])
J0 = [[mp.mpf(S['J0'][i][j]) for j in range(2)] for i in range(2)]
p1, p2 = A0[0][:NT0 + 1], A0[1][:NT0 + 1]
Xp = [Ts0 + p2[0]] + p2[1:]
Pp = p1
n10, n20 = lnorm(p1, R0), lnorm(p2, R0)
JN0 = inorm_theta(J0, th0)
M0true = max(inorm_theta(inv2(j*mu0 - J0[0][0], -J0[0][1], -J0[1][0], j*mu0 - J0[1][1]), th0) for j in range(NT0 + 1, NT0 + 201))
M0formula = 1/((NT0 + 1)*abs(mu0) - JN0)
PP = pmul(Pp, Pp); PPX = pmul(PP, Xp); X2p = pmul(Xp, Xp); PPX2 = pmul(PP, X2p); PX = pmul(Pp, Xp); PX2 = pmul(Pp, X2p); X3p = pmul(X2p, Xp); PX3 = pmul(Pp, X3p)
Fp = padd(pscale(Pp, -2*al*al), pscale(PPX2, -2*c2), pscale(PPX, -2*c1), pscale(PP, -2*c0))
FTp = padd(pscale(Xp, 3*al*al), const(al*(r - 1)), pscale(PX3, -1), pscale(PX2, -(r + 1)), pscale(PX, -r))
E0 = mp.fsum((abs(Fp[j]) if j < len(Fp) else 0)*R0**j + th0*(abs(FTp[j]) if j < len(FTp) else 0)*R0**j for j in range(NT0 + 1, max(len(Fp), len(FTp))))
res_rec0 = max(max(abs(Fp[j] - mu0*j*p1[j])/(abs(mu0*j*p1[j]) + abs(Fp[j]) + mp.mpf(10)**-300) for j in range(1, NT0 + 1)), max(abs(FTp[j] - mu0*j*p2[j])/(abs(mu0*j*p2[j]) + abs(FTp[j]) + mp.mpf(10)**-300) for j in range(1, NT0 + 1)))
cX = padd(pscale(X2p, c2), pscale(Xp, c1), const(c0))          # c(T)
dcX = padd(pscale(Xp, 2*c2), const(c1))                          # c'(T)
d11 = pscale(pmul(cX, Pp), -4)                                   # dFp/dp - J00 (constant cancels)
d12 = pscale(pmul(dcX, PP), -2)
d21 = padd(pscale(padd(X3p, pscale(X2p, r + 1), pscale(Xp, r)), -1))   # -X(X+1)(X+r) + const
d21[0] += Ts0*(Ts0 + 1)*(Ts0 + r) - 0
d22 = pscale(pmul(Pp, padd(pscale(X2p, 3), pscale(Xp, 2*(r + 1)), const(r))), -1)
for nm, d in (("d12", d12), ("d21", d21)):
    print("  const term of", nm, fmt(d[0]))
nn0 = lambda d: lnorm(d, R0, lo=1)
L00 = max(nn0(d11) + th0*nn0(d21), (nn0(d12) + th0*nn0(d22))/th0)
delta0_true = mp.fsum((abs(A0[0][j]) + th0*abs(A0[1][j]))*R0**j for j in range(NT0 + 1, len(A0[0])))
tail02 = mp.fsum((abs(A0[0][j]) + th0*abs(A0[1][j]))*R0**j for j in range(2*NT0 + 1, len(A0[0])))
c0b = CODE['0']['bounds']
rows0 = [("n1", n10, c0b['n1']), ("n2", n20, c0b['n2']), ("||J||_theta", JN0, CODE['0']['JN']),
         ("M (true max_j>NT of ||(j mu-J)^-1||)", M0true, c0b['Mtail']), ("M (formula)", M0formula, c0b['Mtail']),
         ("E_norm", E0, c0b['Enorm']), ("Lipschitz (derivative norm at h=0)", L00, c0b['Lth']),
         ("delta (true tail ||h||_R)", delta0_true, c0b['delta'])]
print("=== P_0 side: NT 500, R 0.036, theta 1")
print(f"{'quantity':45s} {'mine (true)':>14s} {'code bound':>14s} {'bound/true':>11s}")
for nm, t, c in rows0:
    print(f"{nm:45s} {fmt(t,8):>14s} {c[:12]:>14s} {fmt(mp.mpf(c)/t,6):>11s}")
print("recursion residual (relative)", fmt(res_rec0), "; tail beyond 2NT", fmt(tail02))
report['0'] = dict(delta=delta0_true)

# ------------------------------------------------------------------------------------------- G, epsilon, B
um = mp.mpf(28)/5
sc = mp.mpf(json.load(open('REVIEW_OUT/runs/centre.json'))['s'])


def ev(a, u, n): return mp.polyval(a[:n + 1][::-1], u)


def Gtrue_trunc(s, ntS, nt0):
    q1 = qs + ev(A[0], um, ntS); T1 = Ts + ev(A[1], um, ntS)
    p0 = ev(A0[0], s, nt0); T0 = Ts0 + ev(A0[1], s, nt0)
    return (p0 - 1/q1, T0 - T1), q1, T1, p0, T0


Gfull, q1, T1, p0, T0 = Gtrue_trunc(sc, len(A[0]) - 1, len(A0[0]) - 1)
G0v, q1t, T1t, p0t, T0t = Gtrue_trunc(sc, NT, NT0)
eps = (Gfull[0] - G0v[0], Gfull[1] - G0v[1])
Bcode = (mp.mpf('2.12e-59'), mp.mpf('4.69e-58'))
print("=== epsilon = G_true - G0 at (r_c, s_c), from my series (slow 1500, P0 1250 terms) vs B (printed, rounded up)")
print("eps1 =", fmt(eps[0]), " B1 = 2.12e-59  margin B1/|eps1| =", fmt(Bcode[0]/abs(eps[0])))
print("eps2 =", fmt(eps[1]), " B2 = 4.69e-58  margin B2/|eps2| =", fmt(Bcode[1]/abs(eps[1])))
print("q_1(u_m) =", fmt(q1, 12), " p_0(s_c) =", fmt(p0, 12), " T_1 =", fmt(T1, 12))
print("components: P_s tail in T at u_m:", fmt(T1 - T1t), " P_s tail in q:", fmt(q1 - q1t), " P0 tail p:", fmt(p0 - p0t), " P0 tail T:", fmt(T0 - T0t))
json.dump(dict(eps=[mp.nstr(e, 20) for e in eps]), open('REVIEW_OUT/runs/eps.json', 'w'))

json.dump(dict(r=S['r'],
  s=dict(n1=mp.nstr(n1,20),n2=mp.nstr(n2,20),JN=mp.nstr(JN,20),M=mp.nstr(Mtrue,20),E=mp.nstr(Enorm,20),L=mp.nstr(L0,20),delta=mp.nstr(delta_true,20)),
  p0=dict(n1=mp.nstr(n10,20),n2=mp.nstr(n20,20),JN=mp.nstr(JN0,20),M=mp.nstr(M0true,20),E=mp.nstr(E0,20),L=mp.nstr(L00,20),delta=mp.nstr(delta0_true,20)),
  eps=[mp.nstr(e,20) for e in eps]), open(sys.argv[2] if len(sys.argv)>2 else 'REVIEW_OUT/runs/true_values_rc.json','w'), indent=1)
