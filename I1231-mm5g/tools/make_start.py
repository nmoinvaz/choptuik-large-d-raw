#!/usr/bin/env python3
"""The lift's start state at M_NEW (resample_z, then s.plan(z, 1e-30, 0.05), as highm_check.lift does), saved with its plan so
that fail_tails.py can read it:  python make_start.py LOW.npz M_NEW OUT.npz [--threads=2]"""
import sys
from hpkernel.driver import load, make_solver, resample_z, save
st, Mn, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
thr = int(next((a.split("=")[1] for a in sys.argv if a.startswith("--threads=")), 2))
zh, zl, m = load(st)
nodes = list(m["nodes"])
zh, zl = resample_z(zh + zl, m["M"], Mn, len(nodes))
s = make_solver(m["D"], Mn, nodes=nodes, kt=m["kt"], kc=m["kc"], ks=m["ks"], threads=thr)
segs = s.plan(zh, zl, 1e-30, 0.05)
meta = dict(m, M=Mn, segs=[list(map(float, g)) for g in segs])
save(out, zh, zl, meta)
print(out, "D", m["D"], "M", Mn, "kc", m["kc"], "ks", m["ks"], "steps", sum(len(g) - 1 for g in segs))
