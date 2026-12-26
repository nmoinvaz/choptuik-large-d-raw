# sol.py SOL OUT DIR...: OUT from the node folders (later ones override), then the misses of the polynomial and a shifted node
import csv, os, sys
sys.path.insert(0, os.path.expanduser("~/Source/choptuik-1326n9/hp")); import delta_nodes as Q
N = os.environ["N"] + "/nodes"; sol, out = sys.argv[1], sys.argv[2]; Q.NODES = out
Q.make([f"{N}/{d}" for d in sys.argv[3:]])
R = list(csv.DictReader(open(out))); nodes = [r for r in R if r["kind"] == "node"]
print(len(nodes), "nodes,", len(R) - len(nodes), "held; D_low", min((r["D"] for r in nodes if r["D"] != "inf"), key=float), "largest error", max(float(r["error"]) for r in nodes))
miss = lambda: max((abs(Q.period(nodes, r["D"]) - float(r["Delta"])), r["D"]) for r in R if r["kind"] != "node")
for r in R:
    if r["kind"] != "node": print(f"held D {r['D']}: miss {abs(Q.period(nodes, r['D']) - float(r['Delta'])):.1e} (error {r['error']})")
nodes[len(nodes) // 2]["Delta"] = str(float(nodes[len(nodes) // 2]["Delta"]) + 1e-6); print(f"one node shifted 1e-6: largest held miss {miss()[0]:.1e}")
