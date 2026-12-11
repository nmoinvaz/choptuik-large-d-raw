"""A1 check with the independent shooting code: classify the right branch (shoot_mp.run: first line reached, D_W or D_Z) at
r* -+ eps for r* = the centre of the enclosure. The class must switch D_W -> D_Z across r* (at eps = 1e-24, 1e-28)."""
import sys, os, time, json
sys.argv = sys.argv[:1]
sys.path.insert(0, os.path.expanduser("~/wac21/solver/harmony/implosion"))
import shoot_mp as s
import mpmath as mp
mp.mp.dps = 60
cen = json.load(open(os.path.expanduser("~/outac21/runs/enclose_600.json")))
lo, hi = mp.mpf(cen["r_lo"]), mp.mpf(cen["r_hi"])
rstar = (lo + hi) / 2
s.configure("7/5", 50, 36, 70)
mp.mp.dps = 50
t0 = time.time()
for e in ["1e-20", "1e-24", "1e-28", "1e-32"]:
    eps = mp.mpf(e)
    a, na = s.run(rstar - eps)
    b, nb = s.run(rstar + eps)
    print(f"r* -+ {e}: below -> {a} ({na} steps), above -> {b} ({nb} steps)  [{time.time()-t0:.0f} s]", flush=True)
