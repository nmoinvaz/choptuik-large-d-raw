"""Every row whose state changed between two tables, with the change of |F1|, beta and beta/sqrt(e) at full precision
(from the spectra the tables were built from), and a check that every other row is bit for bit the same.

    python3 changed_rows.py OLD.csv NEW.csv SPECTRUM.jsonl [...]
"""
import csv, json, math, os, sys
old = {r["D"]: r for r in csv.DictReader(open(sys.argv[1]))}
new = {r["D"]: r for r in csv.DictReader(open(sys.argv[2]))}
spec = {}
for p in sys.argv[3:]:
    for line in open(p):
        r = json.loads(line)
        spec[os.path.basename(r["file"])] = r
if old.keys() != new.keys():
    sys.exit("the tables have different D")
name = lambda r: r["source"].split()[1].split("/")[-1]
ch = sorted((D for D in old if old[D] != new[D]), key=float)
print(f"{len(old) - len(ch)} rows bit for bit, {len(ch)} rows changed")
print(f"{'D':>11} {'M':>8} {'d|F1|':>11} {'dbeta':>10} {'d(b/sqrt e)':>11}  fields  old state -> new state")
for D in ch:
    o, n = spec[name(old[D])], spec[name(new[D])]
    se = math.sqrt(float(D) - 3)
    f = [k for k in old[D] if old[D][k] != new[D][k]]
    print(f"{D:>11} {o['res']:>3}->{n['res']:<4} {n['F1'] - o['F1']:+.3e} {n['beta'] - o['beta']:+.2e} "
          f"{(n['beta'] - o['beta']) / se:+.2e}  {','.join(f)}  {name(old[D])} -> {name(new[D])}")
