"""Band maxima of the centre p1's odd harmonics |c_k| (lowD_dd.harmonics on the first M unknowns) by k/M: 0-.5, .5-.8,
.8-.9, .9-.95, .95-1, with the k of the largest in .8-.9 and in .9-1; one markdown row per state.

    python3 p1_bands.py HP_DIR STATE.npz [STATE.npz ...]
"""
import sys
import numpy as np
sys.path.insert(0, sys.argv[1])
from lowD_dd import harmonics  # noqa: E402
from hpkernel.driver import load  # noqa: E402

EDGES = [(0, .5), (.5, .8), (.8, .9), (.9, .95), (.95, 1.0001)]
print("| state | M | " + " | ".join(f"max p1, k/M {a:g}-{min(b, 1):g}" for a, b in EDGES)
      + " | k of the largest at .8-.9 | k of the largest in .9-1 |")
print("|---|" + "---|" * (len(EDGES) + 3))
for p in sys.argv[2:]:
    zh, zl, meta = load(p)
    M = int(meta["M"])
    c = harmonics(np.asarray(zh[:M], float) + np.asarray(zl[:M], float))
    k = 2 * np.arange(len(c)) + 1
    r = k / M
    band = [float(c[(r >= a) & (r < b)].max()) for a, b in EDGES]
    sel = lambda a, b: int(k[(r >= a) & (r < b)][np.argmax(c[(r >= a) & (r < b)])])
    print(f"| {p.split('/')[-1]} | {M} | " + " | ".join(f"{v:.2e}" for v in band) + f" | {sel(.8, .9)} | {sel(.9, 1.0001)} |")
