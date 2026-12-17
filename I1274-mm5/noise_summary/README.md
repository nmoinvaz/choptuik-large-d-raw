# I1274-mm5/noise_summary: the h22 walk's d6 noise, orders m456 to m470, what was measured, what is excluded, what remains

Machine mm5 (Mac mini M5 Pro), terminal macmini-m5-pro/t5k. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274 (t5 order m470). Written 2026-12-17 16:28 UTC.
Nothing is run here: every number is copied from the raw folder named in its row (raw-data repository, `I1274-mm5/<folder>`), which holds the code, the log and its own reading rule.
No code of the walk was changed in any of these orders. The glue scripts (`dscan*.py`, `lscan.py`, `cmp63.py`, `t1.py`, `t2.py`, `stepmap.py`) are the orders' own analysis code.

## The phenomenon

The h22 walk's states W41..W66r (D 3.0103 to 3.00884, M 320, 22 nodes) show a sixth difference in D (d6, binomial stencil, 6th-difference walk check) of Delta of 1e-11 to 2.5e-11 (m456: 2.456e-11, -1.645e-11, 1.08e-11 at points 64, 63, 62) and of 5e-5 to 3e-4
in the node-6 p block (m456 table; the 3e-4 as quoted in m460), against a bar of 5e-11 on Delta. It grows about 1.5x per point at the end (W66 -2.456e-11).

## What was measured, in order

