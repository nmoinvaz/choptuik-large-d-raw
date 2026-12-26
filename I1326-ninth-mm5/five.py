# nodes_five.csv from the node folders of solution 5, then the misses of its polynomial
import csv, os, sys
sys.path.insert(0, os.path.expanduser("~/Source/choptuik-1326n9/hp")); import delta_nodes as Q
N = os.environ["N"] + "/nodes"; out = sys.argv[1]; Q.NODES = out
Q.make([f"{N}/{d}" for d in "s5 s5a s5b s5c s5d s5_m49 s5e s5f s5_d46".split() if os.path.exists(f"{N}/{d}/nodes.csv")])
R = list(csv.DictReader(open(out))); nodes = [r for r in R if r["kind"] == "node"]
print(len(nodes), "nodes,", len(R) - len(nodes), "held; D_low", min((r["D"] for r in nodes if r["D"] != "inf"), key=float), "largest error", max(float(r["error"]) for r in nodes))
for r in R:
    if r["kind"] != "node": print(f"held D {r['D']}: miss {abs(Q.period(nodes, r['D']) - float(r['Delta'])):.1e} (error {r['error']})")
for D, v in (("74", 1.6431440885483), ("74", 1.6431440706272), ("47", 1.8876756059357), ("46", 1.9025119658771)):
    print(f"grid 48 pts D {D}: {v} polynomial {Q.period(nodes, D):.13f} miss {Q.period(nodes, D) - v:+.1e}")
if "--mutate" in sys.argv:
    nodes[len(nodes) // 2]["Delta"] = str(float(nodes[len(nodes) // 2]["Delta"]) + 1e-6)
    print("mutated: largest held miss", f"{max(abs(Q.period(nodes, r['D']) - float(r['Delta'])) for r in R if r['kind'] != 'node'):.1e}")
