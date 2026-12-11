#!/usr/bin/env python3
"""#1153: the unknowns of state B on the chart and plan (h, h', segs, D) of state A, saved as a state for jac_diag --blocks_only.

    python3 -I cross_eval.py A.npz B.npz OUT.npz [--mutate=same]

--mutate=same writes A's own unknowns instead (the control: its |F| must equal A's own build |F| to 1e-9 relative, which the caller checks)."""
import os
import sys

HP = os.path.expanduser("~/Source/choptuik-1153-nh/hp")
sys.path.insert(0, HP)
sys.path.insert(0, os.path.join(HP, "i1153"))
from hpkernel.driver import load, save  # noqa: E402

args = [x for x in sys.argv[1:] if not x.startswith("--")]
ah, al, am = load(args[0])
bh, bl, bm = load(args[1])
if "--mutate=same" in sys.argv:
    bh, bl = ah, al
meta = dict(am)
meta["Delta"] = float(bh[-1])
save(args[2], bh, bl, meta)
print("wrote", args[2], "unknowns of", "A" if "--mutate=same" in sys.argv else "B", "on A's chart and plan")
