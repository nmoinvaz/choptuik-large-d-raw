import time, numpy as np
from scipy.linalg.blas import zgemm
r = np.random.default_rng(0)
L = np.asfortranarray(r.normal(size=(129, 64)) + 1j); U = r.normal(size=(64, 6000)) + 1j; C = np.ascontiguousarray(L[64:])
for name, f in (("view of F array", lambda: L[64:] @ U), ("contiguous", lambda: C @ U), ("zgemm transposed", lambda: zgemm(1.0, U.T, C.T).T), ("copy 129x6000", lambda: np.concatenate([U, U])[r.permutation(128), 64:])):
    t = time.time()
    for _ in range(20): f()
    print(f"{name}: {(time.time() - t) / 20 * 1000:.1f} ms")
