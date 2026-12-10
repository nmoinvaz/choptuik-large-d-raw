"""Horizon series terms t_n = max_k |c_n(k)| (x/sigma)^n at a state, every 10th order, and the ratio per order over the last 50 (#1231).
cd hp && python3 <this> STATE.npz   (a checkpoint or a converged state; hp of the checkout that made it)"""
import sys, numpy as np
sys.path.insert(0, ".")
from hpkernel import driver as d
zh, zl, m = d.load(sys.argv[1])
M = m["M"]; nodes = list(m["nodes"])
s = d.make_solver(m["D"], M, nodes=nodes, kt=m["kt"], kc=m["kc"], ks=m["ks"], segs=m.get("segs"), threads=6)
h, l = s.series(zh, zl, 1, True); sg = s.series_scale(1)
x = 1 - nodes[-1]
c = np.abs((np.asarray(h) + np.asarray(l)).reshape(-1, 4, M)).max(axis=(1, 2))
t = c * (x / sg) ** np.arange(len(c))
print("M", M, "kc", m["kc"], "ks", m["ks"], "orders", len(c), "x", x, "sigma", sg, "segs in meta:", bool(m.get("segs")))
for n in range(0, len(t), 10): print(n, "%.2e" % t[n])
print("last 3 orders", ["%.2e" % v for v in t[-3:]], "max", "%.2e" % t[-3:].max())
r = (t[-1] / t[-51]) ** (1 / 50)
print("ratio per order over the last 50 %.4f" % r)
