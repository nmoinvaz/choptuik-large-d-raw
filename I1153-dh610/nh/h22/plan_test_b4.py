#!/usr/bin/env python3
"""#1153 h22: does a change of the plan or chart move the residual of a converged state? (t5's plan candidate, hc 15 Dec 2026)

    python3 plan_test_b4.py MODE OUT.json [--threads 1]

MODE own: Z1 = 3.01475f's converged state on its own chart and plan (the control: its recorded |F| is 2.68e-11).
MODE new: the same unknowns and D on the chart h, hp and the plan (valley steps 2819 -> 3136) of D 3.0145f's start state.
MODE coarse: as new with every other point of the valley segment's plan dropped.
MODE drop:K: as new with every K-th point of the valley segment's plan kept (and the last): drop:1 is new and must equal it bit for
bit (the harness control); drop:8 must differ from new if the kernel reads the plan (coarse equalled new to the last bit, so
coarse alone did not show that it does).
An exact solution does not depend on the contour or the steps of the Taylor marches, so own and new should agree to the
integration accuracy; a jump of the size of the builds' 1e-3 in new would be t5's plan term.
"""
import json
import os
import sys

HP = os.path.expanduser("~/Source/choptuik-1153-nh/hp")
sys.path.insert(0, HP)
sys.path.insert(0, os.path.join(HP, "i1153"))
import numpy as np  # noqa: E402
from hpkernel.driver import load  # noqa: E402

import pilot  # noqa: E402

H = os.path.expanduser("~/Source/choptuik-large-d-raw/I1153-dh610/nh/h22")
Z1 = H + "/D3.01475f/cj301475fh22_D3.014750_M384_fail.npz"
NEW = H + "/D3.0145f/h30145fqs_D3.0145_M384.npz"


def main():
    mode, out = sys.argv[1], sys.argv[2]
    threads = int(sys.argv[sys.argv.index("--threads") + 1]) if "--threads" in sys.argv else 1
    if mode not in ("own", "new", "coarse") and not mode.startswith("drop:"):
        raise SystemExit("MODE is own, new, coarse or drop:K")
    zh, zl, meta = load(Z1)
    if mode == "own":
        zh, zl, meta, segs_t, iv = pilot.start_state(zh, zl, meta)
    else:
        nh, nl, nmeta = load(NEW)
        nmeta = dict(nmeta, D=float(meta["D"]))
        _, _, nmeta, segs_t, iv = pilot.start_state(nh, nl, nmeta)
        meta = nmeta
        if mode == "coarse" or mode.startswith("drop:"):
            k = 2 if mode == "coarse" else int(mode.split(":")[1])
            b = list(meta["nodes"]).index(0.005)
            g = list(segs_t[b])
            segs_t[b] = g[::k] + ([g[-1]] if (len(g) - 1) % k else [])
    ch = pilot.Chart(zh, zl, meta, threads, 0.0, 0.0, 0, 1e-30, 0.05, segs_t, iv, lambda m: None)
    fh, fl = ch.s.residual(zh, zl)
    F = np.asarray(fh) + np.asarray(fl)
    n = 4 * ch.M
    blocks = [float(np.abs(F[b * n:(b + 1) * n]).max()) for b in range((len(F) - 1) // n)]
    rec = dict(mode=mode, D=ch.D, valley_steps=len(ch.segs[ch.b]) - 1, F=float(np.abs(F).max()), blocks=blocks,
               phase=abs(float(F[-1])), argmax_block=int(np.argmax(blocks)))
    json.dump(rec, open(out, "w"), indent=1)
    print(f"{mode}: D {ch.D}, valley steps {rec['valley_steps']}, max|F| {rec['F']:.3e}, largest block {rec['argmax_block']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
