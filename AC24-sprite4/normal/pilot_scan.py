import sys, time, math
sys.path.insert(0, '/home/sprite/wac24/solver/harmony/stokes')
import embedded_eps_n as E
from flint import arb, ctx
m = E.Normal()
# one march at several eps: critical points and G_k, to see the structure
for eps in (3.0, 1.5, 0.8, 0.3, 0.1, 0.03):
    t = time.time()
    g = E.collect(m, repr(eps), 12, 192)
    print(f"eps={eps}: {len(g)} crit pts, {time.time()-t:.2f}s")
    print("   G_k:", [f"{float(x[0]):+.2e}" for x in g[:8]])
    print("   t_k:", [f"{x[1]:.3f}" for x in g[:8]], " v:", [f"{float(x[2]):+.2f}" for x in g[:5]], " w:", [f"{float(x[3]):+.1f}" for x in g[:5]])
