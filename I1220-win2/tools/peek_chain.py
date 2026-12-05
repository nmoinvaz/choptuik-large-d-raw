"""#1220: what a stored chain state holds, against the full solve's guess and jump state at the same D."""
import os
import sys

import numpy as np

HP = "D:/choptuik-i1177/hp"
sys.path.insert(0, HP)
from octo_corrector import load_o  # noqa: E402
from form_s import a_to_s, scale_s  # noqa: E402

R = "C:/Users/nathan/Source/raw-pinned-i1177"
W = "C:/Users/nathan/Source/raw-i1177-win2/I1177-win2/below216/D206.0"
chain = f"{R}/T138-win2/chain_o/anm_pin3_D206.0000.npz"
z, m = load_o(chain)
print("chain:", {k: (v if not isinstance(v, (list, dict)) or len(str(v)) < 120 else str(v)[:120]) for k, v in m.items() if k != "segs"})
print("parts", len(z), "len", len(z[0]), "Delta", repr(float(z[0][-1])), repr(float(z[1][-1])))
M, nodes = int(m["M"]), list(m["nodes"])
K = len(nodes)
g, mg = load_o(f"{W}/guess/guess_D206.0000.npz")
j, mj = load_o(f"{W}/jump/jump_s_D206.0000.npz")
print("guess:", {k: v for k, v in mg.items() if k in ("D_str", "M", "nodes", "kt", "kc", "ks", "form", "hmob", "kfreeze", "parts")}, "len", len(g[0]))
print("jump :", {k: v for k, v in mj.items() if k in ("D_str", "M", "nodes", "kt", "kc", "ks", "form", "hmob", "kfreeze", "parts", "held")}, "len", len(j[0]))
v = sum(np.asarray(p) for p in z[:2])
zs = a_to_s([v], M, K)[0]
print("a_to_s len", len(zs), "Delta", repr(zs[-1]))
gs = sum(np.asarray(p) for p in g[:2])
js = sum(np.asarray(p) for p in j[:2])
print("Delta: chain %.16f guess %.16f jump %.16f" % (zs[-1], gs[-1], js[-1]))
dc = scale_s(zs, 206.0, M, K) - scale_s(js, 206.0, M, K)
dg = scale_s(gs, 206.0, M, K) - scale_s(js, 206.0, M, K)
print("scaled max |start - jump| (unknowns, Delta excluded): chain %.3e guess %.3e" % (np.abs(dc[:-1]).max(), np.abs(dg[:-1]).max()))
print("raw max |start - jump|: chain %.3e guess %.3e" % (np.abs((zs - js)[:-1]).max(), np.abs((gs - js)[:-1]).max()))
