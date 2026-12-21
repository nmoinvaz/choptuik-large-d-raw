"""Derived numbers quoted in README.md and proof/B3_scope.md 8 (#364), from this folder's and ../zmax3's JSON files.

    python3 summary5.py
"""
import json

j = {n: json.load(open(f"{n}.json")) for n in ("zmax_M1", "zmax_M5", "zmax_M5_fine", "forecast_zmax5", "loops_M5", "growth")}
j3 = {n: json.load(open(f"../zmax3/{n}.json")) for n in ("zmax_M1", "zmax_M3", "loops_M3")}
ok1 = all(j["zmax_M1"]["kappa"][k]["zlo"] == r["zlo"] for k, r in j3["zmax_M1"]["kappa"].items())
print(f"M = 1 rerun: Z_max(1, kappa) equal to ../zmax3/zmax_M1.json at every kappa: {ok1}; checks {j['zmax_M1']['checks'] == {**j3['zmax_M1']['checks'], **{k: v for k, v in j['zmax_M1']['checks'].items() if k not in j3['zmax_M1']['checks']}}}")
print("kappa, Z_max(1), Z_max(3), Z_max(5), Z_max(3)/Z_max(5), Z_max(1)/Z_max(5), forecast Z_max(5), its error:")
for k, r5 in j["zmax_M5"]["kappa"].items():
    z1, z3, z5 = j["zmax_M1"]["kappa"][k]["zlo"], j3["zmax_M3"]["kappa"][k]["zlo"], r5["zlo"]
    fc = j["forecast_zmax5"]["kappa"].get(k)
    extra = f", forecast {fc['z5']:.6g} ({100 * (fc['z5'] / z5 - 1):+.2f} %)" if fc else ""
    print(f"  {k}: {z1:.7f} {z3:.7f} {z5:.7f}  {z3 / z5:.3f}  {z1 / z5:.3f}{extra}")
worst = max((abs(j["zmax_M5_fine"]["kappa"][k]["zlo"] / r["zlo"] - 1), k) for k, r in j["zmax_M5"]["kappa"].items())
d03 = abs(j["zmax_M5_fine"]["kappa"]["0.3"]["zlo"] / j["zmax_M5"]["kappa"]["0.3"]["zlo"] - 1)
print(f"M = 5: the 12 x 25 grid moves Z_max by a relative {d03:.1e} at kappa = 0.3, at most {worst[0]:.1e} (kappa = {worst[1]})")
drho = max((abs(j["zmax_M5_fine"]["kappa"][k]["rho_lo"][1] - r["rho_lo"][1]), k) for k, r in j["zmax_M5"]["kappa"].items())
same = all(j["zmax_M5_fine"]["kappa"][k][f] == r[f] for k, r in j["zmax_M5"]["kappa"].items() for f in ("zlo", "zhi"))
print(f"M = 5: the 12 x 25 grid changes the root at the bracket's lower end by at most {drho[0]:.1e} (kappa = {drho[1]}); "
      f"the bracket the same at every kappa: {same}")
fc = j["forecast_zmax5"]["kappa"]["0.3"]
q = j3["zmax_M3"]["kappa"]["0.3"]["zlo"] / j["zmax_M5"]["kappa"]["0.3"]["zlo"]
lo, hi = fc["factor_range"]
print(f"score at kappa = 0.3: factor {q:.4f} against the forecast {fc['factor']:.3f} in [{lo:.3f}, {hi:.3f}]: "
      f"{'OK' if lo <= q <= hi else 'MISS'}; central value off by {100 * (fc['factor'] / q - 1):+.2f} % (forecast over measured), "
      f"{q / lo - 1:.2%} above the range's lower end")
l5, l3 = j["loops_M5"]["zmax"], j3["loops_M3"]["zmax"]
for name in ("P and Phi of |mu| = M only", "P and Phi only (no C)", "P and Phi, no Phi <- Phi"):
    print(f"{name}: {100 * (l5[name] / l5['full L'] - 1):+.2f} % against the full L at M = 5 ({100 * (l3[name] / l3['full L'] - 1):+.2f} % at M = 3)")
