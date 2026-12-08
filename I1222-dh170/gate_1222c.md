# #1222 Amendment 3: gate result (21:06:29 UTC 8 Dec)

Segment 1 ran from 20:18:21 UTC (the cap clock, `cap_start.txt`; the cap ends 01:18:21 UTC 9 Dec). Code `wip/i1222` e7ad686d.
Every number below is in `seg1.log`, `gate.out`, `trueres.jsonl` or `R_A/`.

## Steps

| step | result |
|---|---|
| D 300 smoke (`smoke_d300_trueres/check.out`) | S1-S5 PASS. rho 2.004e-33 against rr 8.764e-33 (printed, not judged); control x 1.001 reads 1.000e-3 |
| R-A (1136 s, rc 0) | C0 PASS: dDelta -4.958699869359814e-27, rr 2.8713633582754983e-32, update 7.419686202181725e-15, bit for bit as A |
| `trueres` on s_A (941.5 s) | rho_c140 1.752e-22, rho_c130 1.7521033734470497e-22, rho_f210 2.879e-22 |
| `trueres` control s_A x 1.001 (371.0 s) | rho 0.0009999999999998899 |
| gate | exit 11: C1 FAIL, C0 C2 C3 PASS; the checker's verdict line reads cause 1 |

## s_A against the reported residual

| quantity | value | ratio to rr_A |
|---|---|---|
| rr_A reported | 2.8713633582754983e-32 | 1 |
| rho_f210 (the solve's own operator, recomputed) | 2.879e-22 | 1.0e10 |
| rho_c140 (the true residual) | 1.752e-22 | 6.1e9 |

By the rule fixed in Amendment 3, rho >= 1e4 rr is "far above": cause 1. rho_f210 is as far above rr as rho_c140 is, and
rho_c140 is 0.609 of rho_f210. So the gap is the recurrence drift (the recurred |r|/|b| against b - A x in the same
operator), not the finite-difference operator. rho_c130 equals rho_c140 to 16 digits, so the central operator is converged
at 2^-140. The pre-registered lean (operator error, with rho_f210 within 10x of rr_A) was wrong.

## C1 failure: the check, not the data

C1 asks |rho_ctl - 1e-3| <= 1.001 rho_A = 1.75e-22. The control reads 0.0009999999999998899, 1.1015e-16 below 1e-3. The
factor 1.001 is the double 1.0009999999999998898658760, and F + 1.001 J s_A = (1.001 - 1) F + 1.001 e has norm
(float(1.001) - 1)|F| + O(rho_A): 9.99999999999889866e-4. The reading equals float(1.001) - 1 in the last bit
(difference 0.0, in exact rational arithmetic; one ulp at 1e-3 is 2.17e-19). So the control fires as the algebra says, and
Amendment 3 centered it on the decimal 1e-3, which the factor does not equal. The earlier controls (smoke S4, planted P3,
selftest) used tolerances of 1e-6 or more, or a planted reading of 1e-3 itself, and could not see an offset of 1.1e-16.

Proposed Amendment 3b (not applied; nothing is changed or running until t5 answers): the control's centre is
float(factor) - 1 computed exactly (`fractions`), the tolerance stays 1.001 rho_A plus one ulp of the centre, and the
"at least 100 rho_A" half stays. New mutation: a control centered on 1e-3 must fail. Applied to the A control it passes at
0.0 ulps; the same fix applies to the R-Ac control (C7).

If t5 approves, the next run is R-Ac (A's pc, central 2^-210, 5 products or the stall rule, about 2300 s) and its
`trueres` (Ac with `--also c210`, AAc, then the control), then stop, as ordered for cause 1. About 80 min of the 4 h 12 min
the cap has left.
