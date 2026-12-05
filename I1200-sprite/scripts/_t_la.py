import sys, time
sys.path.insert(0, "/home/sprite/w1200/solver/proof")
sys.argv = [sys.argv[0]]
import numpy as np
import la
rng = np.random.default_rng(1)
x = np.linspace(0.03, 0.7, 40)
A = np.vander(np.sqrt(x), 7, increasing=True)
b = A @ rng.normal(size=7) + 1e-10 * rng.normal(size=40)
t = time.time()
for _ in range(200):
    r = la.lstsq(A, b, cov=True, rtol=1e-3, noise="mark")
print("la.lstsq per call ms", (time.time() - t) / 200 * 1e3, "cond", r.cond if hasattr(r, "cond") else None)
t = time.time()
for _ in range(200):
    r2 = np.linalg.lstsq(A, b, rcond=None)
print("np.lstsq per call ms", (time.time() - t) / 200 * 1e3)
