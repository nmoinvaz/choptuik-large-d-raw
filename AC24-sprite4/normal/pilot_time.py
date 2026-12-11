import sys, time, math
sys.path.insert(0, '/home/sprite/wac24/solver/harmony/stokes')
import embedded_eps_n as E
m = E.Normal()
for eps, k, wh in ((0.1884, 11, 0.63), (0.1884, 11, 1.0), (0.1884, 11, 1.5), (0.02, 60, 1.0), (0.0083, 141, 1.0)):
    t = time.time()
    g = E.collect(m, repr(eps), k, 192, wh=wh)
    print(f"eps={eps} kmax={k} wh={wh}: {len(g)} crit pts, G_last={float(g[-1][0]):+.6e}, t_last={g[-1][1]:.3f}, v={float(g[-1][2]):+.3f}, w={float(g[-1][3]):+.1f}, {time.time()-t:.2f}s", flush=True)
