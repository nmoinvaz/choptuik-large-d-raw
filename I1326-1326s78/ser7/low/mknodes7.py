import csv, sys, math
sys.path.insert(0, "/home/nathan/Source/choptuik-1326seven/hp")
import delta_nodes as DN
O = "/home/nathan/Source/out-1326s78/ser"; C = f"{O}/m7c"
HEAD = ["solution", "D", "kind", "Delta", "M", "J", "a", "M_step", "J_step", "seconds"]
rows = {}
for f in ["m7/rows.csv", "m7c/rows.csv", "m7c/rowsq.csv", "m7c/rows49.csv"]:
    if not __import__("os").path.exists(f"{O}/{f}"): continue
    for r in csv.reader(open(f"{O}/{f}")):
        if r[1] not in rows or int(r[4]) >= int(rows[r[1]][4]): rows[r[1]] = r
HELD = {"74", "300", "4395.11"}; out = []
for D, r in rows.items():
    err, js = float(r[7]), (float(r[8]) if r[8] != "" else None)
    if js is None: raise SystemExit(f"D {D} has no J step")
    out.append([7, D, "held" if D in HELD else "node", r[2], r[4], r[5], r[6], f"{err:.1e}", f"{js:.1e}", r[10]])
key = lambda r: (r[2] == "held", float("inf") if r[1] == "inf" else -float(r[1]))
out.sort(key=key)
dst = sys.argv[1]
with open(dst, "w", newline="") as f: csv.writer(f, lineterminator="\n").writerows([HEAD] + out)
nodes = [dict(zip(HEAD, r)) for r in out if r[2] == "node"]; held = [dict(zip(HEAD, r)) for r in out if r[2] == "held"]
print(len(nodes), "nodes", len(held), "held")
for r in held: print("held D", r["D"], "miss", f"{DN.period(nodes, r['D']) - float(r['Delta']):+.2e}", "(12 nodes)")
n14 = nodes + [h for h in held if h["D"] in ("74", "300")]
for r in held:
    if r["D"] == "4395.11": print("held D 4395.11 miss", f"{DN.period(n14, '4395.11') - float(r['Delta']):+.2e}", "(14 rows: 12 nodes + D 74, 300)")
for i, r in enumerate(nodes):
    rest = nodes[:i] + nodes[i + 1:]
    try: print("leave out D", r["D"], f"{DN.period(rest, r['D']) - float(r['Delta']):+.2e}")
    except ValueError as e: print("leave out D", r["D"], "outside the rest:", e)
