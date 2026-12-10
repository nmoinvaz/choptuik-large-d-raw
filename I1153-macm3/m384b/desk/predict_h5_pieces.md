# desk/predict_h5_pieces: the centre series' pieces at the shared points, M 384 seed against M 320 state (#1153), written 2026-12-10 07:30 UTC, before any series is evaluated

Order: t5, 2026-12-10 07:30 UTC. No solve, nice 10, stop by 09:30 UTC. D: 3.028, 3.020, 3.016, 3.0155; shared idx 12, 18, 24 of the seed (M 320 idx 10, 15, 20).

What I read in hp/src/model.rs (centre_series, lines 553-640) before writing this, with no value computed:
- Every piece of the centre series is pointwise in theta (Cauchy sums cs of the series coefficients at each grid point: q2_k, a2_k, (a q2)_k, (a a2)_k, (c a2)_k,
  (c p)_k, (c m)_k, the r3 and r4 numerators) except the two derivative terms dp_k = omega sigma D p_(k-1) and dm_k = omega sigma D m_(k-1), where D is the odd M x M d/dtheta.
- The only theta-dependent quotient is 1/c0 (invc, shared by p_k and m_k, numerator r4 mu12 - r3 mu22, denominator c0 times the scalar -(k-1)(k-1+n)); the factors 1/(k+n-1)
  of a_k and 1/k of c_k are scalars. So the only denominator at idx 18 is c0(theta_18), the centre value of c, which is also unknown 2M..: z[M + 18].
- Consequence (aliasing account of H5): pointwise pieces agree at shared points whenever their inputs do. Order 1 and 2 inputs are band-limited (p1, c0 have k up to 319) so p_2 agrees
  at shared points (it is pointwise in c0, p1, D p1, and D of a band-limited p1 is exact at both M). p_2 has content up to 2 x 319, aliased differently on the two grids, so
  D p_2 differs at shared points: the first differing piece is dp_3 / dm_3, hence r3_3, r4_3, p_3, m_3 (k = 3). Then q2_4 (contains p_3 p_1), a_4 differs (k = 4), then c_5.

Predictions (H5 and mine), per D:
1. First differing piece: dp_3 and dm_3 (k = 3), at every D, relative difference to the largest value of that coefficient at the shared points; "differs" means above 1e-13.
   Size of the first difference relative: 1e-8 to 1e-4 at 3.028 (its tails are 1.3e-4 p1, 1.8e-6 a), growing 3 to 10x to 3.0155 as the M 320 tails do.
2. H5 (t5's prediction): a denominator at idx 18 falls by at least 100x from 3.028 to 3.016, and the residual there is about the aliasing difference divided by that denominator, within 10x at each D.
   Reject H5 if no denominator at idx 18 falls by 10x or more over 3.028 to 3.0155, or if the numerator's difference alone grows like the residual.
3. My forecast: H5 is rejected by its first rule. The denominator c0(theta_18) is the centre value of the sound speed, order 1; I forecast it changes by under 20% over 3.028 to 3.0155,
   and c0 is the only theta-dependent denominator. If so, the 1.7e7 growth of the idx 18 residual cannot come from a reciprocal of the centre equations; it must be in the numerators' difference
   (grows like the residual: the second reject rule, also fired) or in the sum of the series at x0 (the weights x0^k times coefficients that stop decaying). Not part of H5 and not a planned test, but
   cheap and printed: per order k the size of the term |Delta(field_k sigma^k)| (x0/sigma)^k at idx 18, and the order that carries the most of the idx 18 difference. My forecast: at 3.028 the
   difference is carried by orders 3-6 and falls fast with k; at 3.0155 the largest term moves to high k (30 or more) because the coefficients at theta_18 decay slowly (the series' radius at that theta closes toward x0).
   That forecast is a guess; if the carrying order stays low, the idx 18 growth is in the low-order aliasing difference itself.
4. Residual identity: the residual at a shared point (seed) minus M 320's = sum over k of the field differences times (x0/sigma)^k, because node 0 agrees at shared points. This is the control below.

Controls (each can fail):
- C0 reconstruction: the centre block of F recomputed as Horner(series at x0/sigma) minus node 0's state, from solver.series on the stored seed, must equal the stored F.npz centre block to 1e-13 absolute
  at every theta (seed and M 320). Fails: the series reading or the Horner is wrong, the test stops.
- C1 identity resample (t5): the M 320 state resampled 320 to 320 (lift3028/id320_D3.0280.npz, the S2 state): every series coefficient equals the M 320 state's to 1e-15 relative at all theta. Fails: the "differences" below include resample noise.
- C2 seed cut at k <= 160 (t5), built from the 3.028 M 320 state by zeroing every theta harmonic above k 160 in every field and resampling to 384 by the lift's own call, and C3 cut at k <= 100 (mine), same.
  Forecast from the aliasing account: cut 160: p_3 equal at shared points to below 1e-12 relative (p_2 has content up to 320, the edge harmonic only), first differing order 4 for p and m, a at 5, c at 6;
  cut 100: p_k, m_k equal through order 4 (p_3 up to 300 is under both Nyquists), first differing order 5 for p and m, a at 6, c at 7. Uncut: p, m at 3, a at 4, c at 5.
  If the cut seeds differ one order earlier than forecast, the bandwidth account of where the first difference comes from is wrong, and I say so.
- C4 shared-point map: the one of shared_pts.py (planted function, shifted by one fails).
