#!/usr/bin/env python3
"""ez_check.py N d [kind]: the largest ratio ||p||_[-1,1] / max_i |p(x_i)| over real polynomials of degree d,
at the N Chebyshev nodes of the first kind (zeros of T_N, the nodes of solver/inner_conv/nk_box.py) or the
N+1 extreme points. By a linear program per evaluation point x: max p(x) subject to |p(x_i)| <= 1.
Prints the ratio and 1/cos(pi d/(2N)). Exit 1 if the ratio exceeds the formula (+1e-9). --mutate uses 1/cos(pi (d-1)/(2N))."""
import sys
import numpy as np
from scipy.optimize import linprog
from numpy.polynomial import chebyshev as C

def ratio(N, d, kind):
    k = np.arange(N) if kind == "zeros" else np.arange(N + 1)
    x = np.cos(np.pi * (2 * k + 1) / (2 * N)) if kind == "zeros" else np.cos(np.pi * k / N)
    A = C.chebvander(x, d)
    A2 = np.vstack([A, -A]); b = np.ones(2 * len(x))
    best = 0.0
    for t in np.cos(np.linspace(0, np.pi, 801)):
        row = C.chebvander(np.array([t]), d)[0]
        r = linprog(-row, A_ub=A2, b_ub=b, bounds=[(None, None)] * (d + 1), method="highs")
        if r.status == 0: best = max(best, -r.fun)
    return best

if __name__ == "__main__":
    N, d = int(sys.argv[1]), int(sys.argv[2]); kind = sys.argv[3] if len(sys.argv) > 3 and not sys.argv[3].startswith("--") else "zeros"
    mut = "--mutate" in sys.argv
    f = 1 / np.cos(np.pi * (d - 1 if mut else d) / (2 * N))
    r = ratio(N, d, kind)
    print(f"N {N} d {d} {kind}: worst ratio {r:.6f}, formula {f:.6f}, {'OK' if r <= f + 1e-9 else 'EXCEEDS'}")
    sys.exit(0 if r <= f + 1e-9 else 1)
