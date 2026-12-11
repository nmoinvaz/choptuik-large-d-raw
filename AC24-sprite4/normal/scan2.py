import sys, time, math, json
sys.path.insert(0, '/home/sprite/wac24/solver/harmony/stokes')
import embedded_eps_n as E
m = E.Normal()
kmax = int(sys.argv[1]); dl = float(sys.argv[2]); emax = float(sys.argv[3]); emin = float(sys.argv[4])
rows = []
e = emax
t0 = time.time()
while e > emin:
    g = E.collect(m, repr(e), kmax, 192)
    rows.append((e, [float(x[0]) for x in g]))
    e *= math.exp(-dl)
print("scan seconds", round(time.time()-t0,1), "points", len(rows))
brs = {}
for (e1, g1), (e2, g2) in zip(rows, rows[1:]):
    for k in range(min(len(g1), len(g2))):
        if (g1[k] > 0) != (g2[k] > 0):
            brs.setdefault(k+1, []).append((e2, e1))
for k in sorted(brs):
    print(k, [f"{0.5*(a+b):.5f}" for a, b in brs[k]])
json.dump({"brackets": {str(k): v for k, v in brs.items()}}, open(f"scan2_k{kmax}.json", "w"))
