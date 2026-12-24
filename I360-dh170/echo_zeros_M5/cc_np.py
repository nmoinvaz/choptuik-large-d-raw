import sys, os, time, json
import numpy as np
sys.path.insert(0, "/home/nathan/Source/choptuik-360s5/solver/inner_stokes")
import inner_np as IN
name = sys.argv[1]
opt = dict(a.split("=") for a in sys.argv[2:])
rtol = float(opt.get("rtol", 1e-12)); atol = float(opt.get("atol", 1e-16))
dA = opt.get("dA", "0"); r0f = float(opt.get("r0f", 1.0))
x = np.array([float(v) for v in open("/home/nathan/Source/out-360s5/p_s2b.txt").read().strip().split(",")])
if dA == "ulp":
    x[0] = np.nextafter(x[0], np.inf)
else:
    x[0] += float(dA)
m = IN.Inner(5, IN.W0 * x[1], IN.Fh_from(x, 5), True)
orig = m.integrate
m.integrate = lambda Y, kind, a, b, par, rtol=rtol, atol=atol: orig(Y, kind, a, b, par, rtol, atol)
r0 = 0.0622 * r0f
t = time.time()
J, info = m.jumps((0.2, 0.25, 0.3), r0=r0, rtol=rtol)
res = {"name": name, "rtol": rtol, "atol": atol, "dA": dA, "r0": r0, "series_terms": info[1], "terr": float(info[2]) if np.isscalar(info[2]) else str(info[2]), "sec": time.time() - t}
for xi in sorted(J):
    for nu in (1, 3, 5):
        v = J[xi][nu + m.L]
        res[f"J{nu}@{xi}"] = [v.real, v.imag]
print(json.dumps(res))
