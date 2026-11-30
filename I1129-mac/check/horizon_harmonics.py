"""#1129 scratch: theta harmonics of the factored horizon block's rows (A_0 minus the node) at a state, two_pi 0"""
import sys
import numpy as np
import mpmath as mp
sys.path.insert(0, "/Users/nathan/Source/choptuik-1129/hp")
from factored_check import factored_z, make_fact
from octo_corrector import load_o, o8
z8, meta = load_o(sys.argv[1])
kc, ks = int(sys.argv[2]), int(sys.argv[3])
M = int(meta["M"])
zf = o8(factored_z(z8, meta))
s = make_fact(meta, kc, ks, 1.0, 2, two_pi=0)
F = [np.asarray(p) for p in s.residual_s([np.ascontiguousarray(p) for p in zf])]
with mp.workprec(64 * 53):
    v = np.array([float(mp.fsum(mp.mpf(float(p[i])) for p in F)) for i in range(6 * M)])
th = np.arange(M) * np.pi / M
def harm(x):
    return [abs(np.sum(x * np.exp(-1j * k * th)) / M) for k in range(0, M)]
print("kfreeze", meta.get("kfreeze"), "two_pi 0; rows: horizon block (A_0 at x_l minus the node); M", M)
for f, name in enumerate("pmc"):
    h = harm(v[3 * M + f * M:3 * M + (f + 1) * M])
    top = sorted(range(M), key=lambda k: -h[k])[:6]
    print(f"{name}: max {max(abs(v[3*M+f*M:3*M+(f+1)*M])):.3e}; largest harmonics " +
          ", ".join(f"k {k}: {h[k]:.2e}" for k in top))
    print(f"   k<=15 max {max(h[:16]):.2e}, k>15 max {max(h[16:]):.2e}")
