"""E2 of #1193 on a stored state: min B = 1/a^2, where it sits, c0's range, the valley of c - x, B/(D - 3).

usage: e2.py STATE.npz OUT.json [--noband]    (--noband: do not march 0.01 -> 0.02 and beyond it; for D below the sonic closing)
Fields between nodes come from marching hp's equations (march.py) from each stored node to the next, float64, rtol 1e-12; the
control is the reproduction of the stored next node (printed as march_err). Nothing is solved.
"""
import json
import sys
import time

import numpy as np

sys.path.insert(0, "/home/sprite/out1193/scripts")
import e1lib as L  # noqa: E402
from march import Marcher  # noqa: E402

args = [a for a in sys.argv[1:] if not a.startswith("--")]
opts = dict(a[2:].split("=", 1) if "=" in a else (a[2:], "1") for a in sys.argv[1:] if a.startswith("--"))
path, outp = args[0], args[1]
S = L.load(path)
D, M = S["D"], S["M"]
eps = D - 3.0
N = S["nodes"]
mr = Marcher(D, M, S["Delta"])
t0 = time.time()
X, Bs, Cs = [], [], []
march_err = []
res_hole = None
QM = dict(qS=(0.0, None), pm=(0.0, None))


def upd(x_, p_, m_, c_):
    qS = np.abs(((x_ - c_) * p_ ** 2 + (x_ + c_) * m_ ** 2) / x_).max()
    pm = (p_ ** 2 + m_ ** 2).max()
    if qS > QM['qS'][0]:
        QM['qS'] = (float(qS), float(x_))
    if pm > QM['pm'][0]:
        QM['pm'] = (float(pm), float(x_))


for b in range(len(N) - 1):
    x0, x1 = N[b]["x"], N[b + 1]["x"]
    if "noband" in opts and abs(x0 - 0.01) < 1e-9:
        # below the closing the band meets x = c: march from each end until min(c - x) falls to 3e-4 (terminal event), skip the rest
        from scipy.integrate import solve_ivp
        ev = lambda x, y: float(np.min(y[3 * M:]) - x) - 3e-4  # noqa: E731
        ev.terminal = True
        hole = [None, None]
        for tag, nd0, xend in (("fwd", N[b], x1), ("bwd", N[b + 1], x0)):
            y0 = np.concatenate([nd0["p"], nd0["m"], nd0["a"], nd0["c"]])
            sol = solve_ivp(mr.rhs, (nd0["x"], xend), y0, method="DOP853", rtol=1e-12, atol=1e-14, events=ev, dense_output=True)
            xe = sol.t[-1]
            xs_ = np.linspace(nd0["x"], xe, 200)
            Yd = sol.sol(xs_)
            if tag == "fwd":
                hole[0] = float(xe)
                if len(X) == 0:
                    X.append(x0); Bs.append(1 / N[b]["a"] ** 2); Cs.append(N[b]["c"])
                for i_ in range(1, len(xs_)):
                    X.append(xs_[i_]); Bs.append(1 / Yd[2 * M:3 * M, i_] ** 2); Cs.append(Yd[3 * M:, i_])
            else:
                hole[1] = float(xe)
                bw = [(xs_[i_], 1 / Yd[2 * M:3 * M, i_] ** 2, Yd[3 * M:, i_]) for i_ in range(len(xs_) - 1, -1, -1)]
                for xx, bb, cc in bw:
                    X.append(xx); Bs.append(bb); Cs.append(cc)
        res_hole = hole
        continue
    if x1 / x0 > 1.4:
        xs = np.geomspace(x0, x1, 60)
    else:
        xs = np.linspace(x0, x1, 400 if (x0 >= 0.005 - 1e-12 and x1 <= 0.02 + 1e-12) else 60)
    xs[0], xs[-1] = x0, x1
    t, Y, nf = mr.march(N[b], x1, xs[1:])
    p, m, a, c = mr.fields(Y)
    nd = N[b + 1]
    march_err.append(max(float(np.max(np.abs(a[:, -1] - nd["a"])) / np.max(np.abs(nd["a"] - 1))), float(np.max(np.abs(c[:, -1] - nd["c"])) / np.max(np.abs(nd["c"])))))
    if len(X) == 0:
        X.append(x0)
        Bs.append(1 / N[0]["a"] ** 2)
        Cs.append(N[0]["c"])
    for i in range(len(t)):
        upd(t[i], p[:, i], m[:, i], c[:, i])
        X.append(t[i])
        Bs.append(1 / a[:, i] ** 2)
        Cs.append(c[:, i])
for nd in N:
    upd(nd['x'], nd['p'], nd['m'], nd['c'])
X = np.array(X)
B = np.array(Bs)
C = np.array(Cs)
res = dict(path=path.split("/")[-1], D=D, eps=eps, M=M, Delta=float(S["Delta"]), omega=float(2 * np.pi / S["Delta"]), n_pts=len(X),
           march_err_max=max(march_err), march_err_band=[e for e, nd in zip(march_err, N) if abs(nd["x"] - 0.01) < 1e-9])
