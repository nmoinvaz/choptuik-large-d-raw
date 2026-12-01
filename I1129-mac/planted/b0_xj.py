"""#1129, the stepper's b_0 measures against #1131's R5 (b0_real.py, wip/i1131-connection), reported.
R5 is b_0 ((1+a) t_J)^N with t_J from x_J = 0.7 (z_J 0.49); a1_step.py's b0_1131 takes the join z_J = 1/2. This prints
the shift between the two joins, N log10 of t's ratio, and the factor (1 - t_J)^N by which R5's weight is below b_0's
term E b_0 in the split Y = A_0 + E W (E(t_J) = 1 at z_J = 1/2). It also prints, per field, the h run's size at the
start t_0 relative to W*(t_0) (a1_step's profile row 0) beside N log10(1/(1 - t_0)): equal sizes mean |W*(t_0)| is
|b_0| (1 - t_0)^N, the size of b_0's term (1 - t)^N b_0 in W = Y/E near the horizon.
Usage: b0_xj.py STEP.json [STEP.json ...]   (a1_step.py's --json output with the b_0 test on)"""
import sys
import json
import mpmath as mp

mp.mp.dps = 50
R5 = {2.0: -84.64, 4.0: -67.46}  # I1131-mac/README.md, step 3 results, D 1e3, as quoted there
for p in sys.argv[1:]:
    st = json.load(open(p))
    a, N, bj = mp.mpf(st["a"]), int(st["N"]), st["b0"]
    t = lambda z: (1 - z) / (1 + a * z)  # noqa: E731
    tJ, t07 = t(mp.mpf(1) / 2), t(mp.mpf("0.49"))
    shift = float(N * mp.log10(t07 / tJ))
    fac = float(N * mp.log10(1 - tJ))
    mine = bj["b0_1131"]
    r5 = R5.get(float(a))
    print(f"{p}: D {st['D']:g} N {N} a {float(a):g}: b0_1131 at z_J 1/2 {mine:.2f}; shift to x_J 0.7 {shift:+.2f} -> "
          f"{mine + shift:.2f}; #1131 R5 {r5}; diff {mine + shift - r5:+.2f}; N log10(1 - t_J) {fac:.2f}; "
          f"m_b0 {bj['m_b0']:.2f}, |b_0|/|Y| {bj['b0_over_Y']:.2f}")
    r0 = st["outward"]["profile"]["h"][0]
    t0 = mp.mpf(r0["t_over_tJ"]) * tJ
    print(f"  t_0 = {float(r0['t_over_tJ']):.4f} t_J: |b_0|/|W*(t_0)| per field "
          + ", ".join(f"{f} {v:.3f}" for f, v in r0["per"].items()) + f"; N log10(1/(1 - t_0)) {float(-N * mp.log10(1 - t0)):.3f}")
    print(f"  b_0's term with the (1 - t)^N factor at t_J, |b_0| (1 - t_J)^N/|Y| = {bj['b0_over_Y'] + fac:.2f} "
          "(an estimate: g(t_J), the rest of b_0's mode, is not included)")
    w0 = max(v for f, v in r0["per"].items() if f in ("U", "V", "Q", "c"))
    print(f"  abs W*(t_J)/abs Y = m_b0 - m_b0 rel V = {bj['m_b0'] - bj['m_b0_over_V']:.2f}; log10 g(t_J) the shift needs to "
          f"be along b_0's mode, m_b0 - (estimate + start size {w0:.2f}): {bj['m_b0'] - (bj['b0_over_Y'] + fac + w0):.2f}")
