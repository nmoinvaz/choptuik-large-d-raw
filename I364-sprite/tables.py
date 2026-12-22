import json, glob, os, math, sys
R = os.path.expanduser("~/raw364f/I364-sprite")
M = sys.argv[1] if len(sys.argv) > 1 else "3"
rows = {}
meta = None
for f in sorted(glob.glob(f"{R}/inner_M{M}_u*.json")):
    d = json.load(open(f)); meta = d
    for r in d["rows"]:
        rows[r["ustar"]] = r
print(f"M = {M}: mu+ = {meta['mu_plus']:.6f}, ||V|| = {meta['V_norm']:.4f}, ||V^-1|| = {meta['Vinv_norm']:.4f}")
print("| u* | x_Phi per harmonic (mu = " + ", ".join(str(m) for m in range(-int(M), int(M) + 1) if m % 2) + ") | sum | sup on path | r(u*) |")
print("|---|---|---|---|---|")
for u in sorted(rows):
    r = rows[u]
    print(f"| {u} | {', '.join('%.4g' % x for x in r['x1_mu'])} | {sum(r['x1_mu']):.4g} | {r['x1_sup_path']:.4g} | {r['r']:.4f} |")
