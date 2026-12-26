"""loo_explain.py: for each accepted low-D row of points_series_s5low.csv, the cubic's leave-one-out miss against the miss predicted by the quintic: Q is the quintic through the 6 nearest other rows, the cubic is rebuilt from Q's values at its 4 nodes, and its miss on Q is read at the left-out D. Also the septic through the 8 nearest. All misses are value minus prediction."""
import csv, sys
sys.path.insert(0, "/home/nathan/Source/choptuik-1326s5low/solver/inner_conv")
from series_low import interp, x_of
from fractions import Fraction
rows = [(x_of(r["D"]), float(r["Delta"]), r["D"]) for r in csv.DictReader(open("/home/nathan/Source/choptuik-1326s5low/hp/data/points_series_s5low.csv")) if float(r["D"]) <= 14]
print("D       cubic miss   quintic miss   cubic on Q   cubic-on-Q + quintic miss   septic miss")
for x, y, D in rows:
    o = sorted(((a, b) for a, b, d in rows if d != D), key=lambda r: abs(r[0] - x))
    q = o[:6]; c = o[:4]
    miss3 = float(Fraction(y) - interp(x, c)); miss5 = float(Fraction(y) - interp(x, q))
    cq = [(a, interp(a, q)) for a, _ in c]
    on_q = float(interp(x, q) - interp(x, cq))
    miss7 = float(Fraction(y) - interp(x, o[:8])) if len(o) >= 8 else float("nan")
    print(f"{D:>7} {miss3:+.3e}  {miss5:+.3e}  {on_q:+.3e}   {on_q + miss5:+.3e}   {miss7:+.3e}")
