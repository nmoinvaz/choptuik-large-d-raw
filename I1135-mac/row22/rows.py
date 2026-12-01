import sys, time
sys.path.insert(0, "/Users/nathan/Source/choptuik-1135/solver/inner_pert")
import sympy as sp
import l2_mode as M
t0 = time.time()
rows = M.natural_raw(sp.Integer(0), "half", None, ["W", "E^t_t"])
for k, v in rows.items():
    print(k, ":", sp.expand(v), flush=True)
print("zero dict:", M.zero if hasattr(M, "zero") else "n/a")
print("time %.1f s" % (time.time() - t0))
