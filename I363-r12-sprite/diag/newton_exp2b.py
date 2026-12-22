import sys, numpy as np
sys.path.insert(0, "/home/sprite/w363d/solver/inner_stokes")
import complex_amp as C, complex_amp_rays as R
D = "/home/sprite/choptuik-large-d-raw/I363-r12-sprite/R12K4/sector_R12_K4_1.jsonl"
recs = R.read_records(D)
q = min(recs, key=lambda q: abs(q["x"][1] - 9.508))
x = complex(*q["x"]); A = np.sqrt(x); p = np.array([complex(*q["u"][0]), complex(*q["u"][1])]) * A
def F(p):
    r = C.demixed(C.Fh_make(A, {3: (p[0], p[1])}, 3), 3, 1.0, (0.2,))
    return np.array([r[0.2][3], r[0.2][-3]])
f0 = F(p)
print("|F0|", np.abs(f0), flush=True)
for hrel, central in ((1e-7, False), (1e-6, False), (1e-5, False), (1e-5, True), (1e-4, True)):
    J = np.zeros((2, 2), complex)
    for j in range(2):
        h = hrel * abs(p[j]); dp = p.copy(); dp[j] += h
        if central:
            dm = p.copy(); dm[j] -= h
            J[:, j] = (F(dp) - F(dm)) / (2 * h)
        else:
            J[:, j] = (F(dp) - f0) / h
    step = -np.linalg.solve(J, f0)
    f1 = F(p + step)
    sv = np.linalg.svd(J, compute_uv=False)
    print(f"h {hrel:.0e} {'central' if central else 'forward'}: sv {sv[0]:.2e} {sv[1]:.2e}  |F| after one step {abs(f1[0]):.1e} {abs(f1[1]):.1e}  ratio {abs(f1).max() / abs(f0).max():.2f}", flush=True)
