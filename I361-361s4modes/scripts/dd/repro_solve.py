import sys, numpy as np
sys.path.insert(0, "C:/Users/nathan/Source/choptuik-361s4modes/solver/inner_conv")
import mode_hlu as hlu
J1, n = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (6, 8); N = J1 * n
rng = np.random.default_rng(1)
def blk(): a = rng.normal(size=(N, N)); b = rng.normal(size=(N, N)); return [a, a * 1e-17, b, b * 1e-17]
S = hlu.StructuredDD(blk(), blk(), blk(), [rng.normal(size=N) + 3, np.zeros(N), rng.normal(size=N), np.zeros(N)], n)
c = (rng.normal(size=N) + 0j, rng.normal(size=N) + 0j); r = rng.normal(size=N) + 0j
for column, row in ((None, None), (c, r)):
    f = S.factor(0.3 + 0.2j, column=column, row=row)
    b = rng.normal(size=f.ncol) + 0j
    for t in range(3):
        f.solve(b); f.solve_t(b)
    print("solved, ncol", f.ncol, flush=True)
