"""Writes the markdown tables of REPORT.md from the JSON/CSV results (so that no number is typed by hand): results/tables/*.md"""
import csv
import glob
import json
import os

import numpy as np

R = "/home/sprite/out1193/results/"
os.makedirs(R + "tables", exist_ok=True)
E1 = {4.0: "d4hm_p1_D4.0000_M128", 3.7: "highm15_D3.7000_M256", 3.5: "lowDmac15_D3.5000_M160", 3.1: "lowDhm_x0.000313-0.95_D3.1000_M320",
      3.05: "lowDhm_x0.000157-0.975_D3.0500_M384", 3.045: "lowDhm_x0.000157-0.975_D3.0450_M384", 3.0425: "pilot_D3.0425_M320", 3.04: "p5s_D3.0400_M320"}
ld = lambda stem: json.load(open(R + "e1_%s.json" % stem))  # noqa: E731
l2 = lambda stem: json.load(open(R + "e2/%s.json" % stem))  # noqa: E731
sig = {}
for r in csv.DictReader(open(R + "sigma.csv")):
    sig[(round(float(r["D"]), 5), int(r["M"]))] = r


def pooled(fields):
    return np.array([fields[nm]["ds"] for nm in "UVcX"]).min(axis=0)


def w(name, lines):
    open(R + "tables/%s.md" % name, "w").write("\n".join(lines) + "\n")


# ---- E1 centre
L = ["| D | state | M | x_c, Domb-Sykes | x_c, log-linear fit | windows' spread of x_c (DS) | nodes: converges at / diverges at | strip estimate β c₀min/ω | x_c / strip | valley x_v | x_c / x_v |",
     "|---|---|---|---|---|---|---|---|---|---|---|"]
for D, a in E1.items():
    e, e2 = ld(a), l2(a)
    c = e["centre"]
    cs = np.sqrt(pooled(c["fields"]))
    cn = [(r["x"], r["err"]["U"] < 1e-3) for r in c["nodes"]]
    ok = max([x for x, g in cn if g], default=None)
    bad = min([x for x, g in cn if not g], default=None)
    xv = e2["valley_x"]
    L.append("| %.4f | `%s` | %d | %.3e | %.3e | %.3e to %.3e | %.6g / %.6g | %.3e | %.2f | %s | %s |" % (
        D, e["path"][:-4], e["M"], c["rho_x_ds"], c["rho_x_ls3"], cs.min(), cs.max(), ok, bad, e["rho_x_strip_pred"], c["rho_x_ds"] / e["rho_x_strip_pred"],
        ("%.5f" % xv) if xv else "not measured", ("%.3f" % (c["rho_x_ds"] / xv)) if xv else "-"))
w("e1_centre", L)

# ---- E1 horizon + overlap
L = ["| D | M | ρ_w raw | ρ_w clean | windows' spread of ρ_w, raw (DS) | nodes: converges at / diverges at | lower edge x = √(1-ρ_w), raw | clean | margin x_c − edge, raw | clean | ρ_z + ρ_w − 1, raw | overlap |",
     "|---|---|---|---|---|---|---|---|---|---|---|---|"]
for D, a in E1.items():
    e = ld(a)
    h, hc, c = e["horizon"]["raw"], e["horizon"]["clean"], e["centre"]
    hs = pooled(h["fields"])
    hn = [(r["x"], r["err"]["U"] < 1e-6) for r in h["nodes"] if r["w_over_rho"] < 2.0]
    ok = min([x for x, g in hn if g], default=None)
    bad = max([x for x, g in hn if not g and (ok is None or x < ok)], default=None)
    L.append("| %.4f | %d | %.4f | %.4f | %.4f to %.4f | %s / %s | %.4f | %.4f | %.4f | %.4f | %.4f | %s |" % (
        D, e["M"], h["rho_w_ds"], hc["rho_w_ds"], hs.min(), hs.max(), ("%.3f" % ok) if ok else "-", ("%.3f" % bad) if bad else "-",
        np.sqrt(max(0, 1 - h["rho_w_ds"])), np.sqrt(max(0, 1 - hc["rho_w_ds"])), e["overlap"]["raw"]["margin_x"], e["overlap"]["clean"]["margin_x"],
        c["rho_z_ds"] + h["rho_w_ds"] - 1, "no" if not e["overlap"]["raw"]["overlap"] else "yes"))
