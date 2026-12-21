"""Derived numbers quoted in README.md and proof/B3_scope.md 7 (#364), from this folder's JSON files.

    python3 summary.py
"""
import json

j = {n: json.load(open(f"{n}.json")) for n in ("zmax_M1", "zmax_M1_fine", "zmax_M3", "zmax_M3_fine", "loops_M1",
                                                "loops_M3")}
worst = {}
for m in ("M1", "M3"):
    for k, r in j[f"zmax_{m}"]["kappa"].items():
        d = abs(j[f"zmax_{m}_fine"]["kappa"][k]["zlo"] / r["zlo"] - 1)
        worst[m] = max(worst.get(m, (0.0, "")), (d, k))
        if k == "0.3":
            print(f"{m}, kappa = 0.3: the 12 x 25 grid moves Z_max by a relative {d:.1e}")
for m, (d, k) in worst.items():
    print(f"{m}: largest relative move from the 6 x 9 to the 12 x 25 grid over the scan {d:.1e} (kappa = {k})")
z1 = j["zmax_M1"]["kappa"]["0.3"]["zlo"]
for zc in (0.009, 0.0091):
    print(f"certified scan point {zc} (kappa = 0.3) against the sampled Z_max(1) = {z1:.6g}: {100 * (1 - zc / z1):.1f} % below")
l3 = j["loops_M3"]["zmax"]
print(f"M = 3: the |mu| = 3 block of P and Phi alone against the full L: {100 * (l3['P and Phi of |mu| = M only'] / l3['full L'] - 1):.1f} % above")
r = j["zmax_M3"]["vs_M1"]["0.3"]
print(f"factor at kappa = 0.3: {r['q']:.3f}; below the forecast's lower end 3.529 by {100 * (1 - r['q'] / 3.529):.1f} %")
print(f"working Z at kappa = 0.3: {r['z_frac']:.6g} (same fraction) and {r['z_work']:.6g} (same sampled root); "
      f"lemma S(3)'s certified coverage {r['coverage']['certified 0.1^2']:.5f}, {r['coverage']['certified 0.1^2'] / r['z_work']:.2f} times the latter")
l1 = j["loops_M1"]["zmax"]
print(f"M = 1: Z_max without the C rows against the full L: {100 * (l1['P and Phi only (no C)'] / l1['full L'] - 1):.1f} % above")
for m in ("M1", "M3"):
    k2 = max(r["t0_err"] for r in j[f"zmax_{m}"]["kappa"].values())
    k3 = max(r["series_residual"] for r in j[f"zmax_{m}"]["kappa"].values())
    print(f"{m}: largest K2 difference over the scan {k2:.2e}, largest K3 residual {k3:.2e}")
