"""Return maps of one state (#1202 step 2). usage: retmap_run.py KEY OUT.json   (KEY: results of retmap_data.py, ~/out1199/data/rm_KEY.npz)
x0 windows: the valley window [0.006, 0.03] (49 points plus 21 in [0.0135, 0.0155]) and the global window geomspace(0.003, 0.95, 40);
phases 0, pi/4, pi/2, 3 pi/4; both directions in theta; the map over pi (the metric's self-similarity) and over 2 pi (hp's Delta)."""
import json
import sys
import time

import numpy as np

sys.path.insert(0, "/home/sprite/out1199/scripts")
import retmap as R  # noqa: E402

key, out = sys.argv[1], sys.argv[2]
grid_step = 1
for a in sys.argv[3:]:
    if a.startswith("--thin="):
        grid_step = int(a[7:])
z = np.load("/home/sprite/out1199/data/rm_%s.npz" % key)
meta = json.loads(str(z["meta"]))
M, Delta = meta["M"], meta["Delta"]
om = 2 * np.pi / Delta
xi, C = z["xi"][::grid_step], z["C"][::grid_step]
if grid_step > 1 and xi[-1] != z["xi"][-1]:  # keep the last point
    xi, C = np.append(xi, z["xi"][-1]), np.vstack([C, z["C"][-1:]])
F = R.CField(xi, C, z["h"], z["hp"], om)
x_val = np.unique(np.concatenate([np.linspace(0.006, 0.03, 49), np.linspace(0.0135, 0.0155, 21)]))
x_glob = np.geomspace(0.003, 0.95, 40)
phases = [0.0, np.pi / 4, np.pi / 2, 3 * np.pi / 4]
t0 = time.time()
res = dict(key=key, D=meta["state"], M=M, Delta=Delta, omega=om, tilted=meta["tilted"], x_val=x_val.tolist(), x_glob=x_glob.tolist(), phases=phases,
           grid_step=grid_step, state=meta["state"], ends_worst=max(e["end_rel"] for e in meta["ends"]))
# fixed-x theta mean of c - x over the band (hp's own 'mean_min'), on the grid
sel = (z["xi"] >= R.XA) & (z["xi"] <= R.XB)
means = []
for i in np.where(sel)[0]:
    be, _ = R.beta(z["xi"][i])
    means.append(float(np.mean(z["C"][i] - (z["xi"][i] + z["h"] * be))))
res["mean_c_minus_x_min_band"] = min(means)
gaps = [float(np.min(z["C"][i] - (z["xi"][i] + z["h"] * R.beta(z["xi"][i])[0]))) for i in np.where(sel)[0]]
res["min_c_minus_x_band"] = min(gaps)
for name, xs in (("val", x_val), ("glob", x_glob)):
    Rm, hits = R.scan(F, xs, phases)
    res["P_" + name] = np.where(np.isfinite(Rm), Rm, None).tolist()  # (dir [fwd, bwd], phase, x0, period [pi, 2pi])
    res["hits_" + name] = {"%d,%d,%d" % k: v for k, v in hits.items()}
    print("%s %s: %d orbits in %.0fs" % (key, name, Rm.shape[0] * Rm.shape[1] * Rm.shape[2], time.time() - t0), flush=True)
json.dump(res, open(out, "w"))
