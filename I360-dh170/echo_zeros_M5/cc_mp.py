import sys, time, json
sys.path.insert(0, "/home/nathan/Source/choptuik-360s5/solver/inner_stokes")
import mpmath as mp
import inner_mp as IM
dps = int(sys.argv[1]); dA = sys.argv[2]; r1 = sys.argv[3]; name = sys.argv[4]
mp.mp.dps = dps
x = [mp.mpf(s) for s in open("/home/nathan/Source/out-360s5/p_s2b.txt").read().strip().split(",")]
import os
if os.environ.get("DOUBLE") == "1":
    x = [mp.mpf(float(v)) for v in x]
x[0] += mp.mpf(dA)
M = 5
t = time.time()
if os.environ.get("DOUBLE") == "1":
    import numpy as np
    import inner_np as IN
    xf = np.array([float(v) for v in x])
    Fn = IN.Fh_from(xf, M)
    m = IM.InnerMP(M, mp.mpf(IN.W0 * xf[1]), {k: mp.mpc(v.real, v.imag) for k, v in Fn.items()})
else:
    m = IM.InnerMP(M, IM.W0() * x[1], IM.Fh_from(x, M))
Jd, info = m.jumps(mp.mpf(r1))
scale = max(1, float(info["ymax"]))
res = {"name": name, "dps": dps, "dA": dA, "r1": r1, "sec": time.time() - t, "ymax": float(info["ymax"]), "steps": info["steps"], "r0": float(info["r0"]), "jt": info["jt"]}
for nu in (1, 3, 5):
    v = Jd[nu + m.L]
    res[f"J{nu}"] = [mp.nstr(v.real, 12), mp.nstr(v.imag, 12)]
    res[f"relJ{nu}"] = float(abs(v) / scale)
print(json.dumps(res))
