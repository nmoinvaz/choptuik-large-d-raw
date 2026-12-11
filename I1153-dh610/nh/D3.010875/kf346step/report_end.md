# kf_step on kf 346 (M 384, D 3.010875): end report, 2026-12-11 21:02 UTC
Run 19:04:41 to 21:01:21 UTC (7000 s, rc 0; f64 step 6044 s), 8 threads, rev 50a92af3. Raw: kf346step/step.out, step.md, step_dz.npz, step_jvp_cut{0,1}.npz, step_line.npz, p1_bands.md.

## Results by stage
1. f64 step: max|F| 4.83e-3, |F|_2 2.97e-2; |dz|_2 1.0e6, max|dz| 2.43e5 at index 46 (a p1 entry; p1's largest entry is 262); pivots 2.5e-5..17.8.
2. dz energy: p1 1.000 of the total, no node block above 0.0005. By k/M: 0.027 (<0.5), 0.398 (0.5-0.8), 0.574 (0.8-0.9), 0.000 above 0.9 M. 0.451 in 0.9 kf..kf (k 311-346); above kf 4.7e-28.
3. Exact jvp, cut on and off alike: |F + J dz|_2/|F|_2 = 3.8e-8, F.(J dz)/(-|F|^2) = 1.000000. Per block 4e-10 (block 8) to 1e-7 (block 20), block 0 1.0e-6, block 7 5e-9, block 21 5e-8. The step is a true Newton direction of the frozen system.
4. Freeze on vs off along dz: 384 rows differ, all the horizon block's p rows (none outside); there frozen 1.5e-5, unfrozen 3.9; max|dz p1 above kf| 6e-10.
5. Line (lam 2^-0..2^-10, max|dz| 2.4e5 .. 238): |F|_2 NaN, 4.9e95, 1.6e82, 1.7e70, 1.5e59, 8.0e49, 1.1e41, 6.1e32, 1.4e25, 5.2e17, 8.7e11 (start 2.97e-2): no lam met Armijo. Blocks 1-20 stay at their start sizes (6e-4..5e-3) at every lam; blocks 0 and 21 carry the whole growth, block 0 as lam^11.3 to 11.8 (7e11, 1.8e15, 6.3e18 at 2^-10, 2^-9, 2^-8).
   Unfrozen at the best lam: same |F|_2 8.7265e11, block 0 max; unfrozen horizon p rows 7.6e8 (harmonics above kf 5.1e6).

## Forecasts scored
- Total 11000 s (9500-13500): 7000 s, miss (fast). max|dz| 10 (0.5-100): 2.4e5, miss by 4 decades.
- |F + J dz|/|F| 0.5 (0.01-5), P(<0.1) 0.30: 3.8e-8, below the range. F.Jdz/(-|F|^2) in 0.5-1.5 (P 0.45): 1.000000, hit.
- Freeze on/off differ only in the horizon p rows (P 0.85): hit. Line no-decrease reproduces (P 0.9): hit. Unfrozen max|F| within 3x of frozen (P 0.7): equal, hit.
- Largest-ratio block among 21, 7, 6, other: block 0 (other, P 0.25), excluding the phase row.

## (a) p1 content of the start state by band (tool p1_bands.py, selftest passes, mutations band and field fail; table in p1_bands.md)
| state | M | max p1 .0-.5 | .5-.8 | .8-.9 | .9-.95 | .95-1 |
|---|---|---|---|---|---|---|
| D 3.010875 converged M 320 | 320 | 262 | 8.1 | 1.5 | 0.44 | 0.25 |
| D 3.010875 start (that, resampled) | 384 | 262 | 4.8 | 0.19 | 2.9e-12 | 2.8e-12 |
| D 3.017 M 320 | 320 | 233 | 3.7 | 0.47 | 0.14 | 0.060 |
| D 3.0155 M 320 | 320 | 239 | 4.3 | 0.61 | 0.18 | 0.082 |
| D 3.028 converged M 384 (macm3) | 384 | 198 | 0.51 | 0.023 | 0.0057 | 0.0026 |
- The M 320 solution at D 3.010875 has p1 amplitude 0.25 at its own top band, 4x that of D 3.0155; at k 289-320 it is about 10x the M 384 solution of D 3.028 at the same k. It is not resolved at M 320.
- The M 384 start has p1 = 0.1 at k 313 and nothing above 320 (zero padding). The decay of p1 per 20 harmonics steepens (a factor 2.1 at k 261-281, 3.6 at 281-301), so no clean extrapolation to 346 or 384; D 3.028's smooth decay e^(-0.038 k), scaled by the 10x, would put 1e-2 to 1e-1 at k 340.
- So M 384 does not clearly resolve D 3.010875 either, and the step puts 45% of its energy at 311-346, where the solution has content that the start lacks.

## (b) Recommendation (one reason from the data each; ranked)
1. Continuation in D at M 384 from the nearest converged M 384 point (D 3.028 is the one I know, macm3 rn384_D3.0280): its start carries a real p1 tail above 320, where the resampled M 320 start has none, and stage 3 shows the problem is the start's missing tail, not the solver. The p1 content at fixed k grows about 10x between D 3.028 and 3.010875, so the steps must be small; the M 320 march took this many steps. Costs M 384 solves at each D.
2. Levenberg-Marquardt or a trust region capping |dz|: the linear model is exact (3.8e-8), so the model is trustworthy inside a radius; but stage 5 shows blocks 0 and 21 already explode at max|dz| 238 (lam 2^-10, p1 scale 262), with the growth lam^11.5, so the radius must be far below 1. It moves only well-conditioned directions and leaves the 311-346 part of F, so I expect a floor, not convergence. A globalizer, not a fix.
3. More M: the M 320 solution has 0.25 at its top and D 3.028's M 384 has 2.6e-3, so D 3.010875 needs more than 384; but M above 384 needs block storage, which refuses kfreeze (HP_DENSE_M_MAX 384), so it loses the freeze that holds the edge.
4. Re-noding block 7: against. dz is p1 only (all node blocks below 0.0005 of its energy) and blocks 1-20 do not move with lam, so nodes are not where this step fails; block 7 drove the earlier k >= 0.9 M mode, which this step does not contain.
kf 320 would move the near-null band to about 288-320 (stage 2: energy follows the cutoff); I agree it is not worth running.
