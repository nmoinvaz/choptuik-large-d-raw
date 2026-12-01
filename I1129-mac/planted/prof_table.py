"""#1129: the dynamic-range table from prof/prof_*.json and fam/fam_*.json (README, Taylor-step route).
Prints per run: C (measurement 3, worst field), L (worst field), log10 |A_1(0)|/V and the loss with a t_0 = 0.05 t_J
start including the neutral growth (t_J/t)^2.6 for errors placed at t (an estimate, README item 4), and J2's linear fit
of L through D 250 and 1e3 at a = 2."""
import json, glob, math, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
GROW = 2.6
rows = {}
print("| D | a | bits | C (series at t_J) | L (stepping, lower estimate) | log10 A_1(0)/V | with neutral growth, t_0 0.05 t_J |")
print("|---|---|---|---|---|---|---|")
for p in sorted(glob.glob("prof/prof_*.json")):
    r = json.load(open(p))
    tag = os.path.basename(p)[5:-5]
    fam = json.load(open(f"fam/fam_{tag}.json"))
    C = fam["summary"]["C"]
    conv = r["fields"]["U"]["rows"]["100"]["conv"]
    L = r["L"]
    f0 = max(r["fields"][f]["rows"]["0"]["rel"] for f in r["fields"])
    # errors placed at t >= t_0 = 0.05 t_J grow by (t_J/t)^2.6 to the join (near-t = 0 law); seed loss at t_0
    s_list = [int(s) for s in r["fields"]["U"]["rows"]]
    def est(f):
        rr = r["fields"][f]["rows"]
        g = max(rr[str(s)]["rel"] + GROW * math.log10(100 / s) for s in s_list if s >= 5)
        return max(rr["5"]["seed"], g)
    E5 = max(est(f) for f in r["fields"])
    bits = tag.rsplit("_b", 1)[1]
    rows[tag] = (r["N"], L)
    Ls = f"{L:.2f}" if math.isfinite(L) else "not converged at t_J"
    print(f"| {r['D']:.0f} | {r['a']:g} | {bits} | {C:.2f} | {Ls} | {f0:.2f} | {E5:.2f} |")
a, b = rows["D250_a2_b641"], rows["D1000_a2_b1302"]
c1 = (b[1] - a[1]) / (b[0] - a[0]); c0 = a[1] - c1 * a[0]
print("J2 (linear in N through D 250 and 1e3, a = 2): " + ", ".join(f"D {D}: {c0 + c1 * N:.1f}" for D, N in
      (("2e4", 9999), ("1e5", 49999), ("2.5e5", 124999), ("1e6", 499999))))
