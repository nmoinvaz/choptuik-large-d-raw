import time, numpy as np, multidouble as m, inspect
md = m
import sys
sys.path.insert(0, "C:/Users/nathan/Source/choptuik-361s4modes/solver/inner_conv")
import mode_dd as D
rng = np.random.default_rng(0); N = 3104
A = [rng.normal(size=(N, N)), 1e-17 * rng.normal(size=(N, N))]
x = [rng.normal(size=N), np.zeros(N)]
D.md.dd_matvec(A[0], A[1], x[0], x[1])
t = time.time()
for _ in range(5): D.md.dd_matvec(A[0], A[1], x[0], x[1])
print(f"dd_matvec {N}: {(time.time() - t) / 5 * 1000:.0f} ms")
if hasattr(D.md, "dd_matmul"): print("has dd_matmul")
print([n for n in dir(D.md) if n.startswith("dd_")])