w("e1_horizon", L)

# ---- M dependence
L = ["| D | M | x_c (DS) | strip estimate | x_c / strip | β e^(−βM) | horizon edge x, raw | clean |", "|---|---|---|---|---|---|---|---|"]
for pat in ("e1_lowD_D4.0000_M48", "e1_d4hm_D4.0000_M96", "e1_d4hm_p1_D4.0000_M128", "e1_highm15_D3.7000_M80", "e1_highm15_D3.7000_M96", "e1_highm15_D3.7000_M128",
            "e1_highm15_D3.7000_M160", "e1_highm15_D3.7000_M192", "e1_highm15_D3.7000_M256", "e1_lowDhm_x0.000313-0.95_D3.1000_M256", "e1_lowDhm_x0.000313-0.95_D3.1000_M320",
            "e1_lowDhm_x0.000157-0.975_D3.0500_M256", "e1_lowDhm_x0.000157-0.975_D3.0500_M320", "e1_lowDhm_x0.000157-0.975_D3.0500_M384",
            "e1_lowDhm_x0.000157-0.975_D3.0450_M320", "e1_lowDhm_x0.000157-0.975_D3.0450_M384"):
    e = json.load(open(R + pat + ".json"))
    h, hc = e["horizon"]["raw"], e["horizon"]["clean"]
    L.append("| %.4f | %d | %.3e | %.3e | %.2f | %.1e | %.4f | %.4f |" % (e["D"], e["M"], e["centre"]["rho_x_ds"], e["rho_x_strip_pred"],
             e["centre"]["rho_x_ds"] / e["rho_x_strip_pred"], np.exp(-e["beta_p1"] * e["M"]) * e["beta_p1"], np.sqrt(max(0, 1 - h["rho_w_ds"])), np.sqrt(max(0, 1 - hc["rho_w_ds"]))))
w("e1_mdep", L)

# ---- truncation reach
L = ["| D (state M) | M_cut | centre converges up to x | horizon converges down to x | gap (horizon edge − centre reach) |", "|---|---|---|---|---|"]
for f in ("reach_D4", "reach_highm15_D3.7000_M256", "reach_lowDmac15_D3.5000_M160", "reach_lowDhm_x0.000313-0.95_D3.1000_M320", "reach_lowDhm_x0.000157-0.975_D3.0500_M384"):
    r = json.load(open(R + f + ".json"))
    for Mc, c in r["cuts"].items():
        cc, hh = c["centre"]["58"], c["horizon"]["58"]
        L.append("| %.4f (%d) | %s | %.4f | %.3f | %.3f |" % (r["D"], r["M"], Mc, cc, hh, hh - cc))
w("e1_reach", L)

# ---- E2 table
L = ["| D | M | valley x_v | valley gap min(c−x) | min B | at x (θ index) | B_min/(D−3) | B_h/(D−3) over θ | c₀ min .. max | ε·max q_S | march vs stored node |", "|---|---|---|---|---|---|---|---|---|---|---|"]
for D, a in E1.items():
    r = l2(a)
    L.append("| %.4f | %d | %s | %s | %.5f | %.5f (%d) | %.4f | %.3f .. %.3f | %.4f .. %.4f | %.3f | %.1e |" % (
        D, r["M"], ("%.5f" % r["valley_x"]) if r["valley_x"] else "not measured", ("%.3e" % r["valley_gap_grid"]) if r["valley_gap_grid"] is not None else "not measured",
        r["Bmin"], r["Bmin_x"], r["Bmin_theta_index"], r["Bmin_over_eps"], r["Bh_min_over_eps"], r["Bh_max_over_eps"], r["c0_min"], r["c0_max"], r["eps"] * r["qS_max"], r["march_err_max"]))
w("e2_main", L)

# ---- E2 scan
rows = {}
for f in glob.glob(R + "e2/*.json"):
    r = json.load(open(f))
    D = round(r["D"], 5)
    if D not in rows or r["M"] >= rows[D]["M"]:
        rows[D] = r
