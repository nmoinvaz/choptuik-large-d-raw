# Independent check of the centre solution V_c(xi_m) of the polar system for l = 1, 2, 3: float64 DOP853 integration of the
# profile ODE (explicit U', S' of step 1's sympy, not the series nodes) and of the linear system in the ORIGINAL variables
# (A, St, B) (no Riemann variables, no Taylor stepping), from the Frobenius series at xi = 0.05 (tight) and from the leading
# terms alone at xi = 1e-3 (loose), against euler_nonradial_E's V_c at xi_m. Compared as directions (cross product / norms).
import sys, json
import numpy as np
from scipy.integrate import solve_ivp
sys.path.insert(0, '/home/sprite/wac75c/solver/harmony/implosion')
import euler_nonradial_checks as C, euler_nonradial_E as NE
from flint import arb, acb
import argparse
a = argparse.Namespace(n=5, K=60, prec=240, xi_m='0.5', xi_c='0.2', delta='0.04', frac=0.2, S0_guess='auto')
M, S, P = C.polars(a, '', [1, 2, 3])
q = float(M.q.mid()); al = float(M.al.mid()); S0 = float(S.S0.mid())
v0 = (q - 1) / (3 * al)
xm = float(S.xi_m.mid())

def prof(x, y):
    U, Sg = y
    den = x * (-Sg**2 * al**2 + U**2 + 2 * U * q * x + q**2 * x**2)
    Up = (2 * Sg**2 * U * al**2 - Sg**2 * al * q * x + Sg**2 * al * x + U**2 * q * x - U**2 * x + U * q**2 * x**2 - U * q * x**2) / den
    Sp = Sg * (-2 * U**2 * al - 3 * U * al * q * x + U * al * x + U * q * x - U * x + q**2 * x**2 - q * x**2) / den
    return Up, Sp, U, Sg

def rhs(x, y, lam, L):
    U, Sg = y[0], y[1]
    A, St, B = y[2], y[3], y[4]
    Up, Sp, _, _ = prof(x, (U, Sg))
    m = q * x + U; sig = lam - (q - 1)
    r1 = -(sig * A + A * Up + al * St * Sp)
    r2 = -(sig * St + A * Sp + al * St * (Up + 2 * U / x) + al * Sg * (2 * A / x - L * B / x))
    # m A' + al S St' = r1 ; al S A' + m St' = r2
    det = m * m - (al * Sg)**2
    Ap = (m * r1 - al * Sg * r2) / det
    Stp = (m * r2 - al * Sg * r1) / det
    Bp = -(sig * B + (U / x) * B + al * Sg * St / x) / m
    return [Up, Sp, Ap, Stp, Bp]

def run(l, lam, x0, init):
    L = l * (l + 1)
    sol = solve_ivp(lambda x, y: rhs(x, y, lam, L), [x0, xm], init, method='DOP853', rtol=1e-13, atol=1e-16)
    return sol.y[:, -1]

def direction(v):
    v = np.array(v, dtype=complex); return v / np.linalg.norm(v)

worst_tight = 0; worst_loose = 0
for l in (1, 2, 3):
    R = P[l]; L = l * (l + 1)
    for lam in (0.3, 0.9, 2.5, 0.5 + 2j, 3 + 5j):
        lamc = acb(arb(lam.real if isinstance(lam, complex) else lam), arb(lam.imag if isinstance(lam, complex) else 0))
        Pt, Qt, B = R.center_value(lamc)
        vref = [complex(float(x.real.mid()), float(x.imag.mid())) for x in (Pt, Qt, B)]
        vref = direction(vref)
        # tight start: Frobenius series at 0.05
        Aa, Sg, Bb, s0 = R.center_series(lamc)
        x0 = 0.05
        pw = x0**(l - 1)
        f = lambda c: complex(float(c.real.mid()), float(c.imag.mid()))
        from euler_radial_E import horner_at
        A0 = f(horner_at(Aa, arb(x0))) * pw; St0 = f(horner_at(Sg[:len(Aa)], arb(x0))) * pw; B0 = f(horner_at(Bb, arb(x0))) * pw
        # profile at x0 from the centre series (profile only)
        Pc, Qc = S.cP, S.cQ
        Uv = float(((horner_at(Pc, arb(x0)) + horner_at(Qc, arb(x0))) / 2).mid()); Sv = float(((horner_at(Pc, arb(x0)) - horner_at(Qc, arb(x0))) / 2).mid())
        y = run(l, complex(lam), x0, [Uv, Sv, A0, St0, B0] if True else None) if False else None
        sol = solve_ivp(lambda x, yy: rhs(x, yy, complex(lam), L), [x0, xm], np.array([Uv, Sv, A0, St0, B0], dtype=complex), method='DOP853', rtol=1e-13, atol=1e-16)
        yv = sol.y[:, -1]
        Ax, Sx, Bx = yv[2], yv[3], yv[4]
        vtight = direction([Ax + Sx, Ax - Sx, Bx])
        d_t = np.linalg.norm(np.cross(vref, vtight.conj()) if False else (vref - vtight * (np.vdot(vtight, vref) / abs(np.vdot(vtight, vref)))))
        # loose start: leading terms at xi = 1e-3: A = xi^(l-1), B = xi^(l-1)/l, St = sigma_1 xi^l, sigma_1 = -kappa B0 / (al S0)
        x1 = 1e-3
        sig = lam - (q - 1); m1 = q + v0
        kap = sig + v0 + m1 * (l - 1)
        A1 = x1**(l - 1) + 0j; B1 = x1**(l - 1) / l + 0j; St1 = -kap * (1 / l) / (al * S0) * x1**l + 0j
        U1 = v0 * x1; S1 = S0
        sol2 = solve_ivp(lambda x, yy: rhs(x, yy, complex(lam), L), [x1, xm], np.array([U1, S1, A1, St1, B1], dtype=complex), method='DOP853', rtol=1e-13, atol=1e-16)
        yv2 = sol2.y[:, -1]
        vloose = direction([yv2[2] + yv2[3], yv2[2] - yv2[3], yv2[4]])
        d_l = np.linalg.norm(vref - vloose * (np.vdot(vloose, vref) / abs(np.vdot(vloose, vref))))
        worst_tight = max(worst_tight, d_t); worst_loose = max(worst_loose, d_l)
        print(json.dumps({'l': l, 'lam': str(lam), 'dir_diff_series_start_0.05': float('%.3g' % d_t), 'dir_diff_leading_term_start_1e-3': float('%.3g' % d_l),
                          'profile_U_at_xm_rk_vs_nodes': float('%.3g' % abs(yv[0] - float(((S.sonic_nodes[-1].P[0] + S.sonic_nodes[-1].Q[0]) / 2).mid())))}), flush=True)
print(json.dumps({'worst_tight': worst_tight, 'worst_loose': worst_loose}))
