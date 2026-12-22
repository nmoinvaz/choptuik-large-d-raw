# does the tuned F_3, and S_1 read from it, depend on the matching radius r1?  x = 7.5416 - 7.5416i, from the record
import sys, numpy as np
sys.path.insert(0, "/home/sprite/w363d/solver/inner_stokes")
import complex_amp as C, complex_amp_rays as R
recs = [q for q in R.read_records("/home/sprite/choptuik-large-d-raw/I363-r12-sprite/R12K16/sector_R12_K16_14.jsonl") if q["stage"] == "ray"]
q = recs[-1] if recs[-1]["rho"] < 1e-9 else [q for q in recs if q["rho"] < 1e-9][-1]
x = complex(*q["x"]); A = np.sqrt(x); u = (complex(*q["u"][0]), complex(*q["u"][1]))
print("x", x, "r1 of the record", C.r1_of(x), flush=True)
C.FD_H, C.FD_CENTRAL = 1e-7, True
T = C.Tuner(3, 1.0)
base = None
for r1 in (C.r1_of(x), C.r1_of(x) + 1e-4, C.r1_of(x) + 1e-3, C.r1_of(x) + 1e-2):
    T.Jd.clear()
    g = {3: (u[0] * A, u[1] * A)}
    v, r, bad = T.tune(A, g, r1)
    S, sp = R.S_of(x, (v[3][0] / A, v[3][1] / A))
    if base is None: base = (v[3][0], S)
    print(f"r1 {r1:.4f}: rho {bad:.1e}  F3/A {v[3][0] / A:.8f}  dF3/F3 {abs(v[3][0] - base[0]) / abs(base[0]):.2e}  S {S:.5e}  dS/S {abs(S - base[1]) / abs(base[1]):.2e}  spread {sp / abs(S):.1e}", flush=True)
