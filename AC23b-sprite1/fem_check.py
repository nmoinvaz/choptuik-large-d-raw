"""Independent eigenvalue check by P1 finite elements on a geometric grid, for the profile tables of ks_det.py.
Problem: -(w psi')' - w V psi = -2 lam w psi on (0, L), psi(L) = 0 (the weight is Gaussian: the tail beyond L = 12 weighs e^-72),
natural condition at 0. Shares with ks_det.py only the table of S0 (sp_bvp2's Taylor segments); the eigenproblem is solved as a
sparse symmetric generalized eigenvalue problem by shift-invert.
   python3 fem_check.py TABLE.json ratio sigma1 [sigma2 ...]"""
import sys, json, math
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as sla
sys.path.insert(0, '/home/sprite/wac23b/solver/harmony/brownian')
import ks_det as K
T = K.load(sys.argv[1]); ratio = float(sys.argv[2]); sigmas = [float(s) for s in sys.argv[3:]]
det = K.Det(T)
D, N = det.D, det.N
# S0, S0' and E(x) = int_0^x (S0 - 1) t dt on the table: outward segments up to xm, inward segments (reversed) beyond
segs = []                                            # (x_left, x_right, coefficients in tau from the left end)
for (xj, h, ah) in det.out:
    segs.append((xj, xj + h, ah, 1))
for (xl, hr, ar) in det._rev_inn():                  # outward through the inward table: coefficients about the left end
    segs.append((xl, xl + hr, ar, 1))
segs.sort(key=lambda s: s[0])
x1 = det.x1
# centre piece [0, x1]: S0 = sum c_j x^(2j), c from the table (unscaled): ĉ_j = c_j x1^(2j)
cen = det.c
def S_cen(x):
    t = (x/x1)**2
    S = sum(cen[j]*t**j for j in range(len(cen)))
    dS = sum(cen[j]*2*j*t**j for j in range(1, len(cen)))/x
    return S, dS
def E_cen(x):                                         # int_0^x (S - 1) t dt
    t = (x/x1)**2
    return x1*x1*sum(cen[j]*t**(j + 1)/(2*j + 2) for j in range(len(cen))) - x*x/2
lefts = np.array([s[0] for s in segs])
Ecum = np.zeros(len(segs) + 1)
Ecum[0] = E_cen(x1)
for i, (a, b, ah, _) in enumerate(segs):             # exact integral over each Taylor segment
    h = b - a
    tau = np.linspace(0, 1, 2)
    # int_a^b (S - 1) x dx = h * int_0^1 (sum ah tau^k - 1)(a + h tau) dtau
    val = sum(ah[k]*(a/(k + 1) + h/(k + 2)) for k in range(len(ah))) - (a + h/2)
    Ecum[i + 1] = Ecum[i] + h*val
def prof(x):
    """S0, S0', E at x (arrays)."""
    x = np.asarray(x, float)
    S = np.zeros_like(x); dS = np.zeros_like(x); E = np.zeros_like(x)
    m0 = x <= x1
    if m0.any():
        for i in np.nonzero(m0)[0]:
            S[i], dS[i] = S_cen(x[i]); E[i] = E_cen(x[i])
    idx = np.searchsorted(lefts, x, side='right') - 1
    for i in np.nonzero(~m0)[0]:
        a, b, ah, _ = segs[idx[i]]
        h = b - a
        tau = (x[i] - a)/h
        S[i] = sum(ah[k]*tau**k for k in range(len(ah)))
        dS[i] = sum(k*ah[k]*tau**(k - 1) for k in range(1, len(ah)))/h
        E[i] = Ecum[idx[i]] + h*(sum(ah[k]*(a*tau**(k + 1)/(k + 1) + h*tau**(k + 2)/(k + 2)) for k in range(len(ah))) - (a*tau + h*tau*tau/2))
    return S, dS, E
L = 12.0
xs = [0.0]; x = 1e-5/math.sqrt(max(1.0, float(arb_S0))) if False else 2e-6
xs.append(x)
while x < L:
    x *= ratio
    xs.append(min(x, L))
xs = np.array(xs)
n = len(xs) - 1
g, gw = np.polynomial.legendre.leggauss(4)
rows, cols, vA, vC, vB = [], [], [], [], []
for e in range(n):
    a, b = xs[e], xs[e + 1]
    h = b - a
    xq = a + 0.5*h*(g + 1); wq = 0.5*h*gw
    S, dS, E = prof(xq)
    w = xq**(D + 1)*np.exp(E)
    V = 2*D*S + xq*dS - 2
    phi = np.array([(b - xq)/h, (xq - a)/h]); dphi = np.array([-1/h, 1/h])
    for i in range(2):
        for j in range(2):
            rows.append(e + i); cols.append(e + j)
            vA.append(np.sum(wq*w)*dphi[i]*dphi[j])
            vC.append(np.sum(wq*w*V*phi[i]*phi[j]))
            vB.append(np.sum(wq*w*phi[i]*phi[j]))
A = sp.csc_matrix((vA, (rows, cols)), shape=(n + 1, n + 1))[:n, :n]
C = sp.csc_matrix((vC, (rows, cols)), shape=(n + 1, n + 1))[:n, :n]
B = sp.csc_matrix((vB, (rows, cols)), shape=(n + 1, n + 1))[:n, :n]
Kmat = (-A + C).tocsc()
res = []
for sg in sigmas:
    mu = sla.eigsh(Kmat, k=4, M=B, sigma=2*sg, which='LM', return_eigenvectors=False)
    res.append((sg, sorted(mu/2, reverse=True)))
print(json.dumps(dict(table=sys.argv[1].split('/')[-1], nodes=n + 1, ratio=ratio, near={str(s): [round(float(v), 6) for v in r] for s, r in res})))
