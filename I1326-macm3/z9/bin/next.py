"""A and w/w_inf of the next outer point from a converged m7_wind tune record: p_final + full_step, 60 digits"""
import json, sys, mpmath as mp
mp.mp.dps = 80
d = json.load(open(sys.argv[1]))
assert d["status"] == "converged", f"{sys.argv[1]}: the tune is {d['status']}"
mid = lambda s: mp.mpf(s.strip("[]").split("+/-")[0] or 0)
h = d["history"][-1]
for p, s in zip(d["p_final"][:2], h["full_step"][:2]):
    print(mp.nstr(mid(p) + mid(s), 60))
