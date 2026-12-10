# desk/predict_h2_h4: H2 against H4 at the shared theta points of M 320 and the M 384 seed, written 2026-12-10 07:27 UTC, before any shared-point residual is read (#1153)

Order: t5, 2026-12-10 07:31 UTC. Desk test, no solve, nice 10, stop by 09:30 UTC. No new solve; the M 320 residuals at 3.020, 3.018, 3.0155
would be evaluated by jac_diag.py --blocks_only on the stored M 320 states (the residual only, as in lift_steps S1), the 3.028 and 3.016 ones exist
(lift3028/S1src_*_F.npz, blk320_3016/).

Grid (from hp/src/model.rs, doc lines 4 and 145): fields p, m odd and a, c even in theta, on the half grid theta_j = pi j / M, j = 0..M-1
(period pi, folded). The centre block of the residual is the centre series at node 0 minus node 0's state: 4 fields x M values at those theta_j.
So the seed's idx 18 is theta = pi 18/384 = 0.046875 pi (8.44 degrees); M 320's idx 15 is the same theta. The grids share theta_j wherever j/320 = k/384:
k = 6m <-> j = 5m (gcd 64), m = 0..63. Shared points within 3 indices of idx 18: 18 itself only (12 and 24 are the next shared, 6 apart; 15 and 21 are not shared).
(M 512: k = 8m <-> j = 5m.)

Control (planted, first): at 3.028 the seed's centre residual at every shared point must equal the M 320 source's residual at its point: |difference| at most 1e-12
in every field at every shared point (M 320's own residual is 1.4e-15 at most; resampling at a shared point is exact up to 1e-16; amplification by the series' D
matrices is below 1e3). If it fails, the test stops and is reported: the residual is then not pointwise in theta, and no later D is read.

Rules for the later D (3.020, 3.018, 3.016, 3.0155), shared points idx 12, 18, 24 and 0..60 in steps of 6:
- H4 supported: the seed's residual at the shared points idx 0-60 is within 1e-12 of M 320's, and the seed's residual between them is large (idx 15-21 non-shared at least 1e-6 at 3.016).
- H2 supported: at 3.018, 3.016 and 3.0155 the seed residual at shared idx 18 is at least 1e-6 (3.016) and 1e3 times M 320's at that point at each of them.
- Anything else is reported as neither.

My forecast, and it is not blind in one respect: I already hold the seed's residual at idx 18 for the a field at 3.028 (1.1e-9, desk/h3_idx18.out), which is a shared point, and M 320's
total |F| there is 1.4e-15. So I forecast the control FAILS at 3.028 (the seed's shared-point residual is about 1e-9 at idx 18 against below 1e-15 for M 320), the residual is then not pointwise,
and the test stops at 3.028 with the verdict: the residual at a fixed theta depends on M at fixed content, which is H2's mechanism (a step that is not pointwise in the fields),
which makes H4's premise (equal residual at shared points) false. I do not know which step (a product aliased past M, a D applied to a product) and will not claim one.
If instead the control passes, my forecast for 3.016: shared idx 18 residual at least 1e-6 (H2) because the idx 18 spike (2.6) is at a shared point.
Controls for the reading: (1) the shared-point map is tested on a planted function: a smooth band-limited g(theta) sampled on both grids; its values at the mapped points agree to 1e-15,
and with the map shifted by one (k = 6m + 1) they do not.
