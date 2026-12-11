# Independent check of the sonic-side smooth solutions V_1, V_2 for l = 1, 2, 3: float64 DOP853 integration of the original-variable system
# (A, St, B) and the profile ODE (step 1's explicit U', S'), (a) from xi = 0.99 to 0.96 against the Frobenius series of euler_nonradial_E
# at xi = 0.96 (tests the recursion), (b) from xi = 0.96 to xi_m against the Taylor-stepped V at xi_m (tests the stepping with the l-dependent
# couplings). Directions are compared (cross product), since the series are unnormalised.
import sys, json
import numpy as np
from scipy.integrate import solve_ivp
sys.path.insert(0, '/home/sprite/wac75c/solver/harmony/implosion')
import euler_nonradial_checks as C, euler_nonradial_E as NE
from euler_radial_E import horner_at
from flint import arb, acb
import argparse
a = argparse.Namespace(n=5, K=60, prec=240, xi_m='0.5', xi_c='0.2', delta='0.04', frac=0.2, S0_guess='auto')
M, S, P = C.polars(a, '', [1, 2, 3])
q = float(M.q.mid()); al = float(M.al.mid()); K = M.K
xm = float(S.xi_m.mid())
def rhs(x, y, lam, L):
    U, Sg, A, St, B = y
    den = x * (-Sg**2 * al**2 + U**2 + 2 * U * q * x + q**2 * x**2)
    Up = (2 * Sg**2 * U * al**2 - Sg**2 * al * q * x + Sg**2 * al * x + U**2 * q * x - U**2 * x + U * q**2 * x**2 - U * q * x**2) / den
    Sp = Sg * (-2 * U**2 * al - 3 * U * al * q * x + U * al * x + U * q * x - U * x + q**2 * x**2 - q * x**2) / den
    m = q * x + U; sig = lam - (q - 1)
    r1 = -(sig * A + A * Up + al * St * Sp)
    r2 = -(sig * St + A * Sp + al * St * (Up + 2 * U / x) + al * Sg * (2 * A / x - L * B / x))
    det = m * m - (al * Sg)**2
    return [Up, Sp, (m * r1 - al * Sg * r2) / det, (m * r2 - al * Sg * r1) / det, -(sig * B + (U / x) * B + al * Sg * St / x) / m]
def f(c): return complex(float(c.real.mid()), float(c.imag.mid()))
def direction(v):
    v = np.array(v, dtype=complex); return v / np.linalg.norm(v)
def diff(u, v):
    return float(np.linalg.norm(u - v * (np.vdot(v, u) / abs(np.vdot(v, u)))))
worst_a = worst_b = 0
for l in (1, 2, 3):
    R = P[l]; L = l * (l + 1)
    for lam in (0.3, 0.9, 2.5, 0.5 + 2j, 3 + 5j):
        lamc = acb(arb(lam.real if isinstance(lam, complex) else lam), arb(lam.imag if isinstance(lam, complex) else 0))
        for data in ((1, 0), (0, 1)):
            Pt, Qt, Bt = R.sonic_series(lamc, data)
            def at(t):
                tt = arb(t)
                Pv, Qv, Bv = f(horner_at(Pt[:K], tt)), f(horner_at(Qt[:K], tt)), f(horner_at(Bt[:K], tt))
                return Pv, Qv, Bv
            def prof_at(t):
                tt = arb(t)
                Pp = horner_at(M.sP[:K + 1], tt); Qp = horner_at(M.sQ[:K + 1], tt)
                return float(((Pp + Qp) / 2).mid()), float(((Pp - Qp) / 2).mid())
            def to_y(t):
                Pv, Qv, Bv = at(t); U, Sg = prof_at(t)
                return [U, Sg, (Pv + Qv) / 2, (Pv - Qv) / 2, Bv]
            y0 = np.array(to_y(-0.01), dtype=complex)
            sol = solve_ivp(lambda x, y: rhs(x, y, complex(lam), L), [0.99, 0.96], y0, method='DOP853', rtol=1e-13, atol=1e-16)
            ya = sol.y[:, -1]; ys = np.array(to_y(-0.04), dtype=complex)
            va = direction([ya[2] + ya[3], ya[2] - ya[3], ya[4]]); vs = direction([ys[2] + ys[3], ys[2] - ys[3], ys[4]])
            da = diff(va, vs)
            sol2 = solve_ivp(lambda x, y: rhs(x, y, complex(lam), L), [0.96, xm], ys, method='DOP853', rtol=1e-13, atol=1e-16)
            yb = sol2.y[:, -1]; vb = direction([yb[2] + yb[3], yb[2] - yb[3], yb[4]])
            Vt = R.sonic_value(lamc, data)
            vt = direction([f(x) for x in Vt])
            db = diff(vb, vt)
            worst_a = max(worst_a, da); worst_b = max(worst_b, db)
            print(json.dumps({'l': l, 'lam': str(lam), 'data': data, 'series_0.99_to_0.96_rk_vs_series': float('%.3g' % da), 'series_0.96_to_xi_m_rk_vs_taylor': float('%.3g' % db)}), flush=True)
print(json.dumps({'worst_series_vs_rk': worst_a, 'worst_taylor_vs_rk': worst_b}))
