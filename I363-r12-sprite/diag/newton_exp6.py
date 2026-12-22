import sys, numpy as np
sys.path.insert(0, "/home/sprite/w363d/solver/inner_stokes")
import complex_amp as C, complex_amp_rays as R
D = "/home/sprite/choptuik-large-d-raw/I363-r12-sprite/R12K16/sector_R12_K16_14.jsonl"
recs = R.read_records(D)
good = [q for q in recs if q["rho"] < 1e-9 and q["stage"]=="ray"][-8:]
hist = [(complex(*q["x"]), {3: (complex(*q["u"][0]), complex(*q["u"][1]))}) for q in good]
print("last good", hist[-1][0], good[-1]["rho"], flush=True)
x = complex(7.7184, -7.7184); A = np.sqrt(x); r1 = C.r1_of(7.5416); print("r1", r1)
if abs(A - np.sqrt(hist[-1][0])) > abs(A + np.sqrt(hist[-1][0])): A = -A
u = R.extrapolate2(hist, x)[3]; p = np.array(u) * A
def F(p):
    r = C.demixed(C.Fh_make(A, {3: (p[0], p[1])}, 3), 3, 1.0, (r1,))
    return np.array([r[r1][3], r[r1][-3]])
for it in range(8):
    f0 = F(p); J = np.zeros((2, 2), complex)
    for j in range(2):
        h = 1e-7 * abs(p[j]); dp = p.copy(); dp[j] += h; dm = p.copy(); dm[j] -= h
        J[:, j] = (F(dp) - F(dm)) / (2 * h)
    step = -np.linalg.solve(J, f0)
    rho = np.max(np.abs(f0) / (np.abs(np.diag(J)) * np.abs(p)))
    print(f"it {it}: |F| {abs(f0[0]):.2e} {abs(f0[1]):.2e} rho {rho:.1e}  rel step {abs(step[0])/abs(p[0]):.1e} {abs(step[1])/abs(p[1]):.1e}  sv {np.linalg.svd(J*np.abs(p)[None,:],compute_uv=False)}", flush=True)
    p = p + step
