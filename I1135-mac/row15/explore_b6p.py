import numpy as np
from scipy.integrate import solve_ivp
t0 = 0.5
ell = lambda t: 1/((1-t)*(2-t))
def W(n, QR, ts=1e-7):
    # w0 = 1, Q = 1, R = QR; series start
    u0 = QR*ts/(n/2+1); w0 = 1 + QR*ts**2/(2*(n/2+1))
    f = lambda t, y: [-(n*ell(t)/t)*y[0] + QR*y[1], y[0]]
    sol = solve_ivp(f, [ts, t0], [u0, w0], method='LSODA', rtol=1e-11, atol=1e-14, dense_output=True)
    tt = np.linspace(ts, t0, 4001)
    return tt, sol.sol(tt)[1]
for QR in (-200, -100, -60, -20, 20):
    for n in (0, 1, 2, 5, 10, 20, 50):
        tt, w = W(n, QR)
        k0 = abs(QR)
        bnd = np.exp(k0*t0**2/(n/2+1)) - 1
        rf = np.max(np.abs(w - 1)); rb = np.max(np.abs(w/w[-1] - 1))
        K = k0*t0/(n/2+1)
        alt = K*t0/(1-K*t0) if K*t0 < 1 else np.inf
        print(f"QR {QR:5} n {n:3} W(t0) {w[-1]: .4e} fwd {rf:.4e} bnd {bnd:.4e} {'OK' if rf<=bnd else 'BAD'}  back {rb:.4e} {'OK' if rb<=bnd else 'BAD'} alt {alt:.3e} {'OK' if rb<=alt else '-'}")
