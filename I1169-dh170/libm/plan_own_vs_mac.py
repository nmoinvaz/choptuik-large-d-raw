"""M 32: this machine's own plan (numpy resample of the M 48 state here) against the stored Mac plan, point by point.
    python plan_own_vs_mac.py <hp dir> <raw dir>"""
import json, sys
import numpy as np
hp, raw = sys.argv[1:3]
sys.path.insert(0, hp)
import highm_check as H
ref = json.load(open(f"{raw}/anm-mac/jets_inputs/jets_inputs.json"))
inp = np.load(f"{raw}/anm-mac/jets_inputs/jets_inputs_inputs.npz")
M = 32
plan = ref["plans"][str(M)]
s, zh, zl, m = H.solver_at(M, 1)
own = s.get_segs()
zs = np.asarray(inp[f"zh_{M}"])
print("own input (numpy resample here) vs stored Mac input: entries that differ", int((zh != zs).sum()), "of", len(zh),
      "max |diff|/|x| ", float(np.max(np.abs(zh - zs) / np.maximum(np.abs(zs), 1e-300))))
print("segments", len(plan), len(own), "points", sum(len(g) for g in plan), sum(len(g) for g in own))
nd, mu, first = 0, 0.0, None
for i, (a, b) in enumerate(zip(plan, own)):
    if len(a) != len(b):
        print("segment", i, "has", len(a), "points on the Mac and", len(b), "here"); continue
    a, b = np.array(a), np.array(b)
    d = a != b
    nd += int(d.sum())
    if d.any():
        mu = max(mu, float((np.abs(a[d] - b[d]) / np.spacing(np.abs(a[d]))).max()))
print("points that differ", nd, "max |difference| in ulps of x", mu)
