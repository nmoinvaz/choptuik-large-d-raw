# Readings fixed before the plants were run (written 2026-12-08 23:32 UTC, before any plant fit)

The registered text (Amendment 10) is not changed. Where it is silent I read it as follows, before seeing any plant result.

1. **K.** K is the polynomial degree, as in A8 (K 48: 49 coefficients). R(m) at K has numerator degree K-m and denominator
   1 + sum_{j<=m} q_j T_j: K + 1 coefficients in all. "Constant term 1" is the T_0 coefficient of the denominator.
2. **Fit and spread.** The fit is the K 48 value; spread = K 56 - K 48 at the same D (A8's r). In a leave-one-out both are refitted without the row.
3. **Hit.** A D is a hit when |K48 - truth| <= 3 |K56 - K48|. A fit that raises (the ball solve at 256 bits is not certified: radius > 1e-30,
   the refit code's own guard, not loosened) or a spread of exactly 0 is a miss.
4. **Pass.** "90% or more of those D": primary reading = pooled over the three D sets together (118 left out + 5 low-D + 22 ladder = 145).
   The per-set reading (each set >= 90%) is reported beside it. A form passes when it passes every plant T1-T3 at every seed (9 runs).
   Controls C2 and C3 (P with the pole / branch term 1e-10 at D 100): must fail (pooled < 90%) at all three seeds.
5. **The 118.** The 118 direct rows of D 74 to 215 that are not in A8's table (integer D; A8's seven, D 100, 150, 179.5, 180, 187.5, 196, 206,
   are fitted and not among them). The reader at ba27c49e1 also gives D 32000 (1411 rows, not 1410): used, it is the reader's output.
6. **Low-D set of the plants:** D 3.020, 3.022, 3.024, 3.028, 3.030 (the five D of the real-data item 3). D 3.026 is scored in the real data as an extra.
   Ladder set: the 22 `points` of `hp/data/ladder_fit_real22.json` (D 250 to 5e4), evaluated at the full fit (not left out).
7. **Plants.** Truth = A8's K 56 coefficients (50 digits, `repro/`, identical to A8's JSON) at the exact decimal D, n_s -18.2.
   T2 = T1 + eps (D-30)/((D-30)^2 + 625) with eps (D 100 term) 1e-14; T3 = T1 + eps sqrt(D+30), the term 1e-14 at D 100. Noise N(0, sigma) per row,
   numpy default_rng(seed), seeds 1, 2, 3; Pinf's row at D = inf takes the draw after the last row, with sigma 5.9e-24.
   The value of that row in a plant is T1's value at zeta = 0 (sum (-1)^k c_k): the pole term of T2 vanishes there, and T3's term has no limit, so
   it is dropped at D = inf (the only definition of the row; the real run uses the ladder's value).
8. **SK.** Cold start Q = 1 at every fit (leave-one-out too). Stop at max|dtheta| / max|theta| < 1e-40 between two steps, else after step 30; the
   30th iterate is the fit and its non-convergence is recorded.
9. **R's m.** Among the m = 2, 4, 6 that pass the plants, the one with the smallest RMS of (K48 - truth) / |spread| over the 118 left out,
   all plants and seeds pooled; ties to the smaller m. R then enters the choice rule as that one form.
10. **Held-out bars (real data).** Judged at K 48 (the fit main would carry); K 56 is reported beside it. z = r / (sigma sqrt(1 + v)); for R,
   v uses the Gauss-Newton rows (dR/dtheta) / sigma at the SK limit.

## Disclosure: a real-data smoke run of P before the plants finished (2026-12-08 23:39 UTC)

`a10_real.py --forms P` was run once on the real rows to test the script while the plants were running (a10/smoke/, 3 min). Its
leave-one-out, held-out and low-D numbers for P were therefore seen before the plant table was. The registered order is plants first.
Nothing in the readings above, the plant sets or the pass rules was changed after it, and no form was chosen or dropped from it. The
real fits are redone from a clean run after the plants, and the table of record is that run's, not the smoke's.

## Step 2 outcome (2026-12-09 00:59 UTC)

Plants: 51 tasks, 23:32 to 00:48 UTC, files in a10/plants/, tables a10/plants_{scores,forms,controls}.csv and a10/plants_table.out.
Under the pooled reading P, P-inf and R2 pass T1-T3 at all three seeds; R4 and R6 fail T3 at all seeds because the 256-bit ball solve
raises (guard 1e-30, not loosened). R takes m = 2. The mutation control (truth moved by 10|spread|) fails every form and both
controls, so the scoring can fail.

The registered control did not fire: P on T2 and T3 with the term at 1e-10 passes (pooled 0.97 and 0.94, at all seeds). It does
not fire in the per-set reading for C2 either (0.97, 1.00, 0.95); C3 fires there (ladder 0.86). The prediction "P fails T2 and T3"
is false in the pooled reading.

Cause (diagnostic only, unregistered, P only, no real fit; a10/ctl_diag/, a10/ctl_sweep/, a10_ctl_diag.py):
- The hit test |err| <= 3|spread| is scale-free where the added term exceeds sigma: the pooled fraction for T2 is 0.979 for every
  eps from 1e-8 to 1e-2, and for T3 0.938 from 1e-12 to 1e-8. Raising eps to 1e-10 cannot move it.
- At eps >= 1e-6 the T3 score is 0.000 only because the K 48 fit raises on the absolute ball-radius guard (1.1e-30), not
  because of the model.
- The map x = 2 zeta - 1 puts the registered pole (D = 30 +- 25i) at Bernstein rho 1.232 and the branch (D = -30) at rho 2.45.
  Their truncation errors at K 48 (4.6e-5 and 2e-19, times the term) fall geometrically, so K 56 - K 48 tracks the error and the
  hit holds. Singularities moved to the D = 3 end (branch at D 3 and 2.9, poles at 3.5 + 0.5i and 3.02 + 0.02i) also leave P at
  0.94 to 1.00 pooled.
