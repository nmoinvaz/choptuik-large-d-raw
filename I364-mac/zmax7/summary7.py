"""Derived numbers quoted in README.md and proof/B3_scope.md 9 (#364), from this folder's, ../zmax5's and ../zmax3's
JSON files.

    python3 summary7.py
"""
import json
import math
import sys

sys.path.insert(0, "/Users/nathan/Source/choptuik-large-d/.claude/worktrees/agent-a390e125f74012e4e/solver/proof")
import n0_growth as NG  # noqa: E402

j = {n: json.load(open(f"{n}.json")) for n in ("zmax_M1", "zmax_M7", "zmax_M7_fine", "forecast_zmax7", "loops_M7",
                                                "growth")}
j5 = {n: json.load(open(f"../zmax5/{n}.json")) for n in ("zmax_M1", "zmax_M5", "loops_M5")}
j3 = {n: json.load(open(f"../zmax3/{n}.json")) for n in ("zmax_M1", "zmax_M3")}
ok1 = all(j["zmax_M1"]["kappa"][k][f] == r[f] for k, r in j3["zmax_M1"]["kappa"].items() for f in ("zlo", "zhi"))
ok1b = all(j["zmax_M1"]["kappa"][k][f] == r[f] for k, r in j5["zmax_M1"]["kappa"].items() for f in ("zlo", "zhi"))
print(f"M = 1 rerun: the bracket of Z_max(1, kappa) equal to ../zmax3/zmax_M1.json at every kappa: {ok1}, to "
      f"../zmax5/zmax_M1.json: {ok1b}; ln n0(1) {j['zmax_M1']['vs_M1']['0.3']['ln_n0_frac']!r} against "
      f"{j5['zmax_M1']['vs_M1']['0.3']['ln_n0_frac']!r}; K1 {all(v for k, v in j['zmax_M1']['checks'].items() if k.startswith('K1'))}")
print("kappa, Z_max(1), Z_max(3), Z_max(5), Z_max(7), Z_max(5)/Z_max(7), Z_max(1)/Z_max(7), forecast Z_max(7), its error:")
for k, r7 in j["zmax_M7"]["kappa"].items():
    z1, z3, z5, z7 = (j["zmax_M1"]["kappa"][k]["zlo"], j3["zmax_M3"]["kappa"][k]["zlo"], j5["zmax_M5"]["kappa"][k]["zlo"],
                      r7["zlo"])
    fc = j["forecast_zmax7"]["kappa"].get(k)
    extra = f", forecast {fc['z7']:.6g} ({100 * (fc['z7'] / z7 - 1):+.2f} %)" if fc else ""
    print(f"  {k}: {z1:.7f} {z3:.7f} {z5:.7f} {z7:.7f}  {z5 / z7:.4f}  {z1 / z7:.3f}{extra}")
print("checks at M = 7: " + ("all pass" if all(j["zmax_M7"]["checks"].values()) else "SOME FAIL")
      + f"; K2 at most {max(r['t0_err'] for r in j['zmax_M7']['kappa'].values()):.1e}, K3 at most "
      f"{max(r['series_residual'] for r in j['zmax_M7']['kappa'].values()):.1e}")
worst = max((abs(j["zmax_M7_fine"]["kappa"][k]["zlo"] / r["zlo"] - 1), k) for k, r in j["zmax_M7"]["kappa"].items())
drho = max((abs(j["zmax_M7_fine"]["kappa"][k]["rho_lo"][1] - r["rho_lo"][1]), k) for k, r in j["zmax_M7"]["kappa"].items())
same = all(j["zmax_M7_fine"]["kappa"][k][f] == r[f] for k, r in j["zmax_M7"]["kappa"].items() for f in ("zlo", "zhi"))
print(f"M = 7: the 12 x 25 grid moves Z_max by a relative {worst[0]:.1e} at most (kappa = {worst[1]}) and the root at the "
      f"bracket's lower end by at most {drho[0]:.1e} (kappa = {drho[1]}); the bracket the same at every kappa: {same}")
fc = j["forecast_zmax7"]["kappa"]["0.3"]
q = j5["zmax_M5"]["kappa"]["0.3"]["zlo"] / j["zmax_M7"]["kappa"]["0.3"]["zlo"]
lo, hi = fc["factor_range"]
print(f"score at kappa = 0.3: factor {q:.4f} against the forecast {fc['factor']:.4f} in [{lo:.4f}, {hi:.4f}]: "
      f"{'OK' if lo <= q <= hi else 'MISS'} ({'below' if q < lo else 'above' if q > hi else 'inside'} the range); "
      f"central value off by {100 * (fc['factor'] / q - 1):+.2f} % (forecast over measured); "
      f"{100 * (q / lo - 1):+.2f} % from the range's lower end")
r7 = j["zmax_M7"]["kappa"]["0.3"]["zlo"] / fc["block"]["7"]
print(f"calibration measured/model at kappa = 0.3: r7 = {r7:.4f} (r5 = {fc['r']['5']:.4f}, r3 = {fc['r']['3']:.4f})")
l7, l5 = j["loops_M7"]["zmax"], j5["loops_M5"]["zmax"]
for name in ("P and Phi of |mu| = M only", "P and Phi only (no C)", "P and Phi, no Phi <- Phi"):
    print(f"{name}: {100 * (l7[name] / l7['full L'] - 1):+.2f} % against the full L at M = 7 "
          f"({100 * (l5[name] / l5['full L'] - 1):+.2f} % at M = 5)")
