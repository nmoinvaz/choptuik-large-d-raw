#!/usr/bin/env python3
"""check_held.py PLAIN PLANT [--mutate=quote]: notes/HELD_HARMONICS.md lines 226-236 against chain_vs_series.py tables.
The four quoted rows (D 80, 100, 150, 173.5: rerun - 1/D 18, rerun - 1/D 20, spread, ratio) at their printed digits, and
"72 of the 101 states" (chain rows whose |mean residual| / spread exceeds 1 in the plant table). Exit 0 when all hold."""
import sys

Q = {"80.0": (-3.0e-15, -7.6e-14, 8.4e-12, 0.2), "100.0": (-2.2e-13, -1.6e-12, 9.1e-11, 0.2),
     "150.0": (-2.2e-12, -2.7e-11, 9.0e-10, 0.2), "173.5": (-3.7e-12, -5.1e-11, 1.5e-9, 0.2)}


def rows(path):
    out = {}
    for line in open(path):
        if line.startswith("| ") and "| chain" in line:
            c = [x.strip() for x in line.strip().strip("|").split("|")]
            out[c[0]] = [float(v) for v in c[2:]]      # Delta, six residuals, spread, ratio
    return out


def sig(x, n):
    return float(f"{x:.{n - 1}e}")


pos = [a for a in sys.argv[1:] if not a.startswith("--")]
mut = any(a == "--mutate=quote" for a in sys.argv[1:])
plain, plant = rows(pos[0]), rows(pos[1])
ok = True
for D, q in Q.items():
    r = plain[D]
    q = list(q)
    if mut and D == "80.0":
        q[1] *= 1.1
    got = (r[2], r[3], r[7], r[8])      # 1/D 18, 1/D 20, spread, ratio
    for name, g, v, n in zip(("1/D 18", "1/D 20", "spread", "ratio"), got, q, (2, 2, 2, 1)):
        good = sig(g, n) == v
        ok &= good
        print(f"D {D:>6} {name:<7} quoted {v:+.1e}  printed {g:+.3e}  {'OK' if good else 'FAIL'}")
above = sum(r[8] > 1 for r in plant.values())
print(f"plant: {above} of {len(plant)} chain rows with |mean residual|/spread > 1 (quoted 72 of 101)")
ok &= above == 72 and len(plant) == 101
print("verdict:", "all quoted figures hold" if ok else "FAIL")
sys.exit(0 if ok else 1)
