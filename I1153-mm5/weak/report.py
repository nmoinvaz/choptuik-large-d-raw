#!/usr/bin/env python3
"""report.py [DIR] : the weak-direction tables from the nullvec.py records in DIR (default: this folder).

Per state: the six sigma, each vector's top block and bands (right vector) and its share of the Newton step's norm squared;
the step's split, the two families against D, then sigma_1 and sigma_2 by rank against D, the ratio per 2.5e-4 of D between neighbours, and the straight and log fits (la.polyfit)
with the D at which each reaches the rounding floor. Fits use la.py of the repository (solver/proof), found through
$LA_DIR or ../../../choptuik-b906/solver/proof. $DH610_DIR, when set, is the folder I1153-dh610/nh/D3.010875/diag of the raw-data
repository (dh610's own scans nhd3110r_D3.0110_M320.json and nhd310875s_D3.010875_M320.json): the plan table compares with them.
"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.environ.get("LA_DIR", os.path.expanduser("~/Source/choptuik-b906/solver/proof")))
import la  # noqa: E402

D0 = sys.argv[1] if len(sys.argv) > 1 else HERE
CONV = ["nh_D3.0200", "nh3145hr", "nh3120f", "nh3115f", "nh31125f", "nh3110f"]   # converged states: the fits use these
STARTS = ["nh3109375fs", "nh31075fs"]                                           # |F| above 1e-6 (--allow_far): not in the fits
ORDER = CONV + STARTS
# a right vector is low-k when its bands 0-0.5 and 0.5-0.8 hold at least 0.9 of it, else high-k
LOW_CUT = 0.9


def is_low(v):
    bt = v["right"]["band_total"]
    return bt[0] + bt[1] >= LOW_CUT
EPS = np.finfo(float).eps


def load(stem):
    p = os.path.join(D0, stem + ".json")
    return json.load(open(p)) if os.path.exists(p) else None


def plan_section(w, recs):
    """The same D on two plans, and my scans against dh610's. A plan changes the high-k doublet, not the low-k sigma_1."""
    ddir = os.environ.get("DH610_DIR")
    rr = load("nh3110r")
    if rr is None or recs.get("nh3110f") is None:
        return
    w("\n## Plan dependence at D 3.0110 (sigma in 1e-7; the two plans solve the same equations at the same D)\n")
    w("nh3110f is the fresh-plan state (replan_all, 2013 tilted steps at the D 3.0109375 start), nh3110r is dh610's stored-plan "
      "converged state replanned at the state (1766 tilted steps, \\|F\\| 8.76e-28 as in their scan). Columns 6 and 7 are the ratios "
      "of mine on nh3110r to dh610's on nh3110r, and of mine on nh3110f to nh3110r. sigma_5 and sigma_6 are my 6-iteration upper bounds.\n")
    dj = None
    if ddir and os.path.exists(os.path.join(ddir, "nhd3110r_D3.0110_M320.json")):
        dj = json.load(open(os.path.join(ddir, "nhd3110r_D3.0110_M320.json")))
    w("| i | mine, nh3110f | mine, nh3110r | dh610's, nhd3110r | top right block, nh3110r | mine nh3110r / dh610 | mine nh3110f / nh3110r |")
    w("|---|---|---|---|---|---|---|")
    for i in range(6):
        a = recs["nh3110f"]["vectors"][i]["sigma"]
        b = rr["vectors"][i]["sigma"]
        c = dj["singular"][i]["sigma"] if dj else float("nan")
        blk = rr["vectors"][i]["right"]["blocks"][0]["block"]
        w(f"| {i + 1} | {a * 1e7:.4f} | {b * 1e7:.4f} | {c * 1e7:.4f} | {blk} | {b / c:.4f} | {a / b:.4f} |")
    w("\nsigma_1 to sigma_4 of the two scans agree to 4 digits on the same state, so the code and the hp revision "
      "(mine b9064340b plus the step-field patch, theirs 50a92af3) are not the cause of the doublet's difference; the plan is.\n")
    a, b = recs.get("nh3109375fs"), recs.get("nh31075fs")
    if ddir and a and b and os.path.exists(os.path.join(ddir, "nhd310875s_D3.010875_M320.json")):
        dj2 = json.load(open(os.path.join(ddir, "nhd310875s_D3.010875_M320.json")))
        t = (3.010875 - b["D"]) / (a["D"] - b["D"])
        w("## D 3.010875: dh610's scan of the walk's start state (\\|F\\| 4.1e-3, 1858 tilted steps) and mine interpolated between "
          f"nh31075fs (D {b['D']:.6f}) and nh3109375fs (D {a['D']:.7f}), both start states on their own plans (sigma in 1e-7)\n")
        w("| i | mine, interpolated | dh610's nhd310875s | mine / dh610 |")
        w("|---|---|---|---|")
        for i in range(6):
            m = (1 - t) * b["vectors"][i]["sigma"] + t * a["vectors"][i]["sigma"]
            c = dj2["singular"][i]["sigma"]
            w(f"| {i + 1} | {m * 1e7:.4f} | {c * 1e7:.4f} | {m / c:.4f} |")
        w("")


