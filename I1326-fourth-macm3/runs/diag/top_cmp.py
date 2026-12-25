# top_cmp.py BASE.npz TOP.npz QUOT.json : Delta's change from holding p1 to harmonic 33, the harmonics 19 to 33 and whether
# each one's quotient of neighboring ratios is the file's. --mutate=quot shifts the file's quotient at 27 by 1e-3, which must fail
import json
import sys

import numpy as np

sys.path.insert(0, "/Users/nathan/Source/choptuik-1328s4/hp")
from octo_corrector import load_o  # noqa: E402

pos = [a for a in sys.argv[1:] if not a.startswith("--")]
quot = json.load(open(pos[2]))["quotients"]
if "--mutate=quot" in sys.argv:
    quot["27"][0] += 1e-3


def read(path):
    z, m = load_o(path)
    last = json.loads(open(path + ".jsonl").readlines()[-1])
    M = int(m["M"])
    p1, th = np.array(z[0][:M], float), np.pi * np.arange(M) / M
    return last["Delta"], {k: 2 / M * complex(p1 @ np.cos(k * th), p1 @ np.sin(k * th)) for k in range(1, 34, 2)}


from decimal import Decimal as d  # noqa: E402

(base, cb), (top, ct) = read(pos[0]), read(pos[1])
print(f"Delta {pos[0]} {base[:18]}  {pos[1]} {top[:18]}  change {float(d(top) - d(base)):+.4e}")
q, bad = {k: ct[k] / ct[k - 2] for k in range(17, 34, 2)}, []
for k in range(19, 34, 2):
    got = q[k] / q[k - 2]
    want = complex(*quot[str(k)])
    print(f"  {k}: |h/h1| {abs(ct[k] / ct[1]):.3e} (cut at 23: {abs(cb[k] / cb[1]):.1e})  ratio {abs(q[k]):.5f}  quotient {got.real:.6f}{got.imag:+.1e}j")
    if k >= 25 and (abs(ct[k] / ct[1]) < 1e-9 or abs(got - want) > 1e-6):
        bad.append(k)
if bad:
    print("FAIL: harmonics", bad, "are zero or off the file's quotients")
sys.exit(1 if bad else 0)
