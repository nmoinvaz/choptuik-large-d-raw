"""bar.md's smoothness on a table's rows on D <= 3.02: rms of |F1| and beta/sqrt(e) about a quartic and a cubic in
ln e (la.lstsq), with each row's residual about the quartic.

    python3 smooth_rows.py TABLE PROOF_DIR
"""
import csv, math, sys
import numpy as np
sys.path.insert(0, sys.argv[2])
import la
rows = [r for r in csv.DictReader(open(sys.argv[1])) if float(r["D"]) <= 3.02 + 1e-12]
e = np.array([float(r["D"]) - 3 for r in rows]); L = np.log(e)
F = np.array([float(r["F1"]) for r in rows]); b = np.array([float(r["beta"]) for r in rows]) / np.sqrt(e)
for deg in (4, 3):
    A = np.c_[[L ** j for j in range(deg + 1)]].T
    for name, y in (("|F1|", F), ("beta/sqrt(e)", b)):
        r = y - A @ la.lstsq(A, y, cov=False).x
        print(f"{name}: {len(e)} rows, rms about a degree-{deg} polynomial in ln e {math.sqrt(np.mean(r ** 2)):.3e}")
        if deg == 4:
            print("   " + "  ".join(f"{3 + x:.5f} {v:+.2e}" for x, v in zip(e, r)))
