#!/usr/bin/env python3
"""S16 step 2a output check at M 256 (criteria.md, 'Check on the run's output'): each saved dd block's hi plane against the
same block of the f64 K file. PASS if max |hi - K| <= 1e-9 max|K block| for every block. Mutation that must fail: the K
block's largest entry x (1 + 1e-6). usage: s16_check_k.py DDDIR KFILE OUT.json"""
import json, sys, os, numpy as np
ddir, kfile, out = sys.argv[1:4]
K = np.load(kfile)
nb = json.loads(str(K["meta"]))["nblocks"]
res = []
ok = True
have = sorted(int(f[9:11]) for f in os.listdir(ddir) if f.startswith("dd_block_") and f.endswith(".npz") and ".part" not in f)
print(f"{len(have)} of {nb} blocks saved: {have}")
for b in have:
    d = np.load(os.path.join(ddir, f"dd_block_{b:02d}.npz"))
    h, l = d["hi"], d["lo"]
    k = K[f"b{b}"]
    if h.shape != k.shape:
        res.append(dict(b=b, shape_hi=h.shape, shape_k=k.shape, ok=False)); ok = False; continue
    km = float(np.abs(k).max())
    diff = float(np.abs(h - k).max())
    k2 = k.copy(); i = int(np.argmax(np.abs(k2))); k2[i] *= 1 + 1e-6
    mut = float(np.abs(h - k2).max())
    lo_rel = float(np.abs(l).max()) / km
    bok = diff <= 1e-9 * km and mut > 1e-9 * km
    ok &= bok
    res.append(dict(b=b, kmax=km, diff=diff, rel=diff / km, mutated=mut, mut_rel=mut / km, lo_rel=lo_rel, ok=bok))
    print(f"block {b:2d}: max|hi-K| {diff:.2e} ({diff / km:.2e} of max|K| {km:.2e}), mutated K {mut / km:.2e}, max|lo|/max|K| {lo_rel:.2e}, {'PASS' if bok else 'FAIL'}", flush=True)
json.dump(res, open(out, "w"), indent=1)
print("PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
