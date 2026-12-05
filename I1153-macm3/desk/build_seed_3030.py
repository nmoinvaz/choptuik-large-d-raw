"""Resample dh610's converged M 320 D 3.030 state (raw I1153-dh610/pilot/p5y_D3.0300_M320.npz) onto M 384 in macm3's chart.
Meta (plan 2391 steps, iv 9, A 2.5e-3) is that of q384a_D3.0320_M384_fail.npz; pilot.py --D 3.030 sets D. Delta keeps dh610's dd value.
Usage: build_seed_3030.py P5Y.npz Z1.npz OUT.npz"""
import sys, json, numpy as np
from hpkernel.driver import resample_z_numpy
p5y, z1, out = sys.argv[1:4]
a = np.load(p5y, allow_pickle=True); b = np.load(z1, allow_pickle=True)
zh = np.asarray(a["zh"]); zl = np.asarray(a["zl"]); K = 21
assert len(zh) == 88 * 320 + 1 and len(b["zh"]) == 88 * 384 + 1
r, _ = resample_z_numpy(zh, 320, 384, K)
r = np.array(r, dtype=float); rl = np.zeros_like(r)
r[-1], rl[-1] = zh[-1], zl[-1]
assert r.shape == b["zh"].shape and np.isfinite(r).all()
keys = {k: b[k] for k in b.files}
keys["zh"], keys["zl"] = r, rl
np.savez(out, **keys)
d = r[:-1] - np.asarray(b["zh"])[:-1]
print("seed written", out, "| Delta", repr(r[-1]), "| 2-norm to Z1 (D 3.032 M 384):", np.linalg.norm(d), "max", abs(d).max())
print("meta D", json.loads(str(b["meta"]))["D"], "iv", json.loads(str(b["meta"]))["iv"], "keys", sorted(keys))
