"""The start state of highm_check.py lift, built without solving (t5, 2026-12-11): the start state re-noded at its own M
(--nodes; driver.renode, h = --renode_h, with the state's own kc and ks), resampled to --M (driver.resample_z), the Taylor plan
of the result (the lift's pass-1 plan), saved once per --kcs with that kc in the meta (--ks for all).
    python -I make_start.py --hp=<hp> --start=S.npz --M=320 [--nodes=x0,x1,...] [--renode_h=0.001] --kcs=100,400 --ks=600 --out=PREFIX [--threads=8]
writes PREFIX_kc<kc>.npz"""
import os
import sys

import numpy as np

opt = dict(a.lstrip("-").split("=", 1) for a in sys.argv[1:] if a.startswith("--") and "=" in a)
sys.path.insert(0, os.path.abspath(opt["hp"]))
from hpkernel.driver import load, make_solver, renode, resample_z, save  # noqa: E402

threads = int(opt.get("threads", 8))
zh, zl, m = load(opt["start"])
D, Mo, nodes = m["D"], m["M"], list(m["nodes"])
M = int(opt["M"])
if opt.get("nodes"):
    new = [float(v) for v in opt["nodes"].split(",")]
    if new != nodes:
        s0 = make_solver(D, Mo, nodes=nodes, kt=m["kt"], kc=m["kc"], ks=m["ks"], threads=threads)
        s0.set_segs(m.get("segs") or s0.plan(zh, zl, 1e-30, 0.05))
        zh, zl = renode(s0, zh, zl, nodes, new, Mo, h=float(opt.get("renode_h", 0.001)))
        zh, zl = np.asarray(zh), np.asarray(zl)
        nodes = new
if M != Mo:
    zh, zl = resample_z(zh + zl, Mo, M, len(nodes))
kcs = [int(k) for k in opt["kcs"].split(",")]
ks = int(opt["ks"])
s = make_solver(D, M, nodes=nodes, kt=m["kt"], kc=kcs[0], ks=ks, threads=threads)
segs = s.plan(zh, zl, 1e-30, 0.05)
for kc in kcs:
    meta = dict(D=D, M=M, nodes=nodes, kt=m["kt"], kc=kc, ks=ks, segs=[list(map(float, g)) for g in segs], source=os.path.basename(opt["start"]))
    save(f"{opt['out']}_kc{kc}.npz", zh, zl, meta)
    print(f"saved {opt['out']}_kc{kc}.npz: M {M}, {len(nodes)} nodes, steps {sum(len(g) - 1 for g in segs)}")
