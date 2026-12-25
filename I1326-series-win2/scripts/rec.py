"""rec.py ROWS.json KEY M J a prec [REF.npz]: by power k, the largest |Y_k| of the recursion's v series, and its distance from REF's"""
import json, sys
import numpy as np
import conv_start as cs
rows = json.load(open(sys.argv[1])); key = sys.argv[2]; M, J, a, prec = int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6])
Du, Su, Yv, Zv, w = cs.run_state(rows, key, M, J, a, prec); Y, Z = cs.float_rows(Yv), cs.float_rows(Zv)
print(key, "M", M, "a", a, " |Y_k|:", " ".join(f"{k}:{np.abs(Y[k]).max():.2e}" for k in range(J + 1)))
if len(sys.argv) > 7:
    r = cs.reference(sys.argv[7], a, J); d = cs.compare((Y, Z), (r[0], r[1]), M); print("   difference from ref:", " ".join(f"{k}:{v:.0e}" for k, v in enumerate(d)))
