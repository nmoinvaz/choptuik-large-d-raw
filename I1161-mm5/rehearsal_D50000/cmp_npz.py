#!/usr/bin/env python3
"""cmp_npz.py A.npz B.npz: per array, the largest |a - b| and that over the largest |a|; arrays of unequal shape are reported."""
import sys
import numpy as np
a, b = np.load(sys.argv[1]), np.load(sys.argv[2])
assert sorted(a.files) == sorted(b.files), (a.files, b.files)
for k in sorted(a.files):
    x, y = a[k], b[k]
    if x.shape != y.shape:
        print("%-12s shape %s vs %s" % (k, x.shape, y.shape)); continue
    if x.dtype.kind not in "fc":
        print("%-12s %s %s" % (k, x.dtype, "equal" if np.array_equal(x, y) else "DIFFER")); continue
    d = float(np.max(np.abs(x - y))) if x.size else 0.0
    m = float(np.max(np.abs(x))) if x.size else 0.0
    print("%-12s max|a-b| %.3e  over max|a| %.3e" % (k, d, d / m if m else 0.0))
