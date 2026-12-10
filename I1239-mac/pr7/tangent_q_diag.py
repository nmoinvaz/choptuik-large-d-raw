"""predict_check's tangent_q case taken apart: the rust tangent (Solver.tangent_q, dF/dD from the quad-double jet)
against the Python central difference at many h, and the jet's dF/dD against the differenced one before the solve.
Run from hp/ of the PR 7 worktree: python3 tangent_q_diag.py"""
import numpy as np
from hpkernel import driver as drv
from multidouble import qd_axpy
import predict_check as C

z, meta = drv.load_q(C.QD_STATE)
s = C.solver_for(meta, z, 4)
D = float(meta["D"])
print(f"state {C.QD_STATE}: D {meta['D']!r} (float {D!r}), M {meta['M']}, L {len(z[0])}")
s_of = lambda Dx: C.solver_for(meta, z, 4, D=Dx)  # noqa: E731
s.newton_q(*z)
t = s.tangent_q(*z)
t_rs = np.asarray(t[0]) + np.asarray(t[1])
sc = float(np.abs(t_rs).max())
print(f"rust: max |t| {sc:.6e}, argmax {int(np.abs(t_rs).argmax())}")
jet = s.residual_jet_q([tuple(np.ascontiguousarray(p) for p in z)], 2)
g_jet = np.asarray(jet[1][0]) + np.asarray(jet[1][1])
F0 = np.asarray(jet[0][0]) + np.asarray(jet[0][1])
print(f"jet: max |F_0| {float(np.abs(F0).max()):.3e}, max |dF/dD| {float(np.abs(g_jet).max()):.6e}")
segs = s.get_segs()
for h in (1e-3, 1e-4, 5e-5, 1e-5, 1e-6, 1e-7, 1e-8, 1e-9, 1e-10, 1e-11, 1e-12):
    fs = []
    for Dx in (D + h, D - h):
        sx = s_of(Dx)
        sx.set_segs(segs)
        fs.append(sx.residual_q(*z))
    g = qd_axpy(-1.0, *fs[1], *fs[0])
    g = (np.asarray(g[0]) + np.asarray(g[1])) / ((D + h) - (D - h))
    q = drv.tangent_q(s, s_of, D, z, h=h, engine="py")
    t_py = np.asarray(q[0]) + np.asarray(q[1])
    eg = float(np.abs(g - g_jet).max()) / float(np.abs(g_jet).max())
    et = float(np.abs(t_py - t_rs).max()) / sc
    print(f"h {h:.0e}: dF/dD rel diff {eg:.3e} (max |g| {float(np.abs(g).max()):.3e}); tangent rel diff {et:.3e} "
          f"(max |t_py| {float(np.abs(t_py).max()):.3e}, argmax {int(np.abs(t_py - t_rs).argmax())})", flush=True)
