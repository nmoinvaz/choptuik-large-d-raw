p='/home/sprite/w361cutrev/solver/inner_conv/trunc_cut_check2.py'; t=open(p).read()
# 1. --mutate=bounds
t=t.replace("    t0 = time.time(); s, o = build(\"A\");","    t0 = time.time(); s, o = build(\"A\")\n    if MUT == \"bounds\": o = dict(o, z=o[\"z\"] * 1e-3, high=o[\"high\"] * 1e-3, wide=o[\"wide\"] * 1e-3, zw=o[\"zw\"] * 1e-3)\n   ")
# 2. more digits for the tightness of A2
t=t.replace("largest actual / bound {max(ratios):.3g} (at column","largest actual / bound {max(ratios):.10f} (at column")
# 3. pieces of high and wide, for the faults the check cannot see
old="    # A5 Norms\n"
new='''    far = o["far"]; ef = s.reach[0]; hp = (1 / (2 * J + 3) + ef) * np.array([far.n["c"] ** 2 / s.rf, far.d0 * far.back / (J + 3)])
    print(f"     pieces of high: c^2 / rho {hp[0]:.4g}, d0 back / (J + 3) {hp[1]:.4g}; of wide: landing term {s.reach[2] * o['land'](s.M2) if M2 < CUT else 0.0:.4g} of {o['wide']:.4g}; of the column bounds: tail beyond the box (cut) {o['cut']:.3g}, errors {o['err']:.3g} of {zp.max():.4g}")
    # A5 Norms
'''
assert old in t; t=t.replace(old,new,1)
open(p,'w').write(t)
