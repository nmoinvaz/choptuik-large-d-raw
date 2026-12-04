"""The M 48 octo-double jet of the stored inputs with z0 moved by a qd rounding (#1169, order d).

    cd <hp checkout> && PYTHONPATH=<unpacked M 48 octo wheel> python jet_perturb_o48.py <jets_inputs.json> <out.npz> [--nout=8] [--draws=2]

As ../m48o's jet_dump_o48.py, except that z0 = zh + zl gets a third part d_i = r_i 2^(floor(log2|zh_i|) - 212), r_i
uniform(-1, 1): half a qd ulp per entry, the size of the error in rounding an exact input to quad-double. The octo jet's
change under it is the sensitivity of each entry to the input at qd resolution. Draw d uses default_rng(1000 + seed0 + d) (--seed0, default 0).
--only=delta moves Delta alone, --only=nodes moves every entry but Delta. Saves od_48_<nout>_d<d> (nout, 8, N) and
pert_d<d> (the third part).
"""
import json
import os
import sys
import time

import numpy as np

hp = os.getcwd()
sys.path.insert(0, hp)
import highm_check as H  # noqa: E402

args = [a for a in sys.argv[1:] if not a.startswith("--")]
opt = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--"))
ref = json.load(open(args[0]))
inputs = np.load(args[0][:-5] + "_inputs.npz")
M = 48
plan = ref["plans"][str(M)]
s, zh, zl, m = H.solver_at(M, int(opt.get("threads", 2)), segs=plan)
zh, zl = np.ascontiguousarray(inputs[f"zh_{M}"]), np.ascontiguousarray(inputs[f"zl_{M}"])
v = 1e-3 * np.random.default_rng(7).uniform(-1, 1, len(zh))
v[-1] = 0.0
z = np.zeros(len(zh))
import hpkernel  # noqa: E402

out = {"hpkernel": np.array(hpkernel.__file__)}
nout = int(opt.get("nout", 8))
for d in range(int(opt.get("draws", 2))):
    r = np.random.default_rng(1000 + int(opt.get("seed0", 0)) + d).uniform(-1, 1, len(zh))
    e = np.floor(np.log2(np.where(zh == 0, 1.0, np.abs(zh))))
    pert = np.where(zh == 0, 0.0, r * np.exp2(e - 212))
    if opt.get("only") == "delta":
        pert[:-1] = 0.0
    elif opt.get("only") == "nodes":
        pert[-1] = 0.0
    t0 = time.time()
    G = s.residual_jet_o([[zh, zl, pert] + [z] * 5, [v] + [z] * 7], nout)
    out[f"od_{M}_{nout}_d{d}"] = np.array([[np.asarray(p) for p in g] for g in G])
    out[f"pert_d{d}"] = pert
    print(f"draw {d}: od {out[f'od_{M}_{nout}_d{d}'].shape} in {time.time() - t0:.0f} s", flush=True)
    np.savez(args[1], **out)
print("saved", args[1])
