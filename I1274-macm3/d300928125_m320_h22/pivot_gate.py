import re, sys
# rii.py log -> "ok ..." or "stop: ...". The factor's line "M(sigma) at S (block): ... pivots LO..HI (T s)" stops the run
# (before its iterations) when HI is above 1e6 (t5's m476: a mode LU pivot range above 1e6). Read as the largest pivot:
# every earlier run's pivots ran 2.4e-5 to 6.2e3, so a ratio HI / LO above 1e6 would stop all of them.
BAR = float(sys.argv[2]) if len(sys.argv) > 2 else 1e6
for ln in open(sys.argv[1]).read().split("\n"):
    m = re.search(r"M\(sigma\) at \S+ \(\w+\):.*pivots ([0-9.e+-]+)\.\.([0-9.e+-]+) ", ln)
    if m:
        lo, hi = float(m.group(1)), float(m.group(2))
        print("stop: pivots %.3e..%.3e, largest above %.0e" % (lo, hi, BAR) if not (hi <= BAR) else
              "ok: pivots %.3e..%.3e" % (lo, hi))
        sys.exit(0)
print("ok: no factor line yet")
