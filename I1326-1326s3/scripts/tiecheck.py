"""For each tied-tail state: c11/c9 of the solution against the one its tie was built on (read back from held c17/c15, which is
q11 times the quotients at 13, 15, 17). tiecheck.py STATE.npz ..."""
import json, sys
sys.path.insert(0, "D:/choptuik-1326s3/hp")
import numpy as np
from octo_corrector import load_o
R = "D:/choptuik-raw-1326s3/I1326-1326s3"
quot = {int(k): complex(*v) for k, v in json.load(open(R + "/runs/wq32/quot.json"))["quotients"].items()}
for rel in sys.argv[1:]:
    z, m = load_o(f"{R}/{rel}")
    M = int(m["M"])
    p = sum(np.asarray(q) for q in z[::-1])[:M]
    th = np.pi * np.arange(M) / M
    c = {n: 2 / M * complex(p @ np.cos(n * th), p @ np.sin(n * th)) for n in range(1, 24, 2)}
    used = (c[17] / c[15]) / (quot[13] * quot[15] * quot[17])
    own = c[11] / c[9]
    print(f"{rel}: D {m['D_str']} c11/c9 own {own:.5f} used {used:.5f} |used/own - 1| {abs(used / own - 1):.2e}  c13/c11 {abs(c[13]/c[11]):.5f}")
