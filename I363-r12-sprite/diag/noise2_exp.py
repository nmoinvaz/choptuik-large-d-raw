# residual noise against the Jacobian's singular values at the record x = 7.54 - 7.54i of sector 14 (|S_1| ~ 1e5)
import sys, numpy as np
sys.path.insert(0, "/home/sprite/w363d/solver/inner_stokes")
import complex_amp as C, complex_amp_rays as R
recs = [q for q in R.read_records("/home/sprite/choptuik-large-d-raw/I363-r12-sprite/R12K16_r235/sector_R12_K16_14.jsonl") if q["stage"] == "ray"]
orig = C.CInner.jumps2
RT = [1e-12]
C.CInner.jumps2 = lambda self, r1s, r0=None, rtol=None: orig(self, r1s, r0, RT[0])
r1 = 0.2354
for target in (5.0, 6.5, 7.4):
    q = min(recs, key=lambda q: abs(q["x"][0] - target))
    x = complex(*q["x"]); A = np.sqrt(x); p = np.array([complex(*q["u"][0]), complex(*q["u"][1])]) * A
    def F(p, rtol=1e-12, margin=12.0):
        RT[0] = rtol; C.MARGIN = margin
        r = C.demixed(C.Fh_make(A, {3: (p[0], p[1])}, 3), 3, 1.0, (r1,))
        return np.array([r[r1][3], r[r1][-3]])
    f0 = F(p); J = np.zeros((2, 2), complex)
    for j in range(2):
        h = 1e-7 * abs(p[j]); dp = p.copy(); dp[j] += h; dm = p.copy(); dm[j] -= h
        J[:, j] = (F(dp) - F(dm)) / (2 * h)
    sv = np.linalg.svd(J * np.abs(p)[None, :], compute_uv=False)
    d1 = np.abs(F(p, 1e-13) - f0).max(); d2 = np.abs(F(p, 1e-12, 16.0) - f0).max()
    print(f"x {x:.3f} |S| {abs(complex(*q['S'])):.2e}  |F| {np.abs(f0).max():.1e}  sv(J|p|) {sv[0]:.2e} {sv[1]:.2e}  change of F: rtol 1e-13 {d1:.1e}, margin 16 {d2:.1e}  -> in units of sv2: {max(d1, d2) / sv[1]:.1e}", flush=True)
