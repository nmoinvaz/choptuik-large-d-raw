"""Markdown tables for REPORT.md from results/*.json (all numbers come from those files). usage: make_tables.py OUTDIR"""
import glob
import json
import os
import sys

import numpy as np

out = sys.argv[1]
os.makedirs(out, exist_ok=True)
R = "/home/sprite/out1196/results/"
KEYS = ["D4", "D3.1", "D3.05", "D3.045", "D3.0425", "D3.04"]
J = {k: json.load(open(R + "discs_%s.json" % k)) for k in KEYS}


def sci(x, n=3):
    return "-" if x is None or (isinstance(x, float) and not np.isfinite(x)) else ("%." + str(n) + "e") % x


def label(tag):
    return tag.replace("node ", "node ").replace("valley", "valley (x_v)")


# ---------------------------------------------------------------- A1: radius, estimator, direction
L1 = ["| D | M | x_a | how | g = min c − x_a | R (two-term, field) | R DS sup (K/2..K) | R DS Hankel | R LS3 | spread of the four (max/min) | φ (rad) | sign flips per order | R·ω/g | R·M·ω/g |", "|" + "---|" * 14]
L2 = ["| D | x_a | R | d_strip = √(x_a² + x_c²) | R / d_strip | d_valley = \\|x_v − x_a\\| | R / d_valley | limited by | strip β_c of the node | η₀ = √(2g/κ) | η₀ / β_c |", "|" + "---|" * 11]
for k in KEYS:
    d = J[k]
    info = d["info"]
    for r in d["rows"]:
        if r["tag"].startswith(("left", "right")):
            continue
        h = r["head"]
        sp = r["estimator_spread"]
        how = "stored" if r["how"].startswith("stored") else ("marched" if "marched" in r["how"] else r["how"])
        flag = " (x = 0, see text)" if r["flag_x0"] else ""
        L1.append("| %.4f | %d | %.6f%s | %s | %s | %s (%s) | %s | %s | %s | %.2f | %.3f | %.2f | %.3f | %.1f |" % (
            d["D"], d["M"], r["x"], "", how, sci(r["g"], 3), sci(h["R"]), h["field"], sci(r["fields"]["all"]["ds_half"]), sci(r["hankel_ds"][1]), sci(r["fields"]["all"]["ls3"]),
            sp[1] / sp[0], h["phi"], h["sign_fraction"], r["R_omega_over_g"], r["R_omega_over_g"] * d["M"]) if False else
            "| %.4f | %d | %.6f%s | %s | %s | %s (%s) | %s | %s | %s | %.2f | %.3f | %.2f | %.3f | %.1f |" % (
            d["D"], d["M"], r["x"], flag, how, sci(r["g"], 3), sci(h["R"]), h["field"], sci(r["fields"]["all"]["ds_half"]), sci(r["hankel_ds"][1]), sci(r["fields"]["all"]["ls3"]),
            sp[1] / sp[0], h["phi"], h["sign_fraction"], r["R_omega_over_g"], r["R_omega_over_g"] * d["M"]))
        ds = float(np.hypot(r["x"], info["xc"]))
        dv = abs(info["xv"] - r["x"]) if info["xv"] is not None else None
        rd = (h["R"] / dv) if (dv is not None and dv > 1e-12) else 0.0
        if r["flag_x0"]:
            lim = "x = 0 (equations' regular singular point): R >= x_a"
        elif h["R"] / ds < 0.2 and rd < 0.5:
            lim = "neither: local, R ∝ g"
        elif h["R"] / ds >= 0.5:
            lim = "strip singularity not excluded (R/d_strip >= 0.5)"
        else:
            lim = "local (R/d_strip < 0.5, R/d_valley < 0.5)"
        eta0 = (2 * r["g"] / r["kappa"]) ** 0.5 if r["kappa"] > 0 else float("nan")
        L2.append("| %.4f | %.6f | %s | %s | %.1e | %s | %s | %s | %s | %.3f | %.2f |" % (
            d["D"], r["x"], sci(h["R"]), sci(ds), h["R"] / ds, (("0 (at the valley)" if dv < 1e-12 else sci(dv)) + (" (≈, dh610's ξ)" if info["tilted"] else "")) if dv is not None else "n/a", ("%.1e" % (h["R"] / dv)) if (dv is not None and dv > 1e-12) else "-", lim, "%.3f" % r["beta_c"], eta0, eta0 / r["beta_c"]))
open(out + "/A1_radii.md", "w").write("\n".join(L1) + "\n")
open(out + "/A2_limits.md", "w").write("\n".join(L2) + "\n")

# ---------------------------------------------------------------- B: ladders
LB = ["| D | side | g | x_a | R | φ | sign flips | R·ω/g |", "|---|---|---|---|---|---|---|---|"]
for k in KEYS:
    d = J[k]
    for r in d["rows"]:
        if r["tag"].startswith(("left", "right")):
            h = r["head"]
            LB.append("| %.4f | %s | %.1e | %.6f | %s | %.3f | %.2f | %.3f |" % (d["D"], r["tag"].split()[0], r["g"], r["x"], sci(h["R"]), h["phi"], h["sign_fraction"], r["R_omega_over_g"]))
