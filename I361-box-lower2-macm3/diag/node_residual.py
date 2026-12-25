"""|F| of the centre at its own Chebyshev nodes: |Y - Phi(Y)|_1 + |Y(0,1) + Y(0,-1)|, in fixed point.
usage: node_residual.py CENTRE [--mutate]; exit 1 if a node is above 1e-24.  --mutate adds 1e-22 to one Y value."""
import sys
from fractions import Fraction
sys.path.insert(0, "/Users/nathan/Source/choptuik-361box3/solver/inner_conv")
import nk_box_second as nk
from flint import ctx

ctx.prec = 200
cen, h = nk.load_centre(sys.argv[1])
mutate = "--mutate" in sys.argv
n = len(cen["w"]); nodes, _ = nk.cheb(n)
one = 1 << nk.W
MC, JC = nk.MC, nk.JC
worst = 0.0
print("centre", sys.argv[1], "sha256", h[:16], "nodes", n, flush=True)
for i, sn in enumerate(nodes):
    s = Fraction(sn); e = cen["amin"] + (1 + s) * (cen["bmax"] - cen["amin"]) / 2
    pw = [s ** k for k in range(n)]
    def at(v):  # exact value at s of the coefficients on 2^-S, rounded to 2^-W
        x = sum(int(v[k]) * pw[k] for k in range(n)) * (1 << (nk.W - nk.S))
        return nk.near_int(x.numerator, x.denominator)
    Y = [[[at(cen["Y"][part][:, p, m]) for m in range(MC + 1)] for part in (0, 1)] for p in range(JC + 1)]
    if mutate: Y[1][0][(MC + 1) // 2] += one // 10 ** 22
    w = at(cen["w"])
    Phi = nk.fx_fields(Y, w, e, JC, MC, nk.W)[3]
    F = sum(abs(complex((Y[p][0][m] - Phi[p][0][m]) / one, (Y[p][1][m] - Phi[p][1][m]) / one))
            for p in range(JC + 1) for m in range(MC + 1)) + abs(Y[0][0][(MC + 1) // 2] + Y[0][0][(MC - 1) // 2]) / one
    worst = max(worst, F)
    print(f"node {i + 1}/{n} e = {float(e):.6e} |F| = {F:.2e}", flush=True)
print(f"largest |F| over the {n} nodes: {worst:.2e}")
raise SystemExit(0 if worst < 1e-24 else 1)
