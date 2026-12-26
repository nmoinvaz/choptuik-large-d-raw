"""tilt.py STATE T A B OUT [--copy=ST]: the state moved to the period T along B - A, two solved states of one D and different periods"""
import sys
from desc64 import period, read, write
f, T, a, b, out = sys.argv[1], float(sys.argv[2]), *sys.argv[3:6]
(h, x), (_, A), (_, B) = read(f), read(a), read(b); d, da, db = (period(p)[1] for p in (f, a, b)); c = (T - d) / (db - da)
x = sum(x); step = c * (sum(B) - sum(A)); write(out, h["D"], h["M"], h["nodes"], [x + step]); print(f"{f} {d:.9f}, direction {a} {da:.9f} to {b} {db:.9f}, weight {c:+.3f}, moved by at most {abs(step).max():.1e}; {out}: |F|, Delta {period(out)}", flush=True)