def main():
    recs = {s: load(s) for s in ORDER}
    plant = load("plant")
    out = []
    w = out.append
    w("## Per state\n")
    w("| state | D | \\|F\\| | pivot max | J (s) | LU (s) | sigma_1..6 | max residual |")
    w("|---|---|---|---|---|---|---|---|")
    for s in ORDER:
        r = recs[s]
        if r is None:
            w(f"| {s} | not run | | | | | | |")
            continue
        sig = " ".join(f"{v['sigma']:.3e}" for v in r["vectors"])
        w(f"| {s} | {r['D']} | {r['F']:.1e} | {r['piv_max']:.1f} | {r['t_jac']:.0f} | {r['t_lu']:.0f} | {sig} | "
          f"{max(v['resid'] for v in r['vectors']):.1e} |")
    w("\n## Convergence of the subspace iteration: relative change of each sigma over the last iteration (its 5 to 6)\n")
    w("A Ritz value only falls as the iteration goes on, so a sigma that still changes by more than 1% is an upper bound.\n")
    w("| state | sigma_1 | sigma_2 | sigma_3 | sigma_4 | sigma_5 | sigma_6 | not converged (> 1%) |")
    w("|---|---|---|---|---|---|---|---|")
    for s in ORDER:
        r = recs[s]
        if r is None or len(r["sigma_history"]) < 2:
            continue
        h0, h1 = r["sigma_history"][-2], r["sigma_history"][-1]
        ch = [abs(a_ - b_) / b_ for a_, b_ in zip(h0, h1)]
        bad = ", ".join(f"sigma_{i + 1}" for i, c in enumerate(ch) if c > 0.01) or "none"
        w(f"| {s} | " + " | ".join(f"{c:.1e}" for c in ch) + f" | {bad} |")
    w("\n## Vectors: top right block, its band fractions (k/M bands " + "; ".join(next(r for r in recs.values() if r)["bands"]) +
      "), the vector's Delta share, and its share of the step's norm squared\n")
    for s in ORDER:
        r = recs[s]
        if r is None:
            continue
        nz2 = r["step"]["norm_dz"] ** 2
        w(f"### {s} (D {r['D']}), step |dz| {r['step']['norm_dz']:.2e}, {r['step']['share']:.4f} of it along the six\n")
        w("| i | sigma | top block (share) | band totals right | band totals left | Delta share right | \\|Delta component\\| | step share |")
        w("|---|---|---|---|---|---|---|---|")
        for i, v in enumerate(r["vectors"]):
            b = v["right"]["blocks"][0]
            bt = " ".join(f"{x:.2f}" for x in v["right"]["band_total"])
            lt = " ".join(f"{x:.2f}" for x in v["left"]["band_total"])
            sh = r["step"]["along"][i] ** 2 / nz2 if nz2 > 0 else float("nan")
            w(f"| {i + 1} | {v['sigma']:.3e} | {b['block']} ({b['share']:.2f}) | {bt} | {lt} | {v['right']['delta']:.1e} | "
              f"{v['right']['delta'] ** 0.5:.1e} | {sh:.3f} |")
        w("")
    w("## The step dz = -J^-1 F split along the six right vectors (the six's share is of |dz|^2)\n")
    w("| state | D | \\|F\\| | max\\|dz\\| | \\|dz\\| | share along the six | max\\|part along the six\\| | max\\|rest\\| | dz Delta | part Delta | rest Delta (dz - part) | part / dz in Delta |")
    w("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for s_ in ORDER:
        r = recs[s_]
        if r is None:
            continue
        st = r["step"]
        g = lambda k: f"{st[k]:.2e}" if k in st and st[k] is not None else "n/a"
        have_d = st.get("dz_delta") is not None and st.get("part_delta") is not None
        rd = f"{st['dz_delta'] - st['part_delta']:.2e}" if have_d else "n/a"
        pr = f"{st['part_delta'] / st['dz_delta']:.2f}" if have_d and st["dz_delta"] != 0 else "n/a"
        w(f"| {s_} | {r['D']} | {r['F']:.1e} | {g('max_dz')} | {g('norm_dz')} | {st['share']:.4f} | {g('max_part')} | {g('max_rest')} | "
          f"{g('dz_delta')} | {g('part_delta')} | {rd} | {pr} |")
    w("")
    have = [(recs[s_]["D"], s_) for s_ in CONV if recs[s_]]
    have.sort()
    D = np.array([d for d, _ in have])
    low = {}
    high = {}
    for d, s_ in have:
        vs = recs[s_]["vectors"]
        lo = [v["sigma"] for v in vs if is_low(v)]
        hi = [v["sigma"] for v in vs if not is_low(v)]
        low[s_] = lo
        high[s_] = hi
    w("## The two families against D (converged states; low-k: bands 0-0.8 hold >= 0.9 of the right vector; high-k: the rest)\n")
    w("| D | state | low-k sigma (those in the six) | high-k sigma a | high-k sigma b | sigma_6 (the six end here) | "
      "high a ratio to the next lower D, per 2.5e-4 | high b ratio | low ratio |")
    w("|---|---|---|---|---|---|---|---|---|")
    for i in range(len(have) - 1, -1, -1):
        d, s_ = have[i]
        lo = " ".join(f"{x:.3e}" for x in low[s_]) or "none (above sigma_6)"
        ha, hb = high[s_][0], high[s_][1]
        s6 = recs[s_]["vectors"][-1]["sigma"]
        rr = ["", "", ""]
        if i > 0:
            p = have[i - 1][1]
            dd = (d - have[i - 1][0]) / 2.5e-4
            rr[0] = f"{(ha / high[p][0]) ** (1 / dd):.4f}"
            rr[1] = f"{(hb / high[p][1]) ** (1 / dd):.4f}"
            if low[s_] and low[p]:
                rr[2] = f"{(low[s_][0] / low[p][0]) ** (1 / dd):.4f}"
        w(f"| {d:.5f} | {s_} | {lo} | {ha:.3e} | {hb:.3e} | {s6:.3e} | {rr[0]} | {rr[1]} | {rr[2]} |")
    w("")
    w("## sigma_1 and sigma_2 by rank against D (the six smallest, the families mixed)\n")
    w("| D | state | sigma_1 | sigma_2 | sigma_1 ratio to the next lower D, per 2.5e-4 | sigma_2 ratio |")
    w("|---|---|---|---|---|---|")
    S1 = np.array([recs[s_]["vectors"][0]["sigma"] for _, s_ in have])
    S2 = np.array([recs[s_]["vectors"][1]["sigma"] for _, s_ in have])
    for i in range(len(have) - 1, -1, -1):
        if i > 0:
            dd = (D[i] - D[i - 1]) / 2.5e-4
            r1 = (S1[i] / S1[i - 1]) ** (1 / dd)
            r2 = (S2[i] / S2[i - 1]) ** (1 / dd)
            w(f"| {D[i]:.5f} | {have[i][1]} | {S1[i]:.4e} | {S2[i]:.4e} | {r1:.4f} | {r2:.4f} |")
        else:
            w(f"| {D[i]:.5f} | {have[i][1]} | {S1[i]:.4e} | {S2[i]:.4e} | | |")
    floor_meas = plant["vectors"][0]["sigma"] if plant else float("nan")
    pm = max(recs[s_]["piv_max"] for _, s_ in have)
    floors = [("planted sigma_1 (control)", floor_meas), ("eps max pivot", EPS * pm), ("1e3 eps max pivot", 1e3 * EPS * pm)]
    w("\nFloors: " + ", ".join(f"{n} {v:.2e}" for n, v in floors) + "\n")
    w("## Fits of sigma against D (la.polyfit, degree 1, spread over fit choices, not an error bar), and the D where each reaches a floor\n")
    w("| family and set | quantity | model | slope | value at D 3.0109 | D at planted floor | D at 1e3 eps max pivot |")
    w("|---|---|---|---|---|---|---|")
    ser = []
    lo_idx = [i for i, (_, s_) in enumerate(have) if low[s_]]
    ser.append(("low-k, states with it", "lowest low-k", np.array([low[have[i][1]][0] for i in lo_idx]), D[lo_idx]))
    lo_le = [i for i in lo_idx if D[i] <= 3.0115 + 1e-9]
    ser.append(("low-k, D <= 3.0115", "lowest low-k", np.array([low[have[i][1]][0] for i in lo_le]), D[lo_le]))
    ser.append(("high-k, all converged", "high a", np.array([high[s_][0] for _, s_ in have]), D))
    ser.append(("high-k, all converged", "high b", np.array([high[s_][1] for _, s_ in have]), D))
    ge = [i for i in range(len(have)) if D[i] >= 3.0120 - 1e-9]
    ser.append(("high-k, D >= 3.012", "high a", np.array([high[have[i][1]][0] for i in ge]), D[ge]))
    ser.append(("high-k, D <= 3.012", "high a", np.array([high[have[i][1]][0] for i in range(len(have)) if D[i] <= 3.0120 + 1e-9]),
                D[D <= 3.0120 + 1e-9]))
    for sname, qn, Q, Dm in ser:
        if len(Q) < 3:
            w(f"| {sname} ({len(Q)}) | {qn} | too few states | | | | |")
            continue
        for model in ("straight", "log"):
            y = Q if model == "straight" else np.log(Q)
            b, a = la.polyfit(Dm, y, 1)
            at = a + b * 3.0109
            f = []
            for _, fl in (floors[0], floors[2]):
                t = fl if model == "straight" else np.log(fl)
                f.append((t - a) / b if b != 0 else float("nan"))
            v = at if model == "straight" else np.exp(at)
            w(f"| {sname} ({len(Q)}) | {qn} | {model} | {b:.3e} | {v:.3e} | {f[0]:.4f} | {f[1]:.4f} |")
    w("\n## The high-k fits against each state they were fitted to (fit / measured of sigma a, the six converged states)\n")
    w("| D | measured high a | straight fit / measured | log fit / measured |")
    w("|---|---|---|---|")
    Ha = np.array([high[s_][0] for _, s_ in have])
    bs, as_ = la.polyfit(D, Ha, 1)
    bl, al = la.polyfit(D, np.log(Ha), 1)
    for i in range(len(have) - 1, -1, -1):
        w(f"| {D[i]:.5f} | {Ha[i]:.3e} | {(as_ + bs * D[i]) / Ha[i]:.3f} | {np.exp(al + bl * D[i]) / Ha[i]:.3f} |")
    plan_section(w, recs)
    txt = "\n".join(out)
    open(os.path.join(D0, "report_tables.md"), "w").write(txt + "\n")
    print(txt)


if __name__ == "__main__":
    main()
