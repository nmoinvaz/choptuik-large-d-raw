#!/usr/bin/env python3
"""report.py [DIR] : the weak-direction tables from the nullvec.py records in DIR (default: this folder).

Per state: the six sigma, each vector's top block and bands (right vector) and its share of the Newton step's norm squared;
then sigma_1 and sigma_2 against D, the ratio per 2.5e-4 of D between neighbours, and the straight and log fits (la.polyfit)
with the D at which each reaches the rounding floor. Fits use la.py of the repository (solver/proof), found through
$LA_DIR or ../../../choptuik-b906/solver/proof.
"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.environ.get("LA_DIR", os.path.expanduser("~/Source/choptuik-b906/solver/proof")))
import la  # noqa: E402

D0 = sys.argv[1] if len(sys.argv) > 1 else HERE
ORDER = ["nh_D3.0200", "nh3145s", "nh3120f", "nh3115f", "nh31125f", "nh3110f"]
EPS = np.finfo(float).eps


def load(stem):
    p = os.path.join(D0, stem + ".json")
    return json.load(open(p)) if os.path.exists(p) else None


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
    w("\n## Vectors: top right block, its band fractions (k/M bands " + "; ".join(next(r for r in recs.values() if r)["bands"]) +
      "), the vector's Delta share, and its share of the step's norm squared\n")
    for s in ORDER:
        r = recs[s]
        if r is None:
            continue
        nz2 = r["step"]["norm_dz"] ** 2
        w(f"### {s} (D {r['D']}), step |dz| {r['step']['norm_dz']:.2e}, {r['step']['share']:.4f} of it along the six\n")
        w("| i | sigma | top block (share) | band totals right | band totals left | Delta right | step share |")
        w("|---|---|---|---|---|---|---|")
        for i, v in enumerate(r["vectors"]):
            b = v["right"]["blocks"][0]
            bt = " ".join(f"{x:.2f}" for x in v["right"]["band_total"])
            lt = " ".join(f"{x:.2f}" for x in v["left"]["band_total"])
            sh = r["step"]["along"][i] ** 2 / nz2 if nz2 > 0 else float("nan")
            w(f"| {i + 1} | {v['sigma']:.3e} | {b['block']} ({b['share']:.2f}) | {bt} | {lt} | {v['right']['delta']:.1e} | {sh:.3f} |")
        w("")
    have = [(recs[s]["D"], s) for s in ORDER if recs[s]]
    have.sort()
    D = np.array([d for d, _ in have])
    w("## sigma_1 and sigma_2 against D\n")
    w("| D | state | sigma_1 | sigma_2 | sigma_1 ratio to the next lower D, per 2.5e-4 | sigma_2 ratio |")
    w("|---|---|---|---|---|---|")
    S1 = np.array([recs[s]["vectors"][0]["sigma"] for _, s in have])
    S2 = np.array([recs[s]["vectors"][1]["sigma"] for _, s in have])
    for i in range(len(have) - 1, -1, -1):
        if i > 0:
            dd = (D[i] - D[i - 1]) / 2.5e-4
            r1 = (S1[i] / S1[i - 1]) ** (1 / dd)
            r2 = (S2[i] / S2[i - 1]) ** (1 / dd)
            w(f"| {D[i]:.5f} | {have[i][1]} | {S1[i]:.4e} | {S2[i]:.4e} | {r1:.4f} | {r2:.4f} |")
        else:
            w(f"| {D[i]:.5f} | {have[i][1]} | {S1[i]:.4e} | {S2[i]:.4e} | | |")
    floor_meas = plant["vectors"][0]["sigma"] if plant else float("nan")
    pm = max(recs[s]["piv_max"] for _, s in have)
    floors = [("planted sigma_1 (control)", floor_meas), ("eps max pivot", EPS * pm), ("1e3 eps max pivot", 1e3 * EPS * pm)]
    w("\nFloors: " + ", ".join(f"{n} {v:.2e}" for n, v in floors) + "\n")
    w("## Fits of sigma against D (la.polyfit, degree 1), and the D where each reaches a floor\n")
    w("| set | quantity | model | slope | value at D 3.0109 | D at planted floor | D at 1e3 eps max pivot |")
    w("|---|---|---|---|---|---|---|")
    sets = {"all six": np.ones(len(D), bool), "D <= 3.012": D <= 3.0120 + 1e-9}
    for sname, m in sets.items():
        if m.sum() < 3:
            continue
        for qn, Q in (("sigma_1", S1), ("sigma_2", S2)):
            for model in ("straight", "log"):
                y = Q[m] if model == "straight" else np.log(Q[m])
                b, a = la.polyfit(D[m], y, 1)
                at = a + b * 3.0109
                f = []
                for _, fl in (floors[0], floors[2]):
                    t = fl if model == "straight" else np.log(fl)
                    f.append((t - a) / b if b != 0 else float("nan"))
                v = at if model == "straight" else np.exp(at)
                w(f"| {sname} ({m.sum()}) | {qn} | {model} | {b:.3e} | {v:.3e} | {f[0]:.4f} | {f[1]:.4f} |")
    txt = "\n".join(out)
    open(os.path.join(D0, "report_tables.md"), "w").write(txt + "\n")
    print(txt)


if __name__ == "__main__":
    main()
