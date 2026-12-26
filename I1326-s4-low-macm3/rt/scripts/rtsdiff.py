"""rtsdiff.py SRC A.rts B.rts: the largest difference of each unknown over the nodes."""
import sys
import numpy as np
sys.path.insert(0, sys.argv[1] + "/solver/rt")
from rt_shoot_check import unpack
a, b = (unpack(p) for p in sys.argv[2:4])
e = np.abs(np.array(a[5]) - np.array(b[5])).max(axis=(0, 2))
print(f"{sys.argv[2]} - {sys.argv[3]}: " + "  ".join(f"{n} {v:.1e}" for n, v in zip(("w1", "o2+", "o2-", "o3+", "o3-", "o4+", "o4-"), e)))
