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
for it in range(6):
    f0 = F(p)
    J = np.zeros((2, 2), complex)
    for j in range(2):
        h = 1e-7 * abs(p[j]); dp = p.copy(); dp[j] += h
        J[:, j] = (F(dp) - f0) / h
    step = -np.linalg.solve(J, f0)
    rho = np.max(np.abs(f0) / (np.abs(np.diag(J)) * np.abs(p)))
    print(f"it {it}: |F| {abs(f0[0]):.2e} {abs(f0[1]):.2e}  rho(diag) {rho:.1e}  |J| {np.abs(J).round(2).tolist()}  rel step {abs(step[0])/abs(p[0]):.1e} {abs(step[1])/abs(p[1]):.1e}", flush=True)
    p = p + step
