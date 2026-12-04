"""The octo-double jet at M 48 of the stored inputs, the truth the M 48 qd jets are read against (#1169).

    cd <hp checkout> && PYTHONPATH=<unpacked wheel> python jet_dump_o48.py <jets_inputs.json> <out.npz> [--nouts=8,20] [--qd=1]

As jet_dump.py at M 48, with the hpkernel of a build whose Solver.residual_jet_o is also instantiated at M 48 (8 and 20
coefficients). Saves od_48_n (shape (nout, 8, N)) after each nout; --qd=1 also forms the qd jet of the same build
(qd_48_n), which must equal jet_dump.py's of the 6.8.0 bump build bit for bit: the one change in that build is the octo
instantiation.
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
print("hpkernel", hpkernel.__file__, flush=True)
for nout in (int(x) for x in opt.get("nouts", "8,20").split(",")):
    t0 = time.time()
    G = s.residual_jet_o([[zh, zl] + [z] * 6, [v] + [z] * 7], nout)
    out[f"od_{M}_{nout}"] = np.array([[np.asarray(p) for p in g] for g in G])
    print(f"M {M} nout {nout}: od {out[f'od_{M}_{nout}'].shape} in {time.time() - t0:.0f} s", flush=True)
    if opt.get("qd") == "1":
        t0 = time.time()
        F = s.residual_jet_q([(zh, zl, z, z), (v, z, z, z)], nout, 0)
        out[f"qd_{M}_{nout}"] = np.array([[np.asarray(p) for p in f] for f in F])
        print(f"M {M} nout {nout}: qd {out[f'qd_{M}_{nout}'].shape} in {time.time() - t0:.0f} s", flush=True)
    np.savez(args[1], **out)
print("saved", args[1])