| order | raw folder (commit) | what it measured | result |
|---|---|---|---|
| m456 | m456_noise (4ec14ff46) | stored states W41..W66r: d6 by block, D rounded to a double, meta constants | the rounding of D to a double predicts d6 of Delta at most 6.6e-14 against 1e-11 to 2.5e-11 measured (at least 250x too small); A, kappa, kc, ks, kt, M, h, hp are identical in all 26 states, only D, Delta, start, state, segs (3 values) and the design margins differ |
| m457 | m457_sigma_eff (2c74c0d44) | how strongly the equations hold the noise pattern: \|F(z + w)\| / \|w\| | w late: \|F\| 8.152e-6, sigma_eff 5.35e-4 (middle band; without p1 1.1 to 1.4); the low band (null) is excluded |
| m460 | m460_dscan (1ce826265) | F(z66; D) at W66r's state and plan fixed, D steps 3.8e-6 and 7.6e-6 | d6 of the residual 5.5e-4 and 9.0e-4 (max norm), step ratio 1.6 not 64; in n6.a, n6.c, n7.p, n7.m only; the same D twice is bit-identical; NaN beyond D66 + 6.1e-5 in the same four blocks |
| m462 | m462_linescan (c727007d0) | 41 D values at step 2^-20 (9.5e-7), d6 at steps 2^-20, 2^-19, 2^-18 | n6.a 9.73e-4, 6.23e-4, 5.53e-4; n6.c, n7.p non-smooth, n7.m between; 23 of 93 blocks smooth to 64.000; 7 flagged steps in 6 entries (the null's mean is 73), one with ratio 145 (n6.a 25, j +19..+20); the registered control (rise 10x) failed, as ordered |
| m463 | m463_z65r (bb5e00c41) | the same line with z65r's state | the rough part of z65r and z66 differ by a relative 1.1 in all four blocks (control 0.99 to 1.06 fires); z-dependent at 34 of 35 centres |
| m467 | m467_coderead (a8e955d90) | static read of the valley segment's residual path, no runs | no branch keyed on the value of D; D enters as the dd coefficient n1 = D - 3, exact for a double D; the only value-keyed items are the divisions by W0 and V0 at each step start (B1, B2) and the dd roundings (D1 to D3) |
| m468 | m468_t1t2 (c6ed65042) | T1: d6 along the entry index; T2: kt 48 against kt 36 on the m462 line (41 evaluations) | T1: white along j in n6.a, n6.c, n7.p (lags 1 to 6 are the stencil's own); T2: R = F36 - F48 at most 2.0e-27 in every entry of all 42 vectors, against d6 of 9.7e-4; the registered control failed (1.05x), so the registered reading is void and R is the evidence |
| m470 | m470_stepmap (1a33de40f) | F(z66; D66 + k 2^-s), s = 24..40, k = 1, 2, and one ulp; d2 against the step | n6.a: d2 flat at 7.7e-5 at 2^-24, then A proportional to h^2 (e 2.00 at 2^-28 to 2^-40), F'' of the rough part 4.0e10, and the ulp point on the same parabola (0.9995); n7.p, n6.c, n7.m: no rough part at 2^-24 and below (A/h^2 constant to 6e-5) |

Also used: R5 replans W65r and W66r (f02bedab1; 2,839 and 4,236 segments against 2,771 and 4,052) moved Delta by 6e-23 and 8e-22.

## What each test excluded

| candidate | excluded by | on what ground |
|---|---|---|
| D as a double (rounding of the decimal) | m456 `dround.out`; m460 to m470 | its predicted d6 is 6.6e-14 at most; every later run uses D as the exact double and varies it by exact multiples of 2^-s |
| the constants (A, kappa, kc, ks, kt, M, h, hp) | m456 `meta_cmp.out`; m460 to m470 | identical in all 26 states; fixed in every later run |
| the plan | m460, m462, m463 (the plan held fixed), m468 (R5 replans) | F jitters in D at a fixed stored plan (m460, m462); z65r evaluated on W66r's plan still differs from z66 by a relative 1.1 (m463); the R5 replans, which changed the plan, changed Delta by under 1e-21 |
| the Taylor remainder (fixed kt 36) | m468 | R = F36 - F48 at most 2.0e-27 in all entries of 42 vectors, against a rough part of 9.7e-4 (d6) |
| a z-independent N(D) added to F | m463 | relative difference of the rough parts of two states at the same D is 1.1, not below 0.01 |
| D's entry into the equations (n1) | m467 (static) | exact in dd for a double, a polynomial coefficient |
| dd rounding as the size of the rough part | m470 | a rounding noise of the F evaluation would leave a flat A at small steps; A of n6.a keeps the h^2 law down to 2^-40 and the ulp point lies on it (0.9995), so any such noise is below 7e-18 in d2, against 8e-5 for the rough part at 2^-24 (the evaluations at neighbouring D differ in their low bits, so their rounding patterns differ) |
| a discrete switch of branch (Tilt::covers, plan form) | m467 (keyed on the plan only, same at every D); m470 | no jump between D66 and D66 + 2^-24 at any of the 11 points; d2 follows h^2 |
| a floor or a Holder rough part in n6.a | m470 | e = 2.00 on both last intervals |

## What remains

- Something that makes F(D) a smooth function of D with structure on a scale of about 2e-8 to 1.4e-7 in n6.a (m470: single-sinusoid fit period 1.4e-7, amplitude 1.9e-5; the registered cut gives 2.3e-8), and longer in n7.p and n6.c (about 2e-7 and 4e-7 if the 1.4% and 0.25% excess of their d2/h^2 over the 2^-15 value is the rough part's own curvature; not tested).
  The structure is below the m462 steps (9.5e-7 to 7.6e-6), which is why d6 along D at those steps is white and does not depend on the step.
- Candidate: the divisions by W0 and V0 at each step's start (m467 B1, B2) with a pole pair near the real D axis: an analytic function of D with steep structure. It fits the smoothness and the short scale. It does not fit the NaN edge alone, 6.1e-5 away: a single nearest pole would set a scale of 6e-5, not 1e-7. Not measured: rho, kappa and the least W0 along the path were not computed.
- Not excluded: something outside the F path (the construction of the stored state or the plan, the Cauchy sums D2), and a z-dependent map applied to a shared sequence in D (m463 post hoc: the test cannot see one at these ratios).
- Unexplained, reported: n6.a entries whose d2 ratio d2(40) x 256 / d2(36) departs from 1 by up to 2% (m470 post hoc); the n7.p/n6.c/n7.m rough part is not seen at 2^-24 and below although d6 sees it at 2^-20 and up.
- Registered controls that failed and voided their readings: m462 (whole-vector rise 1.05, as ordered), m468 T2 (1.05). Both for the same reason: the control's increment gives 1.6e-4 in d6, below the rough part's 9.7e-4. The entry-level controls fired.

## Proposed findings row (383 characters)

> h22 walk d6 noise (D 3.00884, M 320): at fixed z and plan, F(D) in the valley blocks n6.a, n6.c, n7.p, n7.m is deterministic and rough at D steps 1e-6 to 8e-6 (d6 9e-4); n6.a is smooth below 2^-28 (d2 falls as h^2 to one ulp, F'' 4e10, structure scale 2e-8 to 1.4e-7). Not D's rounding, constants, plan, kt 36 remainder (2e-27), dd rounding or a z-independent N(D). Open: 1/W0, 1/V0.

## Held, not run (t5's orders)

Lo-part nudge (T3), halved steps (T4), the NaN-edge bisection, m462 options 1 and 3, a z-dependent-map test, any code change. No bisection and no code change were made.
