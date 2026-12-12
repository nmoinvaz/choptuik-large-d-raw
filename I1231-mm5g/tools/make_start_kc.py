#!/usr/bin/env python3
"""Same state, new kc (and ks if given), planned afresh:  python make_start_kc.py STATE.npz OUT.npz KC [KS] [--threads=8]"""
import sys
from hpkernel.driver import load, make_solver, save
a = [x for x in sys.argv[1:] if not x.startswith("--")]
thr = int(next((x.split("=")[1] for x in sys.argv if x.startswith("--threads=")), 2))
st, out, kc = a[0], a[1], int(a[2])
zh, zl, m = load(st)
ks = int(a[3]) if len(a) > 3 else m["ks"]
s = make_solver(m["D"], m["M"], nodes=list(m["nodes"]), kt=m["kt"], kc=kc, ks=ks, threads=thr)
segs = s.plan(zh, zl, 1e-30, 0.05)
meta = dict(m, kc=kc, ks=ks, segs=[list(map(float, g)) for g in segs])
save(out, zh, zl, meta)
print(out, "D", m["D"], "M", m["M"], "kc", kc, "ks", ks, "steps", sum(len(g) - 1 for g in segs))
