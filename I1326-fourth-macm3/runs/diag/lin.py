"""linearity of the held step at the walk's guess: diag/lin.py STATE.npz D"""
import json, sys, time
import numpy as np
from multidouble import DDLu
from second_walk import plain
from octo_corrector import load_o
from ladder_solve import C, setup
from ladder_reduce import Reduced, move, with_tail

st, D = load_o(sys.argv[1]), sys.argv[2]
meta, M = dict(st[1]), int(st[1]["M"])
z8 = plain([st], D, M, len(meta["nodes"]))
z = [C(np.array(q)) for q in z8[:4]]
quot = json.load(open(sys.argv[3]))["quotients"]
z, q = with_tail(z, M, 17, 23, None, quot)
c = setup(meta, D, 17, 500, 4, z[0])
c.tie_tail({n: v for n, v in q.items() if n > 17})
r = Reduced(c, z, None, 18)
o = (np.zeros(18), np.zeros(18))
lu = DDLu(*r.border(z))
f = r.F(z, o)
rhs = lambda f: (C(-np.append(np.asarray(f[0]), np.zeros(18))), C(-np.append(np.asarray(f[1]), np.zeros(18))))
d = lu.solve(*rhs(f))
full = np.asarray(d[0])
dh, dl, ds = full[:c.L], np.asarray(d[1])[:c.L], full[c.L:]
F0 = np.asarray(f[0])
norm = lambda x: float(np.abs(x).max())
print(f"|F| {norm(F0):.2e}, |w dh| {norm(r.w * dh):.2e}, |ds| {norm(ds):.2e}, |U ds| {norm(r.U @ ds):.2e}", flush=True)
print("gains V " + " ".join(f"{g:.0e}" for g in r.gv), flush=True)
B = r.border(z)
res = np.asarray(B[0]) @ full + np.append(F0, np.zeros(18))
print(f"linear solve residual in f64 {norm(res):.2e}", flush=True)
d0 = np.linalg.norm(r.w * dh)
for a in (1.0, 1e-1, 1e-2, 1e-3, 1e-4, 1e-5):
    zn = move(z, a * dh, a * dl)
    Fn = np.asarray(r.F(zn, o)[0])
    defect = Fn - (1 - a) * F0 + a * (r.U @ ds)
    th = np.linalg.norm(r.w * np.asarray(lu.solve(*rhs(r.F(zn, o)))[0])[:c.L]) / d0
    i = int(np.abs(defect).argmax())
    print(f"a {a:.0e}: |F| {norm(Fn):.2e}, defect {norm(defect):.2e} (row {i}), theta {th:.3g}", flush=True)
