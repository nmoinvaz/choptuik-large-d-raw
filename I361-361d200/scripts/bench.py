import os, sys, time
import numpy as np
rng = np.random.default_rng(1)
for k, n in ((1027, 153), (2000, 153), (153, 153), (4005, 4005)):
    A = rng.random((k, n)) + 1j * rng.random((k, n))
    B = rng.random((n, 153 if n == 153 else 512)) + 1j * rng.random((n, 153 if n == 153 else 512))
    t = time.perf_counter(); c = 0
    while time.perf_counter() - t < 2:
        A @ B; c += 1
    dt = (time.perf_counter() - t) / c
    print(os.environ.get("OPENBLAS_CORETYPE"), k, n, "%.1f GF/s" % (8 * k * n * B.shape[1] / dt / 1e9))
np.show_runtime()