res["unmarched_band_hole"] = res_hole
res["qS_max"], res["qS_max_x"] = QM['qS']
res["pm_max"], res["pm_max_x"] = QM['pm']
res["c0_min"], res["c0_max"] = float(S["c0"].min()), float(S["c0"].max())
res["c0_min_over_eps"], res["c0_max_over_eps"] = res["c0_min"] / eps, res["c0_max"] / eps
Bh = 1 / S["ah"] ** 2
res["Bh_min"], res["Bh_max"] = float(Bh.min()), float(Bh.max())
res["Bh_min_over_eps"], res["Bh_max_over_eps"] = res["Bh_min"] / eps, res["Bh_max"] / eps
g_h = eps * (S["ah"] ** 2 - 1)
res["gbar"] = float(np.mean(g_h))
# min B over the domain x in [x_first, x_last_node]
Bx = B.min(axis=1)
i = int(Bx.argmin())
if 0 < i < len(X) - 1 and X[i + 1] - X[i - 1] < 0.5 * X[i]:  # parabola through the three samples in x, on the theta-min curve
    xq = np.polyfit(X[i - 1:i + 2], Bx[i - 1:i + 2], 2)
    xmin = float(-xq[1] / (2 * xq[0])) if xq[0] > 0 else float(X[i])
    Bmin = float(np.polyval(xq, xmin)) if xq[0] > 0 else float(Bx[i])
else:
    xmin, Bmin = float(X[i]), float(Bx[i])
res["Bmin"], res["Bmin_x"], res["Bmin_theta_index"] = Bmin, xmin, int(B[i].argmin())
res["Bmin_over_eps"] = Bmin / eps
res["Bmin_at_edge"] = bool(i in (0, len(X) - 1))
# the same on the nodes only (what the stored table alone gives)
res["Bmin_nodes_only"] = float(min((1 / nd["a"] ** 2).min() for nd in N))
# B at fixed x on nodes: theta-min and theta-max over eps
for xq_ in (0.1, 0.3, 0.5):
    nd = min(N, key=lambda q: abs(q["x"] - xq_))
    Bn = 1 / nd["a"] ** 2
    res["B_at_x%.1f" % nd["x"]] = [float(Bn.min() / eps), float(Bn.max() / eps)]
# valley of c - x on 0 < x <= 0.5
gap = C - X[:, None]
gx = gap.min(axis=1)
sel = np.where(X <= 0.5)[0]
j = int(sel[np.argmin(gx[sel])])
if 0 < j < len(X) - 1 and X[j + 1] - X[j - 1] < 0.5 * X[j]:
    q = np.polyfit(X[j - 1:j + 2], gx[j - 1:j + 2], 2)
    xv = float(-q[1] / (2 * q[0])) if q[0] > 0 else float(X[j])
    gmin = float(np.polyval(q, xv)) if q[0] > 0 else float(gx[j])
else:
    xv, gmin = float(X[j]), float(gx[j])
res["valley_x"], res["valley_gap_grid"], res["valley_theta_index"] = (None, None, None) if res_hole else (xv, gmin, int(gap[j].argmin()))
if res_hole:
    xv, gmin = float('nan'), float('nan')
# between tau grid points: c is even with period pi on the half grid, interpolate by FFT zero padding at the sample nearest xv
cj = C[j]
F = np.fft.rfft(np.concatenate([cj, cj]))
Fp = np.zeros(16 * M + 1, complex)
Fp[:len(F)] = F
cf = np.fft.irfft(Fp, n=32 * M) * (32 * M / (2 * M))
res["valley_gap_between"] = float(cf.min() - X[j]) if (not res_hole and abs(X[j] - xv) < 1e-4) else None
res["valley_at_edge"] = bool(j in (sel[0], sel[-1]))
res["gap_at_nodes"] = {"%g" % nd["x"]: float((nd["c"] - nd["x"]).min()) for nd in N if nd["x"] <= 0.1}
res["seconds"] = time.time() - t0
json.dump(res, open(outp, "w"), indent=1)
print("D %.5f M %d eps %.5f | march err %.1e | c0 [%.4f, %.4f] | B_h [%.4f, %.4f] (/eps %.3f..%.3f) | min B %.5f at x %.5f th %d (/eps %.4f; nodes only %.5f)%s | valley x %s gap %s (between %s) th %s%s | q_S max %.3g | %.1fs" % (
    D, M, eps, res["march_err_max"], res["c0_min"], res["c0_max"], res["Bh_min"], res["Bh_max"], res["Bh_min_over_eps"], res["Bh_max_over_eps"],
    Bmin, xmin, res["Bmin_theta_index"], res["Bmin_over_eps"], res["Bmin_nodes_only"], " EDGE" if res["Bmin_at_edge"] else "",
    res["valley_x"], res["valley_gap_grid"], res["valley_gap_between"], res["valley_theta_index"], " EDGE" if res["valley_at_edge"] else "", res["qS_max"], res["seconds"]))
