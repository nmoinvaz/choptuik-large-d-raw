"""The jets of highm_check.py jets, as arrays instead of hashes, to size a change in their bits.

    cd <hp checkout> && python jet_dump.py <jets_inputs.json> <out.npz> [--Ms=32,48] [--threads=2]

Runs on the plans and inputs stored beside the reference (jets_inputs.json and jets_inputs_inputs.npz), as
`highm_check.py jets --compare` does: the state z_0 + h v, v = 1e-3 U(-1, 1) from default_rng(7) with v[-1] = 0, the
dd jet (Solver.residual_jet, nout 8 and 20), the qd jet (Solver.residual_jet_q, M 32 and 48), and at M 32 the
octo-double jet (Solver.residual_jet_o) of the same state: the truth the qd jet is read against. The octo kernel is
instantiated for M 32 only. Saves each as a float array of shape (nout, parts, N), keys dd_M_n, qd_M_n, od_M_n.
Run it with the interpreter of each build under test; the jets code is the same hp source in both.
"""
import json
import os
import sys

import numpy as np

hp = os.getcwd()
sys.path.insert(0, hp)
import highm_check as H  # noqa: E402

args = [a for a in sys.argv[1:] if not a.startswith("--")]
opt = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--"))
ref = json.load(open(args[0]))
inputs = np.load(args[0][:-5] + "_inputs.npz")
Ms = [int(m) for m in opt.get("Ms", "32,48").split(",")]
out = {}
for M in Ms:
    plan = ref["plans"][str(M)]
    s, zh, zl, m = H.solver_at(M, int(opt.get("threads", 2)), segs=plan)
    zh, zl = np.ascontiguousarray(inputs[f"zh_{M}"]), np.ascontiguousarray(inputs[f"zl_{M}"])
    v = 1e-3 * np.random.default_rng(7).uniform(-1, 1, len(zh))
    v[-1] = 0.0
    z = np.zeros(len(zh))
    for nout in (8, 20):
        Hs, Ls = s.residual_jet([zh, v], [zl, z], nout, 0)
        out[f"dd_{M}_{nout}"] = np.array([[np.asarray(h), np.asarray(l)] for h, l in zip(Hs, Ls)])
        F = s.residual_jet_q([(zh, zl, z, z), (v, z, z, z)], nout, 0)
        out[f"qd_{M}_{nout}"] = np.array([[np.asarray(p) for p in f] for f in F])
        if M == 32:
            G = s.residual_jet_o([[zh, zl] + [z] * 6, [v] + [z] * 7], nout)
            out[f"od_{M}_{nout}"] = np.array([[np.asarray(p) for p in g] for g in G])
        print(f"M {M} nout {nout}: " + ", ".join(f"{k} {v_.shape}" for k, v_ in out.items() if k.endswith(f"_{M}_{nout}")),
              flush=True)
import hpkernel  # noqa: E402

np.savez(args[1], **out, hpkernel=np.array(hpkernel.__file__))
print("saved", args[1])
