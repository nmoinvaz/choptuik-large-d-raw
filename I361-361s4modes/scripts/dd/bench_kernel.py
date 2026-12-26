import sys, time, numpy as np
sys.path.insert(0, "C:/Users/nathan/Source/choptuik-361s4modes/solver/inner_conv")
import mode_hlu as hlu
J1, n = int(sys.argv[1]), 32; N = J1 * n
rng = np.random.default_rng(1)
def blk(): a = rng.normal(size=(N, N)); b = rng.normal(size=(N, N)); return [a, a * 1e-17, b, b * 1e-17]
At, Ct, Qt = blk(), blk(), blk(); d2 = [rng.normal(size=N) + 3, np.zeros(N), rng.normal(size=N), np.zeros(N)]
S = hlu.StructuredDD(At, Ct, Qt, d2, n)
for keep in (False, False):
    t = time.perf_counter(); c = time.process_time(); f = S.factor(0.3 + 0.2j, keep=keep); w = time.perf_counter() - t
    print(f"J1 {J1}: {w:.2f} s wall, {time.process_time() - c:.2f} cpu, {1.5 * J1 * (2 * n) ** 2 * N / w / 1e9:.3f} G complex mult-add/s")
