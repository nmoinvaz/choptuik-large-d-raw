"""#1209: why the layout check |c_node0 - c0| <= 10 x0^2 max|c0| failed on every real state (real1209_run1.out). Compares c at the first node with the centre series' own c(x0) = sum_k C[k] x0^k
(solver/dss.py DSS.centre_series, p1 and c0 as stored), and prints the scaling of c_node0 - c0 with x0.  Reads c0 of real states; no fit, no verdict.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib1209 as L  # noqa: E402

RAW = os.path.expanduser("~/Source/choptuik-large-d-raw-push")
FILES = ["I1153-dh610/pilot/p5x_D3.0310_M320.npz", "I1153-dh610/pilot/pilot_D3.0425_M320.npz", "I1153-dh610/pilot/pilot_D3.0425_M384.npz",
         "T82-win/states/lowDhm_x0.000157-0.975_D3.0450_M320.npz"]
FILES = [os.path.join(RAW, f) for f in FILES] + [os.path.expanduser("~/Source/choptuik-1204/hp/data/lowD_states/") + f for f in
         ("lowDhm_x0.000313-0.95_D3.0750_M320.npz", "lowDhm_x0.000313-0.95_D3.1000_M320.npz", "lowDhm_x0.000625-0.9_D3.1500_M256.npz", "lowDhm_x0.000625-0.9_D3.2000_M192.npz")]
for f in FILES:
    S = L.read_state(f)
    M, x0 = S["M"], S["x0"]
    D = L.DSS(n=S["D"] - 2.0, N=2 * M, Kc=L.KC)
    om = np.array([2 * np.pi / S["Delta"]])
    P, Mm, A, C = D.centre_series(D.odd(S["p1"])[None], D.even(S["c0"])[None], om)
    print("%s  D %g M %d x0 %.3e" % (os.path.basename(f), S["D"], M, x0))
    ck = [C[k][0][:M] for k in range(0, 6)]
    print("   sup|C_k| k=0..5: " + "  ".join("%.3e" % np.abs(c).max() for c in ck))
    d = S["c_node0"] - S["c0"]
    ser = sum(ck[k] * x0 ** k for k in range(1, 6))
    ser0 = S["c0"] * 0 + ck[0]
    print("   max|c0 - C0| %.2e;  max|c_node0 - c0| %.3e = %.3f x0 ;  max|c_node0 - series c(x0)| %.3e;  series' x0 term %.3e, x0^2 term %.3e" % (
        np.abs(ser0 - S["c0"]).max(), np.abs(d).max(), np.abs(d).max() / x0, np.abs(S["c_node0"] - ck[0] - ser).max(), np.abs(ck[1] * x0).max(), np.abs(ck[2] * x0 ** 2).max()))
    j = int(np.argmax(np.abs(d)))
    print("   at the worst theta_j (j %d): c0 %.6e, c_node0 %.6e, diff %.3e, C1 x0 %.3e, C2 x0^2 %.3e" % (j, S["c0"][j], S["c_node0"][j], d[j], (ck[1] * x0)[j], (ck[2] * x0 ** 2)[j]))
