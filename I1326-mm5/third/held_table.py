"""A, harmonics 1 and 3 of p1 of each seed and held state, and how far harmonic 3 moved (#1326).
    held_table.py HP OUT.json NAME=SEED.npz,HELD.npz ..."""
import json
import sys

sys.path.insert(0, sys.argv[1])
import numpy as np  # noqa: E402
from mpmath import mp  # noqa: E402

from octo_corrector import load_o  # noqa: E402
from pinning import band_coeffs  # noqa: E402
from second_solution_csv import state  # noqa: E402

mp.dps = 60
out = {}
for arg in sys.argv[3:]:
    name, paths = arg.split("=")
    row = {}
    for tag, path in zip(("seed", "held"), paths.split(",")):
        z8, meta = load_o(path)
        M = int(meta["M"])
        h1, h3 = band_coeffs(z8[0][:M], z8[1][:M], M, [1, 3], exact=True, rest=[p[:M] for p in z8[2:]])
        delta, _, A = state(path)
        row[tag] = dict(Delta=mp.nstr(delta, 40), A=float(A), h1=float(mp.hypot(*h1)), h3=float(mp.hypot(*h3)),
                        h3_ab=[float(x) for x in h3])
    s, h = row["seed"]["h3_ab"], row["held"]["h3_ab"]
    row["h3_moved_relative"] = float(np.hypot(h[0] - s[0], h[1] - s[1]) / np.hypot(*s))
    out[name] = row
    print(name, "A seed %.6f held %.6f" % (row["seed"]["A"], row["held"]["A"]), "|h3|/|h1| seed %.6f held %.6f" % (
        row["seed"]["h3"] / row["seed"]["h1"], row["held"]["h3"] / row["held"]["h1"]),
        "h3 moved %.3e" % row["h3_moved_relative"], "Delta held - seed %+.6e" % (float(row["held"]["Delta"]) - float(row["seed"]["Delta"])))
with open(sys.argv[2], "w") as f:
    json.dump(out, f, indent=1)
