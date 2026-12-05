"""moved_table.py OLD.csv NEW.csv: the series rows and limit, old and new, shift, shift in units of E (old, new); the E change.
Also the whole-file comparison (rows changed)."""
import csv
import sys

sys.path.insert(0, "/home/sprite/w1229/hp")
import mpmath as mp  # noqa: E402
import dd_parts  # noqa: E402

mp.mp.dps = 40
old = {(r["D"], r["use"]): r for r in csv.DictReader(open(sys.argv[1]))}
new = {(r["D"], r["use"]): r for r in csv.DictReader(open(sys.argv[2]))}
tot = lambda r: dd_parts.total(r, dd_parts.DD)  # noqa: E731
print("| D | old Delta | new Delta | new - old | (new - old)/E_old | (new - old)/E_new | E old -> new | E change |")
print("|---|---|---|---|---|---|---|---|")
for D, use in (("250.0", "row"), ("300.0", "row"), ("400.0", "row"), ("inf", "limit")):
    o, n = old[(D, use)], new[(D, use)]
    eo, en = float(o["E"]), float(n["E"])
    d = tot(n) - tot(o)
    print(f"| {D} | {mp.nstr(tot(o), 16)} | {mp.nstr(tot(n), 16)} | {mp.nstr(d, 3)} | {float(d) / eo:+.3f} | {float(d) / en:+.3f} | {o['E']} -> {n['E']} | {en / eo - 1:+.1%} |")
ch = [k for k in new if k in old and (old[k] != new[k])]
print()
from collections import Counter  # noqa: E402
print("rows in each file:", len(old), len(new), "; rows with any cell different:", len(ch), dict(Counter(k[1] for k in ch)))
print("rows whose input fingerprint differs:", sum(old[k]["input"] != new[k]["input"] for k in new))
mx = {u: 0 for u in ("row", "chain", "limit")}
mxE = {u: 0 for u in mx}
rE = 0
for k in new:
    d = abs(tot(new[k]) - tot(old[k]))
    e = float(old[k]["E"])
    mx[k[1]] = max(mx[k[1]], float(d) / e)
    rE = max(rE, abs(float(new[k]["E"]) / e - 1))
print("max |new - old|/E_old by use:", {u: round(v, 3) for u, v in mx.items()}, "; max |E change|:", f"{rE:.1%}")
print("E columns equal where E_new == E_old:", sum(old[k]["E"] == new[k]["E"] for k in new), "of", len(new))
