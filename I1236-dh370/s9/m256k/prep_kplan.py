"""S12 step 2 input: the D 3.05 M 256 state with the kernel's plan (Solver.plan, tol 1e-32, hmax 0.05) in place of the stored
one. The state vector is unchanged. Prints the real |F| of the state on the stored plan and on the kernel plan."""
import sys
import numpy as np
from hpkernel.driver import dd_norm, load, make_solver, save

SRC, OUT = sys.argv[1], sys.argv[2]
zh, zl, m = load(SRC)
s = make_solver(m["D"], m["M"], nodes=m["nodes"], kt=m["kt"], kc=m["kc"], ks=m["ks"], threads=8)
s.set_segs(m["segs"])
print(f"stored plan: {sum(len(g) - 1 for g in m['segs'])} steps, |F| {float(dd_norm(*s.residual(zh, zl))):.3e}", flush=True)
new = [[float(x) for x in g] for g in s.plan(zh, zl, 1e-32, 0.05)]
s.set_segs(new)
Fh, Fl = (np.asarray(v) for v in s.residual(zh, zl))
print(f"kernel plan: {sum(len(g) - 1 for g in new)} steps, finite {bool(np.isfinite(Fh).all())}, |F| {float(dd_norm(Fh, Fl)):.3e}", flush=True)
save(OUT, zh, zl, dict(m, segs=new))
print("saved", OUT, flush=True)
