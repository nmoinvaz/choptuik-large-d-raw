"""Is the f64 Newton's stall on tilted mapped grids conditioning? For the exact Jacobian J (hi part) and the f64 one
J64 on a converged state: LAPACK's rcond of J, and |x64 - x| / |x| for J x = b, J64 x64 = b (b = J x_true, x_true
fixed) -- the contraction a Newton step with J64 cannot beat. Run on the tilted state and on the untilted one."""
import sys, numpy as np, scipy.linalg as sl
HP = "/Users/nathan/Source/choptuik-tilt-inward/hp"
sys.path[:0] = [HP, HP + "/i1274"]
import mode_matched as MMD, tilt_det as TD
from hpkernel.driver import load
path, tilt = sys.argv[1], sys.argv[2] == "tilt"
zh, zl, meta = load(path)
if len(sys.argv) > 3:  # the chart from another state's meta (the start of a tilted solve from an untilted state)
    meta["tilt"] = load(sys.argv[3])[2]["tilt"]
M, grid = int(meta["M"]), meta.get("map")
s = MMD.make(meta, 4)
if tilt:
    st = meta["tilt"]
    th, gp = TD.angles(M, grid)
    s.set_tilt(TD.VALLEY[0], TD.VALLEY[1], st["h_hi"], st["h_lo"], st["hp_hi"], st["hp_lo"], 0, None if grid is None else [float(g) for g in gp])
MMD.planned(s, zh, zl, 0.05)
print(path.split("/")[-1], "tilt", tilt, "|F|", MMD.residual_max(s, zh, zl), flush=True)
J = np.asarray(s.jacobian(zh, zl)[0])
J64 = np.asarray(s.jacobian_f64(zh, zl))
L = len(zh)
x_true = np.cos(0.37 * np.arange(L) + 0.1)
b = J @ x_true
lu = sl.lu_factor(J)
anorm = np.abs(J).sum(axis=0).max()
rcond = sl.lapack.dgecon(lu[0], anorm, norm="1")[0]
x = sl.lu_solve(lu, b)
x64 = sl.lu_solve(sl.lu_factor(J64), b)
nrm = lambda v: np.abs(v).max()
E = J64 - J
print(f"  cond_1(J) ~ {1 / rcond:.2e}; max|J64 - J| / max|J| {nrm(E) / nrm(J):.2e}", flush=True)
print(f"  |x - x_true|/|x_true| {nrm(x - x_true) / nrm(x_true):.2e} (J's own f64 solve)", flush=True)
print(f"  |x64 - x|/|x| {nrm(x64 - x) / nrm(x):.2e} (the step error of the f64 Jacobian: Newton's contraction)", flush=True)
# contraction of the f64 Newton iteration: |J64^-1 E| applied to a step direction (x_true)
d = sl.lu_solve(sl.lu_factor(J64), E @ x_true)
print(f"  |J64^-1 E x| / |x| {nrm(d) / nrm(x_true):.2e}", flush=True)
