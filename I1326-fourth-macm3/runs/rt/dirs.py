#!/usr/bin/env python3
"""dirs.py FILE.csv : what an rtshoot --dirs file says of the left-out directions, and of mu and harmonics 0.5 to 5.5."""
import csv, re, sys

rows = list(csv.DictReader(open(sys.argv[1])))
out = [r for r in rows if r["left_out"] == "1"]
res = sorted(out, key=lambda r: -abs(float(r["residual"])))
print(f"{len(rows)} directions, {len(out)} left out; |u.F| over them: rss {sum(float(r['residual'])**2 for r in out)**0.5:.2e}")
print(f"left out with |missing_step| > 1e-3: {sum(abs(float(r['missing_step'])) > 1e-3 for r in out)}, > 1e-6: {sum(abs(float(r['missing_step'])) > 1e-6 for r in out)}")
for r in res[:5]:
    print(f"  s {r['sigma']} |u.F| {abs(float(r['residual'])):.1e} missing_step {r['missing_step']} missing_Delta {r['missing_Delta']} : {r['unknowns']}")
# the smallest singular value whose direction has mu, or harmonic h, as its largest unknown
first = {}
for r in rows:
    top = r["unknowns"].split(";")[0].split(None, 1)[1]
    m = re.search(r"harmonic ([0-9.]+)", top)
    key = "mu" if "mu" in top else m.group(1) if m else top
    first.setdefault(key, r["sigma"])
keys = ["mu"] + [f"{h + 0.5}" for h in range(6)]
print("smallest s by largest unknown: " + ", ".join(f"{k} {first.get(k, '-')}" for k in keys))
