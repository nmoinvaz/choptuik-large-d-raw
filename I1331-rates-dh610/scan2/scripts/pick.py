"""python3 pick.py IN OUT RATE : writes the one vector of IN whose rate is nearest RATE (the file is k, n, then k rows of re, im, v)"""
import sys
import numpy as np
k, n = (int(q) for q in np.fromfile(sys.argv[1], "<u8", 2))
a = np.fromfile(sys.argv[1], "<f8", offset=16).reshape(k, 2 + 2 * n)
i = int(np.argmin(abs(a[:, 0] - float(sys.argv[3]))))
print("picked row", i, "rate", a[i, 0], a[i, 1], "of", k)
with open(sys.argv[2], "wb") as f:
    np.array([1, n], "<u8").tofile(f)
    a[i:i + 1].astype("<f8").tofile(f)