print(f"the block model's Z_max(5) (t = 0 coefficients) {fc['block']['5']:.6g} against the sampled block {l5['P and Phi of |mu| = M only']:.6g}: "
      f"{100 * (fc['block']['5'] / l5['P and Phi of |mu| = M only'] - 1):+.2f} %")
v5 = j["zmax_M5"]["vs_M1"]["0.3"]
print(f"kappa = 0.3, M = 5: working Z {v5['z_frac']:.6g} (same fraction) and {v5['z_work']:.6g} (same root); ln n0 {v5['ln_n0_frac']:.1f} and "
      f"{v5['ln_n0']:.1f} (spread {abs(v5['ln_n0'] - v5['ln_n0_frac']):.1f}); lemma S(5)'s certified coverage {v5['coverage']['certified 0.08^2']:.5f}, "
      f"{v5['coverage']['certified 0.08^2'] / v5['z_work']:.2f} times the latter")
print(f"forecast ln n0(5) {fc['ln_n0_forecast']:.1f} against {v5['ln_n0_frac']:.1f}: {fc['ln_n0_forecast'] - v5['ln_n0_frac']:+.1f}")
for m, src in ((1, j["zmax_M1"]), (3, j3["zmax_M3"]), (5, j["zmax_M5"])):
    r = src["kappa"]["0.3"]
    print(f"M = {m}: Phi <- P {r['coeff_max']['P']:.4g}, Phi <- Phi {r['coeff_max']['F']:.4g}, Phi <- C {r['coeff_max']['C']:.4g}; "
          f"shares " + ", ".join(f"{k} {v:.3f}" for k, v in r["elasticities"].items() if v >= 0.005))
g = j["growth"]
for key in ("ln_n0_frac", "ln_n0_root", "inv_zmax"):
    r = g[key]
    print(f"{key}: a + b M^2 largest residual {max(abs(x) for x in r['m2']['residuals']):.3g} ({max(abs(x) for x in r['m2']['residuals']) / max(r['values']):.2%}); "
          f"a M^p p = {r['pow']['p']:.3f}, largest ln-residual {max(abs(x) for x in r['pow']['residuals']):.3f}; three-point p = {r['exponent3']['p']:.3f}")
# the two terms of the block model at kappa = 0.3 (forecast_zmax5.py): 1/Z ~ f/a + g/(2a), a = sin(kappa)/2
import math
a = math.sin(0.3) / 2
for m in ("1", "3", "5"):
    c = j["forecast_zmax5"]["coeffs"][m]
    tf, tg = c["f"] / a, c["g"] / (2 * a)
    print(f"M = {m}: f/a = {tf:.1f}, g/(2a) = {tg:.1f}; the Phi <- Phi term's share {tf / (tf + tg):.1%}; omega = {c['w']:.4f}")
iz = j["growth"]["inv_zmax"]["values"]
print(f"local exponent of 1/Z_max: {math.log(iz[1] / iz[0]) / math.log(3):.3f} from M = 1 to 3, {math.log(iz[2] / iz[1]) / math.log(5 / 3):.3f} from 3 to 5")
ln = j["growth"]["ln_n0_frac"]["values"]
print(f"local exponent of ln n0 (same fraction): {math.log(ln[1] / ln[0]) / math.log(3):.3f} from M = 1 to 3, {math.log(ln[2] / ln[1]) / math.log(5 / 3):.3f} from 3 to 5")
r3, r5 = (j["growth"][k]["values"] for k in ("ln_n0_frac", "ln_n0_root"))
print("spread of ln n0 over the two working Z: " + ", ".join(f"M = {m}: {abs(b - a):.2f}" for m, a, b in zip((1, 3, 5), r3, r5)))
# the x_Phi of the estimate's REST term (b5_numeric.REST1): d0 = 0 (solver/proof/b5_jump.log) against d0 = 1e7
# (b5_jump_d0_1e7.log), whose C_E sets the margin 89.75 - 76.942
print(f"ln of the x_Phi sums, d0 = 1e7 over d0 = 0: {math.log((40884.6 + 39848.3) / (39861 + 38849)):.4f}")
