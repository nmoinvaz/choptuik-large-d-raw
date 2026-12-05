"""March hp's x-equations (hp/src/model.rs header) between two stored nodes in float64 (scipy DOP853, method of lines on the
half tau grid). A reading aid for the valley of c - x and for min B between nodes; no Newton, no solve. Its own check is the
reproduction of the stored next node. Not valid where x = c is crossed (D below the closing): there g_p vanishes.
"""
import sys

import numpy as np
from scipy.integrate import solve_ivp

sys.path.insert(0, "/home/sprite/w1193/solver/factored")
from fseries import dmat_odd  # noqa: E402


class Marcher:
    def __init__(self, D, M, Delta):
        self.n = D - 2.0
        self.M = M
        self.om = 2 * np.pi / Delta
        self.Dm = dmat_odd(M)

    def rhs(self, x, y):
        M, n, om = self.M, self.n, self.om
        p, m, a, c = y[:M], y[M:2 * M], y[2 * M:3 * M], y[3 * M:]
        G = (n - 1) * c * (a * a - 1)
        s = 0.5 * n * c * (p + m)
        dp = (-om * x * (self.Dm @ p) + G * p - c * p + s) / (x * (x - c))
        dm = (-om * x * (self.Dm @ m) - G * m + c * m - s) / (x * (x + c))
        da = (a * (p * p + m * m) + (n - 1) * (a - a ** 3)) / (2 * x)
        dc = G / x
        return np.concatenate([dp, dm, da, dc])

    def march(self, nd0, x1, xs=None, rtol=1e-12, atol=1e-14):
        """from the node dict nd0 (x, p, m, a, c) to x1; returns (xs, Y[4M, len(xs)]) and the step count"""
        y0 = np.concatenate([nd0["p"], nd0["m"], nd0["a"], nd0["c"]])
        if xs is None:
            xs = np.array([x1])
        sol = solve_ivp(self.rhs, (nd0["x"], x1), y0, method="DOP853", t_eval=xs, rtol=rtol, atol=atol)
        if not sol.success:
            raise RuntimeError(sol.message)
        return sol.t, sol.y, sol.nfev

    def fields(self, Y):
        M = self.M
        return Y[:M], Y[M:2 * M], Y[2 * M:3 * M], Y[3 * M:]
