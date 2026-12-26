import time, numpy as np, multidouble as md
rng = np.random.default_rng(1)
def dd(*s): h = rng.normal(size=s); return h, h * 1e-17 * rng.normal(size=s)
for (n, m, k) in ((64, 64, 3000), (64, 64, 6000), (128, 128, 3000), (128, 128, 6000)):
    A = dd(n, m); B = dd(m, k)
    for fast in (False, True):
        t = time.perf_counter(); c = time.process_time(); md.dd_matmul(A[0], A[1], B[0], B[1], fast=fast); w = time.perf_counter() - t
        print(f"dd_matmul {n}x{m}x{k} fast={fast}: {w:.3f} s wall, {time.process_time() - c:.3f} cpu, {n*m*k/w/1e9:.2f} G mult-add/s")
a = dd(1000000); b = dd(1000000)
for name, f in (("mul", md.mul), ("add", md.dd_add)):
    t = time.perf_counter()
    for _ in range(10): f(a[0], a[1], b[0], b[1])
    print(f"{name}: {(time.perf_counter() - t) / 10 / 1e6 * 1e9:.2f} ns an element")
A = dd(1024, 1024)
t = time.perf_counter(); md.DDLu(A[0], A[1]); w = time.perf_counter() - t; print(f"DDLu 1024: {w:.2f} s, {1024**3/3/w/1e9:.2f} G/s")
