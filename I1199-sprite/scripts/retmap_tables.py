"""Tables of the return maps (#1202 steps 2 and 3). usage: retmap_tables.py OUTDIR"""
import json
import sys

import numpy as np

sys.path.insert(0, "/home/sprite/out1199/scripts")
import retmap as R  # noqa: E402

OUT = sys.argv[1]
RES = "/home/sprite/out1199/results/"
DAT = "/home/sprite/out1199/data/"
KEYS = [l.split()[0] for l in open("/home/sprite/out1199/scripts/states_list.txt")]
V = (0.0125, 0.0165)
rows, summary = [], {}
for key in KEYS:
    r = json.load(open(RES + "rm_%s.json" % key))
    z = np.load(DAT + "rm_%s.npz" % key)
    meta = json.loads(str(z["meta"]))
    Dval = float(key.split("_")[0][1:])
    xs = np.array(r["x_val"])
    inV = (xs >= V[0]) & (xs <= V[1])
    P = np.array(r["P_val"], dtype=float)  # (dir, phase, x0, period)
    row = dict(key=key, D=Dval, M=r["M"], A=meta["A"], omega=r["omega"], gap=r["min_c_minus_x_band"], mean=r["mean_c_minus_x_min_band"], ends=r["ends_worst"])
    for a, dn in ((0, "f"), (1, "b")):
        for pi_, pn in ((0, "pi"), (1, "2pi")):
            Q = P[a, :, :, pi_][:, inV]
            fin = np.isfinite(Q)
            row["%s_%s_finite" % (dn, pn)] = (int(fin.sum()), int(Q.size))
            if fin.any():
                A_ = np.where(fin, np.abs(Q), np.inf)
                b_, i_ = np.unravel_index(np.argmin(A_), A_.shape)
                row["%s_%s_min" % (dn, pn)] = (float(Q[b_, i_]), float(xs[inV][i_]), float(r["phases"][b_]))
                row["%s_%s_signs" % (dn, pn)] = sorted(set(np.sign(Q[fin]).tolist()))
    hits = r["hits_val"]
    th_hit = [v[1] for k, v in hits.items() if k.split(",")[0] == "0" and v[0] == "axis" and inV[int(k.split(",")[2])]]
    row["f_theta_hit"] = (float(np.min(th_hit)), float(np.median(th_hit)), float(np.max(th_hit))) if th_hit else None
    # valley point: x of the band's minimum of c - x and its angle
    sel = np.where((z["xi"] >= R.XA) & (z["xi"] <= R.XB))[0]
    best = (np.inf, None, None)
    for i in sel:
        x = z["xi"][i] + z["h"] * R.beta(z["xi"][i])[0]
        d = z["C"][i] - x
        j = int(np.argmin(d))
        if d[j] < best[0]:
            best = (float(d[j]), float(x[j]), j)
    th_v = np.pi * best[2] / r["M"]
    F = R.CField(z["xi"], z["C"], z["h"], z["hp"], r["omega"])
    pv = {}
    for dsgn, dn in ((1, "f"), (-1, "b")):
        xsv, hit = R.orbit(F, best[1], th_v, dsgn)
        pv[dn] = [xsv[0] - best[1], xsv[1] - best[1], hit]
    row["valley"] = dict(gap=best[0], x=best[1], theta=th_v, **{"P_" + k: v for k, v in pv.items()})
    rows.append(row)

# --- table 1
md = ["| D | M | tilt A | min(c - x) on the band | min over the band of <c - x>_theta | backward, x0 in [0.0125, 0.0165]: min P over pi (x0, phase) | min P over 2 pi | forward: rays that complete the period, over pi / over 2 pi (of N) | forward: theta at the axis, min / median / max | valley point (x, theta): P over pi, backward |", "|---|---|---|---|---|---|---|---|---|---|"]
for r_ in sorted(rows, key=lambda q: (-q["D"], q["M"])):
    fb = r_["b_pi_min"]
    fb2 = r_["b_2pi_min"]
    th = r_["f_theta_hit"]
    md.append("| %s | %d | %s | %+.3e | %.4f | %.4f (%.4f, %.2f) | %.4f (%.4f, %.2f) | %d of %d (π), %d of %d (2π) | %s | %.4f at (%.5f, %.3f) |" % (
        ("%.6g" % r_["D"]), r_["M"], ("%.3g" % r_["A"]) if r_["A"] else "none", r_["gap"], r_["mean"], fb[0], fb[1], fb[2], fb2[0], fb2[1], fb2[2],
        r_["f_pi_finite"][0], r_["f_pi_finite"][1], r_["f_2pi_finite"][0], r_["f_2pi_finite"][1],
        ("%.2f / %.2f / %.2f" % th) if th else "-", r_["valley"]["P_b"][0], r_["valley"]["x"], r_["valley"]["theta"]))
open(OUT + "/RM_table1.md", "w").write("\n".join(md) + "\n")
print("\n".join(md))

# --- trend with D: the valley point's backward drift over pi and 2 pi
tr = ["| D | M | gap at the valley | P_pi (backward) at the valley point | P_2pi (backward) | forward: theta at the axis from the valley point |", "|---|---|---|---|---|---|"]
pts = []
for r_ in sorted(rows, key=lambda q: (-q["D"], q["M"])):
    v = r_["valley"]
    tr.append("| %.6g | %d | %+.3e | %.5f | %.5f | %s |" % (r_["D"], r_["M"], v["gap"], v["P_b"][0], v["P_b"][1], ("%.3f" % v["P_f"][2][1]) if v["P_f"][2] else "no hit within 2π"))
    pts.append((r_["D"], r_["M"], v["P_b"][0], v["P_b"][1]))
open(OUT + "/RM_trend.md", "w").write("\n".join(tr) + "\n")
print("\n".join(tr))
pts = np.array(pts)
fits = []
for lab, sel in (("all 15 states", np.ones(len(pts), bool)), ("D <= 3.0425 (below the closing)", pts[:, 0] <= 3.0425 + 1e-9), ("M 384 only", pts[:, 1] == 384), ("M 320 only", pts[:, 1] == 320)):
    for col, nm in ((2, "P_pi"), (3, "P_2pi")):
        for deg in (1, 2):
            d, y = pts[sel, 0], pts[sel, col]
            if len(d) <= deg + 1:
                continue
            c_ = np.polyfit(d - 3.0, y, deg)
            # zero closest above D = 3 - 2 (physical interest: any zero with D > 2)
            rt = np.roots(c_)
            rt = [float(v.real + 3.0) for v in rt if abs(v.imag) < 1e-12]
            res_ = float(np.std(y - np.polyval(c_, d - 3.0)))
            fits.append(dict(sel=lab, quantity=nm, deg=deg, coef=[float(v) for v in c_], zeros_in_D=rt, rms=res_, slope_at_3p03=float(np.polyval(np.polyder(c_), 0.03)), n=int(sel.sum())))
json.dump(dict(rows=rows, fits=fits), open(RES + "rm_summary.json", "w"), indent=1, default=float)
ft = ["| states | quantity | degree | slope dP/dD at D 3.03 | rms of fit | zero(s) in D |", "|---|---|---|---|---|---|"]
for f in fits:
    ft.append("| %s (%d) | %s | %d | %+.4f | %.1e | %s |" % (f["sel"], f["n"], f["quantity"], f["deg"], f["slope_at_3p03"], f["rms"], ", ".join("%.3f" % v for v in f["zeros_in_D"]) or "none"))
open(OUT + "/RM_fits.md", "w").write("\n".join(ft) + "\n")
print("\n".join(ft))
