"""Does the pass-2 checkpoint of D 3.125 M 384 belong to the start this machine would plan? Prints the fingerprint of
(pass-1 state, plan re-made here) against the checkpoint's stored one, and the plans' difference. Solves nothing."""
import sys, os, json, numpy as np
hp = sys.argv[1]; inp = sys.argv[2]
sys.path.insert(0, hp); os.chdir(hp)
import lowD_dd, highm_check as H
zh, zl, m = H.load(os.path.join(inp, "lift1231_p1_D3.1250_M384.npz"))
ck = H.load(os.path.join(inp, "lift1231_D3.1250_M384_ckpt.npz"))[2]
s = H.make_solver(m["D"], m["M"], nodes=list(m["nodes"]), kt=m["kt"], kc=m["kc"], ks=m["ks"], threads=2)
segs2 = s.plan(zh, zl, 1e-30, 0.05)
s.set_segs(segs2)
F2 = H.dd_norm(*s.residual(zh, zl))
print("re-planned residual", F2, "| steps here", sum(len(g) - 1 for g in segs2), "| steps in ckpt meta", sum(len(g) - 1 for g in ck["segs"]))
d = max(abs(a - b) for g, h in zip(segs2, ck["segs"]) for a, b in zip(g, h)) if [len(g) for g in segs2] == [len(g) for g in ck["segs"]] else None
print("max |plan here - plan in ckpt|", d, "| same lengths", [len(g) for g in segs2] == [len(g) for g in ck["segs"]])
fp = lowD_dd.start_fingerprint(zh, zl, segs2)
fp1 = lowD_dd.start_fingerprint(zh, zl, [list(g) for g in ck["segs"]])
print("fingerprint here", fp, "| with the ckpt's plan", fp1, "| stored in ckpt", ck["start"], "| match", fp == ck["start"])
