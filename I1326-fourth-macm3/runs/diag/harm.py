# harm.py STATE.npz... : sizes of p1's odd harmonics over the first
import sys
import numpy as np
sys.path.insert(0, "/Users/nathan/Source/choptuik-1328s4/hp")
from octo_corrector import load_o

for path in sys.argv[1:]:
    z, m = load_o(path)
    M = int(m["M"])
    p1 = np.array(z[0][:M], float)
    th = np.pi * np.arange(M) / M
    h = {k: abs(np.sum(p1 * np.exp(-1j * k * th))) * 2 / M for k in range(1, M, 2)}
    show = [k for k in (13, 15, 17, 19, 21, 23, 25, 31, M - 1) if k in h]
    print(f"{path}: M {M}  " + "  ".join(f"h{k}/h1 {h[k] / h[1]:.2e}" for k in dict.fromkeys(show)))
