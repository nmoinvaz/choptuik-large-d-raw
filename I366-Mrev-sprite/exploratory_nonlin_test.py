# exploratory (not part of the repository): a finite-amplitude planted test of the half-ball claim on one ray of chain C
import sys, os, math, time
sys.path.insert(0, os.path.expanduser("~/w366m/solver/proof"))
THETA = float(sys.argv[1]); FINAL = float(sys.argv[2]) if len(sys.argv) > 2 else 0.3
sys.argv = [sys.argv[0], "run", "--dps=40"]
import numpy as np
import mpmath as mp
import b1_ustar_M_routes as R
import b1_ustar_M_rev as V
from flint import arb, ctx
mp.mp.dps = 40
U = mp.mpf("0.012996"); S0 = mp.mpf("0.0089") * mp.cos(mp.mpf("0.3")); C = mp.mpf("0.20357109715692118")
th = mp.mpf(THETA)
g = U * mp.exp(-C * th)
sysm = R.System(70.0)
zs = S0 * mp.exp(1j * th)
y0 = sysm.series_state(zs)
# linear flow matrix at theta for the direction (numpy, double)
import b5_bounds as BB
rep = BB.inner_rep("0.139", 12, "2e-6", "1e-6")
w, P, Q, Cc = V.np_series(rep)
from scipy.integrate import solve_ivp
cP, cC = 0.5, 0.01
e = np.exp(1j * THETA)
def A(rho):
    M, y = V.numeric_jacobian(w, P, Q, Cc, rho * e)
    return M
sol = solve_ivp(lambda r, v: (e * (A(r) @ v.reshape(7, 7))).ravel(), (float(S0), float(g)), np.eye(7, dtype=complex).ravel(), method="DOP853", rtol=1e-9, atol=1e-14)
Phi = sol.y[:, -1].reshape(7, 7)
om = lambda r: np.array([cP * r, cP * r, r, r, cC * r, cC * r, cC * r])
a0, a1 = om(float(S0)), om(float(g))
rows = [sum(abs(Phi[i, j]) * a0[j] for j in range(7)) / a1[i] for i in range(7)]
i_star = int(np.argmax(rows)); AN = rows[i_star]
N0 = FINAL / AN
delta = [N0 * a0[j] * np.exp(-1j * np.angle(Phi[i_star, j])) for j in range(7)]
print("theta", THETA, "linear A_N", AN, "ln", math.log(AN), "N0", N0, flush=True)
def integrate(y):
    zf, dzf = R.make_leg("ray", theta=th, ra=S0, rb=g)
    nst = R.nsteps(zf, 0.25)
    f = lambda s, yy: [v * dzf(s) for v in sysm.rates(zf(s), yy)]
    H = mp.mpf(1) / nst
    for i in range(nst):
        y, err = R.bs_step(f, mp.mpf(i) * H, y, H)
    return y
t0 = time.time()
yb = integrate(list(y0))
print("base done", time.time() - t0, flush=True)
yp = integrate([a + mp.mpc(d) for a, d in zip(y0, delta)])
print("perturbed done", time.time() - t0, flush=True)
dY = [complex(b - a) for a, b in zip(yb, yp)]
# N-norm at the end: u_P/(cP rho), u_F = |dPhi|/rho / 1, u_C/(cC rho)
rho = float(g)
Nend = max(abs(dY[0]) / (cP * rho), abs(dY[1]) / (cP * rho), abs(dY[2]) / rho, abs(dY[3]) / rho, abs(dY[4]) / (cC * rho), abs(dY[5]) / (cC * rho), abs(dY[6]) / (cC * rho))
print("finite-amplitude N_end", Nend, "predicted linear", FINAL, "ratio", Nend / FINAL)
