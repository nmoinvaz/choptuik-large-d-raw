"""pts_compare.py [--mutate=shift]: Delta of the point certificates at D = 200, 175, 150 (the CLOSES line of their logs) against the full solver's rows of
hp/data/delta_all.csv at the same D: the stored value must lie within the certificate's radius plus the row's own error. Exit 1 if one does not or a D has no row.
--mutate=shift moves every stored Delta by 1e-9 and must exit 1."""
import csv, re, sys
from mpmath import mp, mpf

sys.dont_write_bytecode = True
sys.path.insert(0, "D:/choptuik-361box4/hp")
import dd_parts

mp.dps = 40
rows = list(csv.DictReader(open("D:/choptuik-361box4/hp/data/delta_all.csv", newline="")))
bad = 0
for D, log in ((200, "cert200"), (175, "pt175"), (150, "pt150")):
    m = re.search(r"^CLOSES: D (\S+) .*Delta = \[(\S+) \+/- (\S+)\]", open(f"D:/choptuik-361box4-out/logs/{log}.log").read(), re.M)
    assert int(m.group(1)) == D
    mid, rad = mpf(m.group(2)), mpf(m.group(3))
    got = [r for r in rows if r["D"] != "inf" and mpf(r["D"]) == D]
    if not got:
        print(f"D {D}: no row"); bad += 1; continue
    for r in got:
        v = dd_parts.total(r) + (mpf("1e-9") if "--mutate=shift" in sys.argv else 0)
        ok = abs(v - mid) <= rad + mpf(r["err"] or "0")
        bad += not ok
        print(f"D {D}: stored ({r['kind']}) - certificate {mp.nstr(v - mid, 3)}, allowed {mp.nstr(rad + mpf(r['err'] or '0'), 3)}: {'inside' if ok else 'OUTSIDE'}")
print(f"{bad} outside or missing")
sys.exit(int(bad > 0))
