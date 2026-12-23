# Forecasts, #1326 z9 (written 2026-12-23 08:15 UTC, before any M = 7 or M = 9 run)

## The M = 9 second zero

Shifts at the second zero (M = 3 raw I1272-mac/m3_zero2.log, M = 5 I1272-mac-mp/m5/zero.json, M = 7
I1326-sprite-m7/zero7_r010.log):

| step | dA | dw | dA ratio | dw ratio |
|---|---|---|---|---|
| 3 to 5 | -1.087e-1 | -2.562e-2 | | |
| 5 to 7 | +6.633e-3 | -5.257e-3 | -0.061 | +0.205 |

Continuing those two ratios gives A = 3.66814, w/w_inf = 1.09664. I do not believe it: kappa_w has not settled
(w at M = 3 and 5 is above the limit 1.0988427, at M = 7 below), and the summed series and the full solves
agree on the limit without the truncated models.

| quantity | forecast | range | basis |
|---|---|---|---|
| w/w_inf at M = 9 | 1.0990 | 1.0986 to 1.0993 | error falls 4 to 7 times per pair (7.2, 3.7 so far) and changes sign again |
| A at M = 9 | 3.6684 | 3.6682 to 3.6687 | dA ratio -0.06 to +0.05 of +6.6e-3 |
| inside t5's 1.0989 +- 1e-4 | no better than even | | |
| farther than 3e-4 from 1.0988427 in w | 1 in 4 | | |
| abs F9 / abs F7 | 0.082 | 0.075 to 0.09 | F5/F3 = F7/F5 = 0.082 here |
| abs delta_7 / abs delta_5 | 0.1 | 0.05 to 0.25 | 0.035 at the known zero |

## Run times (two one-thread processes beside the 6-thread gamma run)

| run | forecast |
|---|---|
| M = 7 reproduction, one evaluation, rho 0.10 | 10 min (8 to 16) |
| one M = 9 evaluation | 22 min (19 to 30) |
| tune at the M = 7 second zero | 8 evaluations (6 to 12), 3 h |
| zero found (full step <= 1e-8) | by 14:30 UTC (13:00 to 17:00) |

## Added 11:30 UTC, after 7 M = 9 evaluations

The (A, w) full step from a tuned state is noise unless the inner step is about 1e-20 (the raw outer Schur
complement is about 4e-26). r1 is accurate much earlier. Change of method: outer steps d = -S^-1 r1 with S from
an M = 7 evaluation at the M = 7 zero (11 min), updated by Broyden, and a final M = 9 evaluation whose own full
step is the bar. Forecast: zero by 16:00 UTC (15:00 to 17:00); first chord step in (A, w/w_inf) within 30% of
(-1e-4, +1.3e-3).

## 2026-12-23 14:13 UTC: before jac9_z7 (one M = 9 evaluation at k13 plus its Newton step)

tune_p1 k12 and k13 give r1 = 1.1e-26, about 38 times |delta_5| in hier.py units, where I forecast 0.1.
Run time 25 min. Forecast: r1 within 10% of k13's; S9 within a factor of 3 of S7 (so the M = 9 rule has no zero near
the M = 7 one). The other outcome, |S9| above 100 |S7|, would mean the step was taken with the wrong matrix.

## 2026-12-23 14:39 UTC: jac9_z7 scored

Missed. r1 = (4.49e-29, -5.97e-29), not k13's (1.8e-27, 1.11e-26): k12 and k13 were contaminated although they agreed to
5%. S9 came out about 4e-23 at an inner step of 1e-8, which is noise and tests nothing. Run time 24 min 9 s (hit).

Before jac9_z7b (the same, one inner step further): r1 within 1% of jac9's; 25 min.

## 2026-12-23 15:03 UTC: jac9_z7b scored, and a forecast for z1

Hit: r1 = (4.4509e-29, -5.9695e-29), 0.5% from jac9's; 24 min. |delta_7| = 2.951e4 (hier.py units),
|delta_7/delta_5| = 0.160 (forecast 0.1; 0.035 at the known zero).

The first chord step from the M = 7 zero is (+1.31e-4, +1.264e-3) to w/w_inf = 1.098981, A = 3.668674 (forecast within
30% of (-1e-4, +1.3e-3): w hit, A missed, wrong sign). Forecast for the zero: w/w_inf = 1.09898 +- 2e-5, so 1.4e-4
past the D = infinity value 1.0988427. Against t5's forecast: w/w_inf inside 1.0989 +- 1e-4; A = 3.66867 +- 3e-5, outside
3.6685 +- 1e-4.

## 2026-12-23 15:28 UTC: before jac9_z7c40 and jac9_z1b (num_tol 1e-40)

jac9_z7c gives S9 = [[2.636e-26, -3.574e-26], [-7.175e-27, 4.844e-26]], within 7% of S7, but r1 moved 4% from
jac9_z7b. Forecast: the noise is integration error, so at 1e-40 r1 at the z7c state differs from jac9_z7c's by 1-10%;
run time 30-50 min each with the gamma run beside them.

## 2026-12-23 16:19 UTC: z7d scored, before jac9_z1c

z7d: r1 equals z7c's to 10 digits and the H step is 4.4e-21, so r1(z7) is converged. S from one record is not (z7c and
z7d disagree entirely): S will come from differences of r1 between tuned points.
Forecast at z1b's (A, w/w_inf) = (3.668452330, 1.098957750), from S7: r1 = (-3.3e-30, -4e-31) +- 10% of r1(z7).
Tuned after 2 to 3 more inner steps.

