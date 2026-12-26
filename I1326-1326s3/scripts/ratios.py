"""p1's neighbor ratios of each state: ratios.py STATE.npz ..."""
import sys
sys.path.insert(0, "D:/choptuik-1326s3/hp")
import numpy as np
from octo_corrector import load_o
R = "D:/choptuik-raw-1326s3/I1326-1326s3"
for rel in sys.argv[1:]:
    z, m = load_o(f"{R}/{rel}")
    M = int(m["M"])
    p = sum(np.asarray(q) for q in z[::-1])[:M]
    th = np.pi * np.arange(M) / M
    c = {n: 2 / M * complex(p @ np.cos(n * th), p @ np.sin(n * th)) for n in range(1, 16, 2)}
    print(f"{rel:36s} Delta {float(z[0][-1]):.9f}  " + "  ".join(f"{n}/{n-2} {(c[n]/c[n-2]).real:+.6f}{(c[n]/c[n-2]).imag:+.6f}j" for n in (5, 7, 9)))
