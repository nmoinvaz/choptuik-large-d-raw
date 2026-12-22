# can a different fit resolve S_1 at x ~ 10.7i, where the fit spread is 17 times |S_1|?
import sys, numpy as np
sys.path.insert(0, "/home/sprite/w363d/solver/inner_stokes")
import complex_amp as C, complex_amp_late as L, complex_amp_rays as R, inner_np as I
D = "/home/sprite/choptuik-large-d-raw/I363-r12-sprite/R12K4/sector_R12_K4_1.jsonl"
recs = R.read_records(D)
q = recs[-1]
x = complex(*q["x"]); A = np.sqrt(x); u = (complex(*q["u"][0]), complex(*q["u"][1]))
Fh = C.Fh_make(A, {3: (u[0] * A, u[1] * A)}, 3)
print("x", x, "stored S", complex(*q["S"]), "spread", q["spread"], flush=True)
w = I.W0
for J in (1500, 3000):
    Rj = L.late_R(Fh, 3, 1.0, J=J)
    print(f"J {J}: |R_J| {abs(Rj[-1]):.3e}", flush=True)
    for j0 in (J // 6, J // 3, J // 2):
        for P in (2, 3, 5, 8):
            try:
                a0, res, cond = L.fit_S(Rj, w, j0, P, P)
                print(f"  j0 {j0} P {P}: S {a0:.4g}  resid {res:.1e}")
            except Exception as e:
                print("  fail", j0, P, e)