## 2026-12-23 16:45 UTC: h1 and z1c scored, before jac9_fd_A and jac9_fd_w

num_rate 1.0 gives the same r1, S and H step as 2.0 (605/561 steps against 303/281): truncation is not the noise.
z1c's H step rose to 2.2e-7: not tuned yet. S now comes from r1 at z7 + 1e-6 in A and in w/w_inf, predicted with
z7d's C (z7c and z7d agree on C to 1e-7).
Forecast: S within 20% of S7 = [[2.716e-26, -3.835e-26], [-7.69e-27, 4.806e-26]] in each entry, and r1 at each point
tuned (a further step would move it by less than 1e-8 relative). 25 min.

## 2026-12-23 17:51 UTC: finite differences scored, before jac9_zs and jac9_z7_r09

S within 5% of S7: hit. r1 at the first offset records was not tuned (1.3e-28, 4.4e-26): missed; tuned after one more
step. The Newton point from z7 is A = 3.6685856, w/w_inf = 1.0989895 (fdS.json).
Forecast: the zero is within 3e-6 of that point in both (second order in the step 1.3e-3). The quadratic predictor's
first record at the point has an H step below 1e-8, and r1 is tuned after 1 to 2 more records. At rho 0.09 the step
from z7 agrees with rho 0.10's to 1e-6.

## 2026-12-23 18:45 UTC: zs2 and rho 0.09 scored, before jac9_zs3 and jac9_zs_r09

rho 0.09 at z7 tuned after two records; harmonics agree with rho 0.10's to 3e-12. Its normalized r1 is 13% larger, so
the forecast "the step agrees to 1e-6" missed: S in hier units depends on the radius. Two radii compare only at the
zero. radius.py --mutate=radius was a mutation that could not fail (both points scaled alike); replaced by the control
of feeding it the z7 record.
The quadratic predictor's first record had H 6.1e-11 (hit, below 1e-8) but r1 is not tuned after two records.
Forecast: zs3 or zs4 gives r1 tuned, |r1| about 1e-31 to 1e-30; its step from S is below 1e-5.

## 2026-12-23 19:52 UTC: zs3 to zs5 scored, before jac9_zs6, z2, zs_r09_4 and z2_r09

zs3 and zs4 were not tuned (missed); zs5 has |r1| 6.2e-31 at rho 0.10 (forecast 1e-31 to 1e-30: hit). Evaluations
fell from 1430-1600 s to 1030 s once the gamma run ended (between 19:35 and 19:52 UTC), so now 4 processes.
Forecast: zs6 reproduces zs5's r1 to 1%. z2 = (3.668613159, 1.098992958), the Newton point from zs5: its r1 is below
1e-33 once tuned, so its full step is below 1e-7 in A. The zero is A = 3.668613 +- 3e-6, w/w_inf = 1.098993 +- 1e-6.

## 2026-12-23 20:09 UTC: zs6 and z2 scored, before jac9_zs7 and z3

zs6 did not reproduce zs5's r1 (missed): zs5 was not tuned (gmax 5e-14), zs6 is (2e-25). The forecast zero from zs5
(3.668613, 1.098993) is withdrawn. zs6 and zs_r09_4 give the same Newton point to 2e-7 in A and 2.5e-6 in w.
Forecast: zs7 reproduces zs6's r1 to 1%. The zero is A = 3.668608 +- 2e-6, w/w_inf = 1.098976 +- 3e-6.

## 2026-12-23 20:33 UTC: zs7 scored, before jac9_z3b, fd3_A, fd3_w

zs7 reproduces zs6's r1 to all 10 digits (hit). r1 at z* is (-1.094084592e-30, 7.932013836e-31). One Newton step with
fdS gives z3 = (3.6686076077, 1.0989763663). Differences of r1 at z* with h = 1e-8 start nearly tuned. Forecast: the
S from them agrees with fdS.json to 3% in every entry, and the zero it gives from z* is within 1e-6 of z3.

## 2026-12-23 21:02 UTC: the differences at z* scored, before jac9_z4, z4_r09, z3d

The tuned differences at z* (fd3_A2, fd3_w2) give S 1.4-2.7% from S7, and 0.1% from zs6's own S. They differ from
fdS.json by 2-6%, so that forecast (3%) missed, and fdS.json was the less accurate one. The zero from z* is 8e-7 from
z3 (forecast 1e-6: hit). Forecast: the zero at rho 0.10 is A = 3.66860704 +- 3e-8, w/w_inf = 1.09897683 +- 3e-8. The
full step at z4 is below 1e-7 once tuned and may be just above 1e-8. rho 0.09 gives the same zero within 1e-7.

## 2026-12-23 21:46 UTC: z4c scored, before flip_r10_c

z4c's full step is 2.1e-9 and rho 0.09 agrees to 2e-9 (forecast below 1e-7 once tuned, radii within 1e-7: hit). The
zero moved 2e-8 from the forecast's centre (within +-3e-8: hit). flip_r10_c resumes the coupling-flip control from its
second iterate. Forecast: it does not reach a zero within 1e-3 of the M = 9 zero by 22:45; its full step in (A, w)
stays above 1e-2 or its harmonics stay far from the true ones (order 1 or more).

## 2026-12-23 22:54 UTC: flip_r10_c scored

Hit as far as it went: no zero, harmonics at 12.8. The third evaluation ran 67 min without finishing (ray step 5e-6)
and was stopped. The control never took a step in (A, w).