print(f"the block model's Z_max(7) (t = 0 coefficients) {fc['block']['7']:.6g} against the sampled block "
      f"{l7['P and Phi of |mu| = M only']:.6g}: {100 * (fc['block']['7'] / l7['P and Phi of |mu| = M only'] - 1):+.2f} %")
v7 = j["zmax_M7"]["vs_M1"]["0.3"]
print(f"kappa = 0.3, M = 7: working Z {v7['z_frac']:.6g} (same fraction) and {v7['z_work']:.6g} (same root); ln n0 "
      f"{v7['ln_n0_frac']:.1f} and {v7['ln_n0']:.1f} (spread {abs(v7['ln_n0'] - v7['ln_n0_frac']):.1f}); 1/(2u*) "
      f"{1 / (2 * v7['u_frac']):.1f}")
print(f"forecast ln n0(7) {fc['forecast']['ln_n0']:.1f} against {v7['ln_n0_frac']:.1f}: "
      f"{fc['forecast']['ln_n0'] - v7['ln_n0_frac']:+.1f}")
for m, src in ((5, j5["zmax_M5"]), (7, j["zmax_M7"])):
    r = src["kappa"]["0.3"]
    print(f"M = {m}: Phi <- P {r['coeff_max']['P']:.4g}, Phi <- Phi {r['coeff_max']['F']:.4g}, Phi <- C "
          f"{r['coeff_max']['C']:.4g}; shares " + ", ".join(f"{k} {v:.3f}" for k, v in r["elasticities"].items()
                                                            if v >= 0.005))
a = math.sin(0.3) / 2
for m in ("1", "3", "5", "7"):
    c = j["forecast_zmax7"]["coeffs"][m]
    tf, tg = c["f"] / a, c["g"] / (2 * a)
    print(f"M = {m}: f/a = {tf:.1f}, g/(2a) = {tg:.1f}; the Phi <- Phi term's share {tf / (tf + tg):.1%}; "
          f"omega = {c['w']:.4f}; mu_+ = {c['mu_plus']:.5f}")
g = j["growth"]
for key in ("ln_n0_frac", "ln_n0_root", "inv_zmax"):
    r = g[key]
    res = r["m2"]["residuals"]
    print(f"{key}: values " + ", ".join(f"{v:.2f}" for v in r["values"]) + f"; a + b M^2 a = {r['m2']['a']:.2f}, "
          f"b = {r['m2']['b']:.3f}, residuals " + ", ".join(f"{v:+.2f}" for v in res)
          + f" (largest {max(map(abs, res)) / max(r['values']):.2%}); a M^p p = {r['pow']['p']:.3f}, largest "
          f"ln-residual {max(map(abs, r['pow']['residuals'])):.3f}; least-squares a + b M^p p = {r['mp_lsq']['p']:.3f} "
          f"(a = {r['mp_lsq']['a']:.2f}, b = {r['mp_lsq']['b']:.2f}, residuals "
          + ", ".join(f"{v:+.2f}" for v in r["mp_lsq"]["residuals"]) + f"); through M = 3, 5, 7 p = "
          f"{r['exponent3_last']['p']:.3f}; local exponents " + ", ".join(f"{v:.3f}" for v in r["local_exponents"]))
# what a + b M^2's residuals look like on exact a + b M^p data at the fitted p (same code path, n0_growth.fit_m2)
r = g["ln_n0_frac"]
Ms = [1, 3, 5, 7]
syn = [r["mp_lsq"]["a"] + r["mp_lsq"]["b"] * NG.la.fpow(float(m), r["mp_lsq"]["p"]) for m in Ms]
_, _, rs = NG.fit_m2(Ms, syn)
print(f"a + b M^2 on exact a + b M^p data at the fitted p = {r['mp_lsq']['p']:.3f}: residuals "
      + ", ".join(f"{v:+.2f}" for v in rs) + " (against the measured " + ", ".join(f"{v:+.2f}" for v in r["m2"]["residuals"]) + ")")
s2 = sum(v * v for v in r["m2"]["residuals"])
sp = sum(v * v for v in r["mp_lsq"]["residuals"])
print(f"sums of squared residuals (ln_n0_frac): a + b M^2 {s2:.2f} (2 degrees of freedom), a + b M^p {sp:.3f} (1)")
v = [g["ln_n0_frac"]["values"], g["ln_n0_root"]["values"]]
print("spread of ln n0 over the two working Z: " + ", ".join(f"M = {m}: {abs(b - a_):.2f}" for m, a_, b in zip(Ms, *v)))
fe = j["forecast_zmax7"]["kappa"]["0.3"]["forecast"]
print(f"forecast exponents against the measured (ln_n0_frac): least squares {fe['p_lsq']:.4f} against "
      f"{r['mp_lsq']['p']:.4f} ({fe['p_lsq'] - r['mp_lsq']['p']:+.4f}); through M = 3, 5, 7 {fe['p_357']:.4f} against "
      f"{r['exponent3_last']['p']:.4f} ({fe['p_357'] - r['exponent3_last']['p']:+.4f})")