L = ["| D | ε = D−3 | M | B_min/ε | B_h/ε (min .. max) | c₀min/ε | c₀max/ε | x_v | x_v/ε | ε·q_S,max | p²+m² max |", "|---|---|---|---|---|---|---|---|---|---|---|"]
for D in sorted(rows, reverse=True):
    r = rows[D]
    L.append("| %.5f | %.5f | %d | %.4f | %.3f .. %.3f | %.3f | %.3f | %s | %s | %.3f | %s |" % (D, r["eps"], r["M"], r["Bmin_over_eps"], r["Bh_min_over_eps"], r["Bh_max_over_eps"],
             r["c0_min_over_eps"], r["c0_max_over_eps"], ("%.5f" % r["valley_x"]) if r["valley_x"] else "-", ("%.4f" % (r["valley_x"] / r["eps"])) if r["valley_x"] else "-",
             r["eps"] * r["qS_max"], ("%.2f" % r["pm_max"]) if not r["unmarched_band_hole"] else "n/m"))
w("e2_scan", L)

# ---- sigma
L = ["| D | M | ω = 2π/Δ | ḡ | Re σ | σ₁ | σ₃ | σ₅ | distance of Re σ to an integer | smallest singular value of A_k, k = 0..8 (min .. max) | Floquet value (same range) |", "|---|---|---|---|---|---|---|---|---|---|---|"]
for D, a in E1.items():
    e = ld(a)
    r = sig[(round(D, 5), e["M"])]
    sv = [float(v) for v in r["smin_A_k0..8"].split()]
    fl = [float(v) for v in r["floquet_min_k0..8"].split()]
    cs = lambda j: "%+.4f %+.4fi" % (float(r["Re_sigma"]), float(r["Im_sigma_j%d" % j]))  # noqa: E731
    L.append("| %.4f | %d | %.4f | %.5f | %+.5f | %s | %s | %s | %.4f | %.3f .. %.3f | %.3f .. %.3f |" % (D, e["M"], float(r["omega"]), float(r["gbar"]), float(r["Re_sigma"]), cs(1), cs(3), cs(5),
             float(r["dist_to_int"]), min(sv), max(sv), min(fl), max(fl)))
w("sigma_main", L)
L = ["| D | M | ω | ḡ | Re σ | Im σ₁ |", "|---|---|---|---|---|---|"]
for k in sorted(sig, key=lambda k: -k[0]):
    r = sig[k]
    L.append("| %.5f | %d | %.4f | %.5f | %+.5f | %+.4f |" % (k[0], k[1], float(r["omega"]), float(r["gbar"]), float(r["Re_sigma"]), float(r["Im_sigma_j1"])))
w("sigma_scan", L)
print("wrote", sorted(os.listdir(R + "tables")))

# ---- inputs
SRC = {"d4hm_p1_D4.0000_M128": "hp/data/lowD_states/", "highm15_D3.7000_M256": "hp/data/lowD_states/", "lowDmac15_D3.5000_M160": "hp/data/lowD_states/",
       "lowDhm_x0.000313-0.95_D3.1000_M320": "hp/data/lowD_states/", "lowDhm_x0.000157-0.975_D3.0500_M384": "hp/data/lowD_states/",
       "lowDhm_x0.000157-0.975_D3.0450_M384": "raw repo `T82-win/states/` (downloaded to `~/out1193/data/raw_T82/`)",
       "pilot_D3.0425_M320": "raw repo `I1153-dh610/pilot/` (tilted chart; `~/out1193/data/raw_I1153/pilot/`)", "p5s_D3.0400_M320": "raw repo `I1153-dh610/pilot/` (tilted chart)"}
L = ["| D | file | source | M | Δ (stored) | nodes (x) |", "|---|---|---|---|---|---|"]
for D, a in E1.items():
    e = ld(a)
    L.append("| %.4f | `%s` | %s | %d | %.15f | %s |" % (D, e["path"], SRC[a], e["M"], e["Delta"], ", ".join("%g" % x for x in e["nodes"][:3]) + " ... " + ", ".join("%g" % x for x in e["nodes"][-2:])))
w("inputs", L)
