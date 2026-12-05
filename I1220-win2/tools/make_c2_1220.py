"""#1220 control C2: the D 206.0 chain state with the p block of the last node (x = 0.7) scaled by 1.01 (all eight parts).
python make_c2_1220.py IN.npz OUT.npz"""
import sys

sys.path.insert(0, "D:/choptuik-i1177/hp")
import numpy as np  # noqa: E402

from octo_corrector import load_o, save_o  # noqa: E402

z, m = load_o(sys.argv[1])
M, K = int(m["M"]), len(m["nodes"])
o = 2 * M + 4 * M * (K - 1)       # form A: node i's p, m, a, c start at 2M + 4M i
z2 = [np.array(p, dtype=float) for p in z]
for p in z2:
    p[o:o + M] *= 1.01
m = dict(m, control="C2 of #1220: p block of the last node x 1.01", source_state=sys.argv[1])
save_o(sys.argv[2], z2, m)
print("scaled", o, o + M, "of", len(z2[0]), "max change %.3e" % max(np.abs(a - b).max() for a, b in zip(z2, z)))
