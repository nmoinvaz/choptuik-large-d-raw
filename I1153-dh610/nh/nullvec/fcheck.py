#!/usr/bin/env python3
"""|F| of a state on nullvec.py's chart (the same load, start_state and Chart calls, no Jacobian): python3 i1153/../fcheck.py STATE.npz"""
import os
import sys
HP = os.path.expanduser("~/Source/choptuik-nullvec/hp")
sys.path.insert(0, HP + "/i1153")
sys.path.insert(0, HP)
from hpkernel.driver import load
from i1153.pilot import Chart, start_state
zh, zl, meta = load(sys.argv[1])
M, K = int(meta["M"]), len(meta["nodes"])
zh, zl, meta, segs_t, iv = start_state(zh, zl, meta)
ch = Chart(zh, zl, meta, int(os.environ.get("NT", "2")), 1.45e-3, 5.5, 0, 1e-30, 0.05, segs_t, iv, log=lambda m: print(m, flush=True))
print(f"{os.path.basename(sys.argv[1])}: D {meta['D']} M {M} K {K} n {len(zh)}; |F| {ch.F(zh, zl):.3e}")
