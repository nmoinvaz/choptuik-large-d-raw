"""guess_spread.py D STATE,STATE,... [--mutate]: max |degree 4 - degree 5| of the guess at D (unknowns, Delta), the quantity form_s.py jump
prints as "degree 4 differs by", from the same fit (polyfit in 1/(D-2) of scale_s'd z) without the solve. --mutate adds 1e-3 to one
unknown of the second state: the spread must then exceed 1e-4 (exit 1 if it does not)."""
import os, sys
sys.path.insert(0, os.path.expanduser("~/Source/choptuik-1326h/hp"))
import numpy as np
from form_s import scale_s, unscale_s
from octo_corrector import load_o
def spread(D, paths, mutate=False):
    rows = []
    for p in paths:
        z, m = load_o(p)
        rows.append((m["D"], sum(np.asarray(q) for q in z[:2]), m))
    rows.sort(key=lambda r: r[0])
    M, K = int(rows[-1][2]["M"]), len(rows[-1][2]["nodes"])
    if mutate:
        rows[1][1][5] += 1e-3
    Ds = np.array([r[0] for r in rows])
    Y = np.array([scale_s(r[1], r[0], M, K) for r in rows])
    t, tt = 1.0 / (Ds - 2.0), 1.0 / (D - 2.0)
    deg = len(rows) - 1
    y = np.array([np.polyval(c, tt) for c in np.polyfit(t, Y, deg).T])
    y1 = np.array([np.polyval(c, tt) for c in np.polyfit(t, Y, deg - 1).T])
    sp = np.abs(unscale_s(y1, D, M, K) - unscale_s(y, D, M, K))
    return float(sp[:-1].max()), float(sp[-1])
if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    u, d = spread(float(a[0]), a[1].split(","), "--mutate" in sys.argv)
    print(f"{u:.3e} {d:.3e}")
    if "--mutate" in sys.argv and u < 1e-4:
        sys.exit(1)
