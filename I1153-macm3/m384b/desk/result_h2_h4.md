# desk/result_h2_h4: the 3.028 control fails, the test stops there (#1153; 2026-12-10 07:27 UTC)

Prediction and rules: desk/predict_h2_h4.md (pushed a345931f5 before any shared-point residual was read). Script desk/shared_pts.py, output desk/shared_pts_3028.out.
Stored residuals only (lift3028/S3seed_D3.0280_M384_F.npz and S1src_D3.0280_M320_F.npz), no solve, no new run.

Grid. The centre block uses the half grid theta_j = pi j / M, j = 0..M-1 (period pi, folded; p, m odd, a, c even; hp/src/model.rs doc lines 4 and 145).
Seed idx 18 is theta = pi 18/384 = 0.046875 pi (8.44 degrees) = M 320's idx 15. Shared points: seed k = 6m <-> M 320 j = 5m, m = 0..63; idx 18 is itself a shared point.

Planted map control: values of a band-limited even function at the mapped points agree to 2.9e-15, and with the map shifted by one they differ by 0.32. The map is right.

Control at 3.028, FAILED (limit 1e-12 for the largest shared-point difference over all four fields):
| field | max seed residual at shared points | max M 320 residual at shared points | max difference | max seed residual between shared points | idx 18: seed; M 320 |
|---|---|---|---|---|---|
| p | 1.27e-6 | 3.6e-18 | 1.27e-6 | 1.62e-6 | -6.9e-8; +1.3e-18 |
| m | 7.6e-7 | 2.7e-18 | 7.6e-7 | 1.33e-6 | -9.1e-8; -1.4e-19 |
| a | 5.9e-8 | 9.3e-18 | 5.9e-8 | 1.22e-5 | +1.15e-9; +7.8e-18 |
| c | 4.9e-11 | 4.6e-21 | 4.9e-11 | 2.93e-8 | +4.3e-13; +4.6e-21 |

Reading, as the order says: the seed's centre residual at a shared theta point is not M 320's residual there. At 3.028, where the seed's total |F| is only 1.2e-4, the difference is 1e-6 in p
and 6e-8 in a, nine to eleven orders above M 320's 1e-17. Resampling is exact at shared points (checked above: values agree to 1e-15), so the same content gives a residual at the same theta
that depends on M. The residual is not pointwise in theta; the test of H4 against H2 by shared points has no meaning, and no later D is read. Forecast: hit (fail at 3.028; magnitude about 1e-9
was my forecast for a at idx 18 and it is 1.1e-9; the p and m differences of 1e-6 were not forecast).
What this does and does not show. It shows the residual at a fixed theta depends on M at fixed (resampled) content, which is H2's premise, and it does so already at 3.028, where nothing is wrong
(the seed's solve converges there). It does not show the cause. It does not by itself tell why the effect grows with M's mismatch at idx 18 as D falls: at 3.028 the shared points carry
about 1e-8 to 1e-6 of residual in p, m, a with no spike at idx 18 (a at 12, 18, 24: -1.2e-9, +1.2e-9, -1.1e-9, a smooth pattern, the same size at all three).
Not run: any term-by-term evaluation (the order allows it only if H4 holds).
Candidate next test (t5's call; none started): evaluate the centre series' pieces at 3.028 on the M 384 seed and on the M 320 state at theta 12, 18, 24 (the series' q^2, a^2, the (a q^2) product,
the folded D applied to it) and find the first piece whose shared-point values differ; the controls would be the identity resample (M 320 to 320, residual 2e-13) and a seed with the content cut at k <= 160.