open(out + "/B_ladder.md", "w").write("\n".join(LB) + "\n")
allr = [(d["D"], d["M"], r) for d in J.values() for r in d["rows"] if not r["flag_x0"] and d["D"] < 3.5]
v = np.array([r["R_omega_over_g"] * M for D, M, r in allr])
open(out + "/B_stats.txt", "w").write("n %d  R*omega*M/g: median %.1f, min %.1f, max %.1f, std %.1f; R*omega/g: median %.3f min %.3f max %.3f\n" % (
    len(v), np.median(v), v.min(), v.max(), v.std(), np.median([r["R_omega_over_g"] for D, M, r in allr]), min(r["R_omega_over_g"] for D, M, r in allr), max(r["R_omega_over_g"] for D, M, r in allr)))
phis = np.array([r["head"]["phi"] for D, M, r in allr if r["head"]["kind"] == "pair"])
open(out + "/B_stats.txt", "a").write("phi over %d low-D discs (D <= 3.1, pairs): median %.3f min %.3f max %.3f; |phi - pi/2| median %.3f max %.3f\n" % (len(phis), np.median(phis), phis.min(), phis.max(), np.median(abs(phis - np.pi / 2)), np.max(abs(phis - np.pi / 2))))

# ---------------------------------------------------------------- C: M dependence (float64)
md = json.load(open(R + "mdep.json"))
LC = ["| state | M | x_a | R | φ | R·M | R·M·ω/g | note |", "|---|---|---|---|---|---|---|---|"]
for r in md:
    om = 2 * np.pi / 1.0
    LC.append("| %s | %d | %.3f | %s | %.3f | %.4f | %.1f | %s |" % (r["label"], r["M"], r["x"], sci(r["R"]), r["phi"], r["R"] * r["M"], r["kappa_R"] * r["M"], "x = 0" if r["flag_x0"] else ""))
open(out + "/C_mdep_f64.md", "w").write("\n".join(LC) + "\n")

# ---------------------------------------------------------------- D: exact arithmetic
LD = ["| state | M | x_a | g | K | digits | R exact, field c | φ exact (c) | R exact, range over p, m, a, c | R float64 (c; same K and scale) | R exact / R float64 (c) | R_exact·M·ω/g (c) |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
for f in sorted(glob.glob(R + "mp2_*.json"), key=lambda q: (os.path.basename(q)[4:].split("_M")[0], int(os.path.basename(q).split("_M")[1].split("_")[0]))):
    e = json.load(open(f))
    nm = os.path.basename(f)[4:-5].replace("_dps50", "")
    a_, b_ = e["mp"]["c"], e["f64"]["c"]
    rr = [e["mp"][q]["R"] for q in "pmac"]
    note = " (x = 0)" if abs(a_["R"] - e["xa"]) < 0.01 * e["xa"] and abs(a_["phi"] - np.pi) < 0.1 else ""
    LD.append("| %s | %d | %.3f | %.3e | %d | %d | %s%s | %.3f | %s .. %s | %s | %.2f | %.1f |" % (nm, e["M"], e["xa"], e["gap"], e["K"], e["dps"], sci(a_["R"]), note, a_["phi"], sci(min(rr)), sci(max(rr)), sci(b_["R"]), a_["R"] / b_["R"], a_["R"] * e["M"] * e["omega"] / e["gap"]))
open(out + "/D_exact.md", "w").write("\n".join(LD) + "\n")
LD2 = ["| state | order k | sup\\|c_k\\| exact | sup\\|c_k\\| float64 | relative difference (sup over θ, max over fields) |", "|---|---|---|---|---|"]
for f in sorted(glob.glob(R + "mp2_*.json")):
    e = json.load(open(f))
    nm = os.path.basename(f)[4:-5]
    for k in (5, 10, 20, 40, 80, 120, min(e["K"], 200)):
        LD2.append("| %s | %d | %.2e | %.2e | %.1e |" % (nm, k, e["N_mp"]["c"][k], e["N_f64"]["c"][k], e["rel_diff"][k]))
open(out + "/D2_coeff_agreement.md", "w").write("\n".join(LD2) + "\n")

# ---------------------------------------------------------------- E: complex theta
LE = ["| D | point | x_a | g | R | η₀ = √(2g/κ) | β_c at f = 0.5 | evaluable \\|Im θ\\| ≤ | min \\|x − c\\| / g in range (f = 0.5, +φ) | model 1 − (range/η₀)² | zeros in range | min \\|x + c\\| / g |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
for k in KEYS:
    p = R + "ctheta_%s.json" % k
    if not os.path.exists(p):
        continue
    c = json.load(open(p))
    for r in c["rows"]:
        q = [z for z in r["res"] if z["f"] == 0.5 and z["sign"] == 1][0]
        LE.append("| %s | %s | %.6f | %.2e | %.2e | %.3f | %.3f | %.3f | %.3f | %.3f | %d | %.1f |" % (k.replace("D", ""), r["tag"], r["x"], r["g"], r["R"], r["eta0"], q["beta"], q["bmax"], q["min_F1_over_g"], 1 - (q["bmax"] / r["eta0"]) ** 2, len(q["zeros_in_strip"]), q["min_F2_box"] / r["g"]))
open(out + "/E_ctheta.md", "w").write("\n".join(LE) + "\n")
print("tables in", out)
