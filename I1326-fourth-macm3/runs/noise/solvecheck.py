"""solvecheck.py STATE.npz M : relative error of the double-double solve of ladder_reduce's bordered system, on a known x.
b = B x is formed with dd_matvec, so the errors are of the order cond(B) times the rounding of double-double."""
import sys, time
sys.path[:0] = ["/Users/nathan/Source/choptuik-1328s4/hp", "/Users/nathan/Source/choptuik-1328s4/solver/proof"]
import mpmath as mp
import numpy as np
from multidouble import DDLu, dd_matvec, dd_solve, ruiz_pow2, scale_pow2
from form_s import resample_s
from ladder_reduce import Reduced
from ladder_solve import C, setup
from octo_corrector import load_o

path, M = sys.argv[1], int(sys.argv[2])
mp.mp.dps = 60
z8, meta = load_o(path)
if M != int(meta["M"]):
    z8, meta = resample_s(z8, int(meta["M"]), M, len(meta["nodes"])), dict(meta, M=M)
meta = dict(meta, kc=330)
z = [C(np.array(q)) for q in z8[:4]]
c = setup(meta, meta["D_str"], 13, 500, 5, z[0])
t = time.time()
r = Reduced(c, z, None, 14)
Bh, Bl = r.border(z)
n = len(Bh)
print(f"M {M}: order {n}, gains {r.gv[0]:.0e} to {r.gv[-1]:.0e}, {time.time() - t:.0f} s", flush=True)
w = np.append(r.w, np.ones(14))
x = C(np.random.default_rng(2).standard_normal(n) / w)
b = [C(np.asarray(q)) for q in dd_matvec(Bh, Bl, x, 0 * x)]


def report(name, got, t):
    e = np.abs(w * ((np.asarray(got[0]) - x) + np.asarray(got[1])))
    print(f"  {name}: max error {e[:c.L].max():.1e}, {time.time() - t:.0f} s", flush=True)


t = time.time()
report("plain LU", DDLu(Bh, Bl).solve(*b), t)
t = time.time()
rows, cols = ruiz_pow2(np.asarray(Bh))
S = [C(q) for q in scale_pow2([np.asarray(Bh), np.asarray(Bl)], rows, cols)]
y = DDLu(*S).solve(*[C(np.ldexp(q, rows)) for q in b])
report(f"equilibrated LU (rows 2^{rows.min()} to 2^{rows.max()}, columns 2^{cols.min()} to 2^{cols.max()})",
       [np.ldexp(np.asarray(q), cols) for q in y], t)
t = time.time()
report("dd_solve, refined", dd_solve(Bh, Bl, *b), t)
