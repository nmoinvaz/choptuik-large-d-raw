"""Add a node at x0/2 to a state: its value is the scaled centre series summed at x0/2 in 200-bit mpmath (Horner over the stored hi + lo
coefficients), rounded to hi + lo. driver.renode's centre branch overflows here (unscaled coefficients, sigma ~1e-4, kc 100).
    python -I node_half.py IN.npz OUT.npz --hp=<hp dir> [--steps=10] [--factor=1.0] [--threads=8]
--factor scales the position of the summation only (the control: the value no longer matches the node's position)."""
import json, os, sys
import numpy as np
import mpmath as mp

opt = dict(a.lstrip("-").split("=", 1) for a in sys.argv[1:] if a.startswith("--") and "=" in a)
pos = [a for a in sys.argv[1:] if not a.startswith("--")]
sys.path.insert(0, os.path.abspath(opt["hp"]))
from hpkernel import driver as drv  # noqa: E402

mp.mp.prec = 200
zh, zl, meta = np.asarray(np.load(pos[0], allow_pickle=True)["zh"], float), None, None
z = np.load(pos[0], allow_pickle=True)
zh, zl, meta = np.asarray(z["zh"], float), np.asarray(z["zl"], float), json.loads(str(z["meta"]))
M, nodes = int(meta["M"]), list(meta["nodes"])
xn = nodes[0] / 2
fac, nst, th = float(opt.get("factor", 1.0)), int(opt.get("steps", 10)), int(opt.get("threads", 8))
s = drv.make_solver(meta["D"], M, nodes=nodes, kt=meta["kt"], kc=int(meta["kc"]), ks=int(meta["ks"]), segs=meta["segs"], threads=th)
h, l = s.series(np.ascontiguousarray(zh), np.ascontiguousarray(zl), 0, True)
h, l = np.asarray(h).reshape(-1, 4 * M), np.asarray(l).reshape(-1, 4 * M)
sig = s.series_scale(0)
t = mp.mpf(xn) * fac / mp.mpf(sig)
v = [mp.mpf(0)] * (4 * M)
for k in range(h.shape[0] - 1, -1, -1):
    v = [v[i] * t + mp.mpf(float(h[k, i])) + mp.mpf(float(l[k, i])) for i in range(4 * M)]
vh = np.array([float(x) for x in v]); vl = np.array([float(x - mp.mpf(float(x))) for x in v])
assert np.isfinite(vh).all()
zh2 = np.concatenate([zh[:2 * M], vh, zh[2 * M:]]); zl2 = np.concatenate([zl[:2 * M], vl, zl[2 * M:]])
m2 = dict(meta); m2["nodes"] = [xn] + nodes
m2["segs"] = [[float(x) for x in np.linspace(xn, nodes[0], nst + 1)]] + [list(g) for g in meta["segs"]]
m2["state"] = os.path.basename(pos[1])
m2["node_half"] = dict(source=os.path.basename(pos[0]), x0=nodes[0], x_new=xn, value_factor=fac, steps_new_segment=nst)
np.savez(pos[1], zh=zh2, zl=zl2, meta=json.dumps(m2))
print(f"{pos[1]}: nodes {len(nodes)} -> {len(nodes) + 1}, new node {xn:.7g}, sum at {xn * fac:.7g}, sigma {sig:g}, t {float(t):.4g}, steps {nst}, len z {len(zh2)}")
