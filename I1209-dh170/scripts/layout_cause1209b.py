"""#1209: the residual of c_node0 against the centre series' c(x0) as the series' order grows (follows layout_cause1209.py)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib1209 as L  # noqa: E402

RAW = os.path.expanduser("~/Source/choptuik-large-d-raw-push")
FILES = [os.path.join(RAW, f) for f in ("I1153-dh610/pilot/p5x_D3.0310_M320.npz", "I1153-dh610/pilot/pilot_D3.0425_M384.npz")] + \
        [os.path.expanduser("~/Source/choptuik-1204/hp/data/lowD_states/") + f for f in ("lowDhm_x0.000313-0.95_D3.1000_M320.npz", "lowDhm_x0.000625-0.9_D3.2000_M192.npz")]
for f in FILES:
    S = L.read_state(f)
    M, x0 = S["M"], S["x0"]
    D = L.DSS(n=S["D"] - 2.0, N=2 * M, Kc=L.KC)
    P, Mm, A, C = D.centre_series(D.odd(S["p1"])[None], D.even(S["c0"])[None], np.array([2 * np.pi / S["Delta"]]))
    print("%s D %g M %d x0 %.3e" % (os.path.basename(f), S["D"], M, x0))
    for kmax in (2, 4, 6, 8, 12, 16):
        ser = sum(C[k][0][:M] * x0 ** k for k in range(0, kmax + 1))
        print("   series to x^%-2d: max|c_node0 - series| %.3e   (next term sup|C_%d| x0^%d = %.3e)" % (kmax, np.abs(S["c_node0"] - ser).max(), kmax + 2, kmax + 2,
              np.abs(C[kmax + 2][0][:M]).max() * x0 ** (kmax + 2) if kmax + 2 <= L.KC else float("nan")))
