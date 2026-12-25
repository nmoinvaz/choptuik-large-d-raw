"""diag_trunc.py CENTER.json TJ: how much of the exact modes 0, 1, 2 lies outside the block (J, M), in the norm of the block's radial scaling.
For each exact eigenvector (h, k): the sum of |h_j,mu| tj^j over j > J or |mu| > M, over the sum over all. No block is built."""
import sys

import numpy as np

sys.path.insert(0, "C:/Users/nathan/Source/choptuik-361msdd/solver/inner_conv")
import mode_second as S  # noqa: E402

F = S.fld(sys.argv[1]); tj = float(sys.argv[2]); cf = S.closed_forms(F)
j = np.arange(S.JF + 1)[:, None]; mu = np.arange(-S.MF, S.MF + 1)[None, :]; w = np.where(j <= 100, tj ** j.astype(float), 0) * (mu % 2 == 1)
for i, (h, k) in cf.items():
    a = np.abs(h) * w; total = a.sum()
    for J, M in ((60, 31), (60, 45), (80, 45), (80, 61), (80, 81)):
        out = total - a[:J + 1, S.MF - M:S.MF + M + 1].sum()
        print(f"mode {i}: outside ({J}, {M}): {out / total:.1e}", flush=True)
