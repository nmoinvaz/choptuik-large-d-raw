"""W56 (D 3.00915625) read on both grids: one field put on both (W56r and map_start's A256, A320), then the converged
solves on the uniform and the stretched grid. Prints beta/sqrt(e) and |F_1| against the stretched M' 384 solve.
    python3 two_grids_w56.py CHECKOUT RAW [--mutate=nomap]"""
import json, os, sys
import numpy as np
co, raw = sys.argv[1:3]
mut = "nomap" if "--mutate=nomap" in sys.argv else None
sys.path.insert(0, os.path.join(co, "solver"))
import lowD_spectrum as S
def read(p, meta_from=None):
    p = os.path.join(raw, p)
    if meta_from:                                  # B384's state 5 keeps no layout in its meta: take its start's
        d, m = np.load(p), json.loads(str(np.load(os.path.join(raw, meta_from))["meta"]))
        q = os.path.join(os.path.dirname(os.path.abspath(__file__)), "work", os.path.basename(p))
        os.makedirs(os.path.dirname(q), exist_ok=True)
        np.savez(q, zh=d["zh"], zl=d["zl"], meta=json.dumps(m)); p = q
    D, M, De, f, fl = S.dd_fields(p, mut)
    F = np.sqrt(D - 2) * f[0][1]
    return D, M, De, F[1], S.decay(F, fl, 21, 63)[0] / np.sqrt(D - 3)
A = "I1302-mac/stage1/"
u, a = read(A + "W56r_D3.009156_M320.npz"), read(A + "A320_D3.009156_M320.npz")
d = a[4] - u[4]
ok = abs(d) < 1e-6
print(f"one field on both grids: d(beta/sqrt e) {d:+.2e} (bar 1e-6), dF1/F1 {a[3] / u[3] - 1:+.1e}  {'ok' if ok else 'FAIL'}")
if ok:
    st = [("uniform, walk chart", "I1153-mm5/frontier/h22/W56/nh30915625h22w_D3.009156_M320.npz", None),
          ("uniform, smooth chart", "I1302-dh610/stage2/u320w56_D3.009156_M320.npz", None),
          ("uniform, walk chart", "I1153-dh610/m384/B384/state5_k384bw56_D3.009156_M384.npz", "I1153-dh610/m384/B384/start/k384bw56s_M384.npz"),
          ("uniform, smooth chart", "I1302-dh610/diag_c/u384w56_D3.009156_M384.npz", None),
          ("stretched", "I1302-dh610/stage2/a256w56_D3.009156_M256.npz", None),
          ("stretched", "I1302-dh610/stage2/a320w56_D3.009156_M320.npz", None),
          ("stretched", "I1302-mm5/w56r384/r384w56_D3.009156_M384.npz", None)]
    r = [(n, read(p, m)) for n, p, m in st]
    ref = r[-1][1]
    for n, v in r:
        print(f"{n:22s} M {v[1]}: Delta {v[2]:.12f}  beta/sqrt(e) {v[4]:.7f} ({v[4] - ref[4]:+.2e})  |F1| {v[3]:.6f} ({v[3] / ref[3] - 1:+.2e} rel)")
sys.exit(0 if ok else 1)
