"""walk_line.py HP WHICH STATE.npz: one line of a walk's run.log. WHICH known: exit 1 when Delta misses delta_all.csv's direct row by more than 1e-7.
WHICH small: no line; exit 1 unless the state's full_dDelta_first_order (harmonics 5-13 held) is at most 1e-7."""
import csv
import os
import sys
sys.path.insert(0, sys.argv[1])
import mpmath as mp
import numpy as np
from octo_corrector import delta_digits, load_o
mp.mp.dps = 50
which, path = sys.argv[2:4]
z, m = load_o(path)
if which == "small":
    v = m.get("full_dDelta_first_order")
    sys.exit(0 if v is not None and abs(v) <= 1e-7 else 1)
d = mp.mpf(delta_digits(z, 30))
M = int(m["M"])
p1 = (np.asarray(z[0])[:M] + np.asarray(z[1])[:M]) * np.sqrt(float(m["D"]) - 2)
c = np.abs(np.fft.rfft(np.r_[p1, -p1])) / M
row = next((r for r in csv.DictReader(open(os.path.join(sys.argv[1], "data", "delta_all.csv"))) if r["kind"] == "direct" and abs(float(r["D"]) - float(m["D"])) < 1e-9), None)
gap = d - mp.mpf(row["Delta"]) if row else None
print(f"  D {m['D_str'][:9]}: Delta {mp.nstr(d, 17)}, first harmonic x sqrt(D - 2) {c[1]:.5f}, h5/h1 {c[5] / c[1]:.2e}, h13/h1 {c[13] / c[1]:.1e}, "
      f"minus the known Delta {mp.nstr(gap, 5) if row else 'no stored row'}, first-order step {m.get('full_dDelta_first_order')}")
sys.exit(1 if which == "known" and row and abs(gap) > mp.mpf("1e-7") else 0)
