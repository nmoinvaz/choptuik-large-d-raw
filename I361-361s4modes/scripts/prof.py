"""prof.py J M: time mode_hlu on random blocks of the structured shape (one thread)."""
import sys, time, cProfile, pstats
import numpy as np
sys.path.insert(0, "C:/Users/nathan/Source/choptuik-361s4modes/solver/inner_conv")
import mode_hlu as H

J, M = int(sys.argv[1]), int(sys.argv[2]); n = M + 1; N = (J + 1) * n
rng = np.random.default_rng(1)
def blk(up):
    A = np.zeros((N, N), complex)
    for r in range(J + 1):
        for c in range(min(r + up + 1, J + 1)):
            A[r*n:(r+1)*n, c*n:(c+1)*n] = rng.normal(size=(n, n))
    return A
b = (blk(0), blk(0), blk(1), rng.normal(size=N) + 0j, rng.normal(size=N) + 0j)
S = H.Structured(b, n)
for trial in range(2):
    t = time.time(); f = S.lu(0.3 + 1j); print(f"lu {time.time()-t:.2f} s", flush=True)
x = rng.normal(size=N) + 0j
t = time.time(); f.solve(x, x); print(f"solve {time.time()-t:.3f} s", flush=True)
t = time.time(); f.solve_h(x, x); print(f"solve_h {time.time()-t:.3f} s", flush=True)
pr = cProfile.Profile(); pr.enable(); S.lu(0.3 + 1j); pr.disable()
pstats.Stats(pr).sort_stats("tottime").print_stats(8)
