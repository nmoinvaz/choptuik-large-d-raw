# singular values of the 2 x 2 tuning Jacobian along the ray at arg x = pi/2 (sector 1's records)
import sys, numpy as np
sys.path.insert(0, "/home/sprite/w363d/solver/inner_stokes")
import complex_amp as C, complex_amp_rays as R
D = "/home/sprite/choptuik-large-d-raw/I363-r12-sprite/R12K4/sector_R12_K4_1.jsonl"
recs = [q for q in R.read_records(D) if q["stage"] == "ray" and abs(q["x"][0]) < 1e-9 and q["x"][1] > 5.5]
for target in (6, 7, 8, 8.5, 9, 9.3, 9.5, 9.75):
    q = min(recs, key=lambda q: abs(q["x"][1] - target))
    x = complex(*q["x"]); A = np.sqrt(x); p = np.array([complex(*q["u"][0]), complex(*q["u"][1])]) * A
    r1 = C.r1_of(x)
    def F(p):
        r = C.demixed(C.Fh_make(A, {3: (p[0], p[1])}, 3), 3, 1.0, (r1,))
        return np.array([r[r1][3], r[r1][-3]])
    J = np.zeros((2, 2), complex)
    for j in range(2):
        h = 1e-7 * abs(p[j]); dp = p.copy(); dp[j] += h; dm = p.copy(); dm[j] -= h
        J[:, j] = (F(dp) - F(dm)) / (2 * h)
    Jr = J * np.abs(p)[None, :] / np.abs(F(p) * 0 + 1)      # per relative change of F_3+-
    sv = np.linalg.svd(J * np.abs(p)[None, :], compute_uv=False)
    print(f"x {x.imag:.3f}i  |F(p)| {np.abs(F(p)).max():.1e}  sv(J·|p|) {sv[0]:.3e} {sv[1]:.3e}  cond {sv[0] / sv[1]:.2e}", flush=True)
