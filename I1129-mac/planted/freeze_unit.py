"""#1129 option (b), a unit check of freeze.py's projector on a planted matrix (no hp): K = Q1 diag(s) Q2^T (L 30) with
three planted singular values 1e-40, 1e-39, 1e-38 under a gap to 1e-30. Checks: ritz returns the planted sigma to
1e-6 relative and n = 3 below 1e-34; the identity max|(I-UU^T)(F+Kd)| <= 1e-90 relative; |d_D| <= gain_P
max|(I-UU^T)F|; the frozen step has no component along V (<= 1e-90). Control --uctl=drop (U without V's last
column) must break the identity by more than 1e-90. Exit 0 iff the checks (or the control) do what they must."""
import sys
import os

import numpy as np
from flint import arb, arb_mat, ctx
from mpmath import mp, mpf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import freeze as fz  # noqa: E402
from band1_family import opt  # noqa: E402

L = 30
drop = opt("uctl", "") == "drop"
ctx.prec = fz.q.BK
rng = np.random.default_rng(3)
Q1 = fz.orth([[mpf(float(x)) for x in rng.standard_normal(L)] for _ in range(L)])
Q2 = fz.orth([[mpf(float(x)) for x in rng.standard_normal(L)] for _ in range(L)])
s = [mpf("1e-40"), mpf("1e-39"), mpf("1e-38")] + [mpf(10) ** (-30 + 30 * k / (L - 4)) for k in range(L - 3)]
K = arb_mat(L, L, [fz.arbs(mp.fsum(Q1[k][i] * s[k] * Q2[k][j] for k in range(L))) for i in range(L) for j in range(L)])
eye = arb_mat(L, L, [1 if i == j else 0 for i in range(L) for j in range(L)])
Ki = K.solve(eye, algorithm="approx")
gain = sum(abs(float(Ki[L - 1, i].mid())) for i in range(L))
sv = fz.ritz(Ki, L, k=8, its=12)
sig = [float(x) for x, _ in sv]
sok = all(abs(sig[i] / float(s[i]) - 1) <= 1e-6 for i in range(4))
Va, Ua, w, info = fz.frozen(K, Ki, L, sv, 1e-34, drop=drop)
F = [fz.arbs(mpf(float(x)) * mpf("1e-20")) for x in rng.standard_normal(L)]
d = fz.pstep(Ki, Va, F, L)
Kd = K * arb_mat(L, 1, d)
r = fz.presid(Ua, [F[i] + Kd[i, 0] for i in range(L)], L)
fm, fmP = fz.q.amax(F), fz.presid(Ua, F, L)
vd = Va.transpose() * arb_mat(L, 1, d)
vmax = max(abs(float(vd[i, 0].mid())) for i in range(info["n"]))
dmax = max(abs(float(x.mid())) for x in d)
idok = r / fm <= fz.ID_BAR
bok = abs(float(d[L - 1].mid())) <= info["gainP"] * fmP * (1 + 1e-12)
vok = vmax / dmax <= fz.ID_BAR
nok = info["n"] == 3
print(f"freeze_unit: sigma {', '.join(f'{x:.6e}' for x in sig[:5])} (planted 1e-40, 1e-39, 1e-38, 1e-30, ...): "
      f"{'PASS' if sok else 'FAIL'}; n {info['n']} gap {info['gap']:.3e}: {'PASS' if nok else 'FAIL'}; Delta gain "
      f"{gain:.3e}, gain_P {info['gainP']:.3e}", flush=True)
print(f"  identity relative {r / fm:.3e} (bar {fz.ID_BAR:g}): {'PASS' if idok else 'FAIL'}"
      + (" [control drop: must FAIL]" if drop else "") + f"; bound |d_D| {abs(float(d[L - 1].mid())):.3e} <= "
      f"{info['gainP'] * fmP:.3e}: {'PASS' if bok else 'FAIL'}; max|V^T d| / max|d| {vmax / dmax:.3e}: "
      f"{'PASS' if vok else 'FAIL'}", flush=True)
ok = (not idok) if drop else (sok and nok and idok and bok and vok)
print(f"freeze_unit{' control drop' if drop else ''}: {'does what it must' if ok else 'FAILS'}; rc {0 if ok else 1}")
sys.exit(0 if ok else 1)
