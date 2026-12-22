"""fwd_check.py --M=M USTAR: the flow bound x at the end point u*, by a second route.
n0_flow.sweep integrates the rows of Phi(z_end, s) backward with the integrals as extra unknowns. Here the fundamental matrix X(s) is integrated
forward on each of many short panels (scipy DOP853), Phi over a panel is X(b) X(s)^-1 by a linear solve at Gauss nodes, the panels are multiplied together,
and the integral is a composite Gauss sum. One X over the whole path cannot be inverted (condition number 5e17 at M = 1).
Shared: the model (Inner.A, the forcing, the data). Not shared: the integrator, the direction, the quadrature."""
import json, os, sys, time
sys.path.insert(0, os.getcwd())
ust = float([a for a in sys.argv[1:] if not a.startswith("--")][0])
sys.argv = [sys.argv[0]] + [a for a in sys.argv[1:] if a.startswith("--")]
import math
import numpy as np
from scipy.integrate import solve_ivp
import n0_flow as F

t0 = time.time(); NY, NO, NE = F.NY, F.NO, F.NE
lead = F.NH.lead(); Z = ust / math.cos(F.KAPPA)
fo = F.NH.sampled_forcing(F.NI.INNER, F.BN.omega(), Z, F.KAPPA)
inn = F.Inner(ust, F.Z0); ds, dt = F.data_vectors(inn, lead, fo); xth = 2 * fo["T_F"] + lead["delta_vt"]
T1, T = inn.T1, inn.T1 + inn.T2


def rhs(tau, y):
    return ((inn.A(tau) @ y.reshape(NY, NY)) * inn.zdz(tau)[1]).ravel()


gx, gw = np.polynomial.legendre.leggauss(6)
edges = []
for a, b, panels in ((0.0, T1, 60 if F.M == 1 else 110), (T1, T, 25 if F.M == 1 else 40)):
    # panels follow |z|: equal steps in log z on the ray, in the angle on the arc
    if a == 0.0:
        r = inn.z0 * (ust / inn.z0) ** (np.arange(panels + 1) / panels); e = inn.Ua - 1 / r; e[0], e[-1] = a, b
        # near z0 the fast term 1/(2 z^2) turns the panel's own matrix: at most 6 units of tau (= of 1/|z|) a panel
        e = np.concatenate([np.linspace(e[i], e[i + 1], max(2, int((e[i + 1] - e[i]) / 6) + 2))[:-1] for i in range(panels)] + [[b]])
    else:
        e = np.linspace(a, b, panels + 1); e[0] = a + 1e-11      # Inner.zdz takes tau = T1 as the ray, whose dz/dtau differs from the arc's
    edges += list(zip(e[:-1], e[1:]))
PT = np.eye(NY, dtype=complex); xs = np.zeros(NY); xt = np.zeros(NY); cond = 0.0; TT = []
for a, b in reversed(edges):                          # PT = Phi(z_end, z(b)); the panel's matrix is integrated forward from a
    t = (a + b) / 2 + (b - a) / 2 * gx; w = (b - a) / 2 * gw
    s = solve_ivp(rhs, (a, b), np.eye(NY, dtype=complex).ravel(), method="DOP853", t_eval=np.append(t, b), rtol=1e-10, atol=1e-14)
    assert s.success; XB = s.y[:, -1].reshape(NY, NY)
    for i in range(len(t)):
        X = s.y[:, i].reshape(NY, NY); cond = max(cond, np.linalg.cond(X)); z, dz = inn.zdz(t[i])
        P = np.abs(PT @ np.linalg.solve(X.T, XB.T).T)
        f = np.array([0.0] * NO + [fo["R_phi"] / abs(z)] * NO + [fo["R_C"]] * NE) + inn.Bv(t[i]).sum(axis=1) * xth
        xs += w[i] * abs(dz) * (P @ f); xt += w[i] * abs(dz) * (P @ inn.ftrue(t[i]))
    PT = PT @ XB; TT += list(t)
xs += np.abs(PT) @ ds; xt += np.abs(PT) @ dt
assert cond < 1e10, cond
act = np.abs(np.array(inn.state(T)[1])); no = slice(NO, 2 * NO); a = act[no].sum() / ust
print(json.dumps(dict(M=F.M, ustar=ust, actual_sum=a, x_sum_sup=xs[no].sum() / ust, x_sum_true=xt[no].sum() / ust, f_sup=xs[no].sum() / act[no].sum(), f_true=xt[no].sum() / act[no].sum(), max_cond=cond, nodes=len(TT), sec=round(time.time() - t0, 1))))
