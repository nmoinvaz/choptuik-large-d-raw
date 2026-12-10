# desk/result_h5_pieces: the centre series' pieces at the shared points, M 384 seed against M 320 state (#1153), 2026-12-10 07:44 UTC

Order: t5, 2026-12-10 07:30 UTC. No solve, nice 10. Predictions and reject rule: desk/predict_h5_pieces.md (pushed before any series was evaluated).
Code: desk/series_pieces.py (controls C0, C0b; pieces), desk/h5_pieces.py (table, C1-C4), desk/h5_extra.py, desk/h5_terms.py. Outputs: desk/h5_pieces.out, h5_extra.out, h5_terms.out.
hp rev cb6c9ab9. Shared points: seed k = 6m, M 320 j = 5m; seed idx 12, 18, 24 are M 320 idx 10, 15, 20.
The M 320 reference is its hi parts (the seed is resampled from them; resample_z drops lo parts, see C1).

## Verdict

H5 is rejected by its first rule: the only theta-dependent denominator, c0(theta_18), falls 1.27x from 3.028 to 3.016 and 1.28x to 3.0155 (rule: at least 10x). The second rule's trigger did not fire:
the numerator's difference grows 18x (1.4e-7 to 2.5e-6) while the residual grows 2.3e9x. The first aliasing difference is real and sits where predicted, but it grows only 12x over the range.
The idx 18 growth is in the sum of the seed's series at x0: the seed's series terms stop decaying (envelope per order 0.68, 0.88, 1.02, 1.07), and they are all difference (seed term = difference to M 320's), while M 320's own terms decay (0.50, 0.68, 0.84, 0.86).

## First differing piece, per D

First piece to differ above 1e-13 relative, in computation order: dp_3 (D p_2, the folded D; dm_3 equal to it) at every D. Orders 0, 1 agree exactly at the shared points (0.0).
Per piece, first order that differs (the same at all four D): dp, dm, r3, r4, numP, numM, p, m at 3; q2, s, a, c at 4; a2 (the pre-value) and t3 at 6.
(The kernel applies D only to p_(k-1) and m_(k-1), so "the folded D of each product" is dp_k and dm_k; q^2, a^2, a q^2 are q2, a2, s and t3.)
Values at idx 18 (seed, M 320, difference); relative = max over the 64 shared points of |difference| / max |value|.

| D | first piece | relative | seed dp_3 | M 320 dp_3 | difference | seed p_3 | M 320 p_3 | difference | c0 idx 18 (seed = M 320) | c0 / c0(3.028) |
|---|---|---|---|---|---|---|---|---|---|---|
| 3.028 | dp_3 | 4.3e-4 | 3.746e-8 | -7.938e-9 | 4.5e-8 | 1.698e-6 | -6.856e-7 | 2.4e-6 | 9.525e-3 | 1.000 |
| 3.020 | dp_3 | 1.3e-3 | -9.184e-8 | -3.507e-7 | 2.6e-7 | -5.138e-6 | -2.085e-5 | 1.6e-5 | 8.241e-3 | 0.865 |
| 3.016 | dp_3 | 3.4e-3 | 2.794e-6 | 2.270e-6 | 5.2e-7 | 1.858e-4 | 1.510e-4 | 3.5e-5 | 7.521e-3 | 0.790 |
| 3.0155 | dp_3 | 5.2e-3 | 3.456e-6 | 2.625e-6 | 8.3e-7 | 2.320e-4 | 1.760e-4 | 5.6e-5 | 7.426e-3 | 0.780 |

Next pieces (relative to the 64-point maximum), idx 18 differences: q2_4 1.6e-7, 1.2e-6, 2.8e-6, 4.5e-6; a_4 2.0e-8, 1.5e-7, 3.4e-7, 5.6e-7 (3.028, 3.020, 3.016, 3.0155). All in desk/h5_pieces.out with idx 12 and 24.
Denominators: c0 is the only theta-dependent one (invc, shared by p_k and m_k, with the scalar -(k-1)(k-1+n)); its minimum over theta is 9.50e-3 (3.028), 8.24e-3, 7.52e-3, 7.42e-3, at idx 12, 17, 20, 20 (seed).
The numerators (idx 18, max of numP_3, numM_3 difference): 1.37e-7, 7.8e-7, 1.6e-6, 2.5e-6.

## Residual at idx 18 and where it comes from

The centre residual (series sum at x0/sigma = 1.2861 minus node 0), seed, max over p m a c at idx 18; M 320 is 3.5e-18 at all four D.
The residual difference seed minus M 320 equals the sum of the per-order field differences times (x0/sigma)^k (identity checked at every D).

| D | seed residual idx 18 | Delta numerator_3 / c0 / delta_3 (the aliasing difference over the denominator) | residual / that | largest term order | its size | orders carrying 90% of the term sizes |
|---|---|---|---|---|---|---|
| 3.028 | 9.1e-8 | 2.4e-6 (as p_3) | 3.8e-2 (relative to dnum/c0/delta) | 15 | 4.2e-3 | 19 |
| 3.020 | 1.8e-6 | 1.6e-5 | 1.1e-1 | 17 | 3.0e-1 | 25 |
| 3.016 | 2.6 | 3.5e-5 | 7.4e4 | 78 | 6.0 | 90 |
| 3.0155 | 2.1e2 | 5.6e-5 | 3.7e6 | 100 (last kept) | 3.5e2 | 100 |

Series terms, |field_k sigma^k| (x0/sigma)^k at seed idx 18 / M 320 idx 15, field max (desk/h5_terms.out), 101 orders kept:

| D | seed term at orders 20 / 40 / 60 / 100 | M 320 term at 20 / 40 / 60 / 100 | seed envelope growth per order (40 to 100) | M 320 |
|---|---|---|---|---|
| 3.028 | 1.2e-4 / 2.7e-7 / 2.0e-12 / 2.4e-17 | 2.1e-8 / 5.7e-14 / 9.8e-20 / 4.1e-32 | 0.68 | 0.50 |
| 3.020 | 2.9e-2 / 6.1e-3 / 1.0e-4 / 3.2e-6 | 2.4e-4 / 4.5e-8 / 4.2e-12 / 5.4e-18 | 0.88 | 0.68 |
| 3.016 | 2.3e-1 / 1.4 / 5.6e-1 / 4.3 | 1.0e-2 / 9.2e-4 / 5.5e-8 / 3.4e-8 | 1.02 | 0.84 |
| 3.0155 | 8.6e-1 / 6.6 / 9.7 / 3.5e2 | 6.4e-2 / 5.2e-5 / 1.6e-6 / 5.9e-9 | 1.07 | 0.86 |

From order 10 on the seed's terms equal their difference to M 320's to the digits shown (the M 320 terms are smaller by 20x to 1e15x from order 15 on). So the idx 18 residual is the truncation (order 100) of a series whose noise part has a per-order growth near and above 1 at x0/sigma = 1.286.
The aliasing difference itself (dp_3 / p_3) rises 12x (4.3e-4 to 5.2e-3) over the range, while the residual rises 2.3e9x.
Extras (desk/h5_extra.out): the near-Nyquist content that sets the aliasing grows with D falling: p_2 harmonic 319 of the M 320 state 1.0e-7, 2.4e-7, 8.1e-7, 1.1e-6 (11x), 1/c0 harmonic 320 4.0e-6 to 8.6e-6. 1/c0 is not band-limited, which is why a band cut of the seed does not remove the first difference (C2, C3).

## Controls

| control | result |
|---|---|
| C0 rebuild: Horner(series at x0/sigma) minus node 0 against the stored F centre block | PASS: seed 3.028 1.1e-16, 3.020 1.1e-16, 3.016 1.4e-15 (max F 2.6), 3.0155 1.1e-13 (max F 2.1e2); M 320 3.028 2.2e-16, 3.016 2.8e-17. No stored F for M 320 at 3.020 and 3.0155 (not tested there) |
| C0b the pieces rebuild the kernel's a_k, c_k to 1e-15, and the kernel's D p_(k-1) (dmat_odd) equals the dp derived from its p_k, m_k to 1e-15 | PASS at all eight states. First try: my own dense D matrix gave 1.1e-11 on a planted sine and failed the dp check; replaced by the kernel's dmat_odd (D sin 3 theta to 3.4e-13) |
| C1 identity resample against the stored M 320 state (t5: 1e-15 relative, every coefficient) | FAIL as ordered: 4.1e-8 (order 100); 3.5e-16, 1.1e-14, 1.3e-13, 1.8e-12, 2.0e-11 at orders 2 to 6. Cause: resample_z drops the lo parts, up to 5.4e-14 absolute in the M 320 state |
| C1b the same against the M 320 hi parts (the seed's source), used for all tables | PASS for orders 0 to 20 (4.9e-16); 2.2e-15 at order 98 (tiny coefficients), above 1e-15 there, so the 1e-15 bound is not met at the highest orders |
| C2 seed cut at k <= 160 | forecast (first differing order 4 for p, m) wrong: dp_3 differs (1.8e-6 relative); same first order 3 |
| C3 seed cut at k <= 100 | forecast (order 5) wrong: dp_3 differs (1.1e-9 relative); same first order 3 |
| cut at 319 reproduces the M 320 state | FAIL 1.3e-6, even fields carry harmonic 320 (the Nyquist); cut at 320 reproduces it to 2.3e-16 relative (absolute 2.3e-13 on values up to 996: my absolute bound 1e-16 was too tight, relative passes) |
| C4 shared-point map | PASS: planted function 2.4e-15, shifted by one 5.3e-2 |

The bandwidth account in my prediction (p_2 band-limited, so equal at shared points through D) is wrong because p_2 carries 1/c0. The cuts reduce the first difference by 4e5x (cut 100) and 2e2x (cut 160) but do not remove it.

## Scoring against the predictions

| prediction | outcome |
|---|---|
| first differing piece dp_3 and dm_3, order 3, all D | hit |
| its size 1e-8 to 1e-4 relative at 3.028, growing 3 to 10x | miss: 4.3e-4 (4x above the range), growth 12x |
| H5: a denominator at idx 18 falls at least 100x from 3.028 to 3.016 | miss: c0 falls 1.27x |
| H5: residual about the aliasing difference over the denominator, within 10x at each D | miss at three of four D (26x low, 7e4 high, 4e6 high at 3.028, 3.016, 3.0155) |
| mine: H5 rejected by its first rule | hit |
| mine: c0 changes by under 20% | miss: 22% to 3.0155 (21% to 3.016); c0 is 7e-3 to 1e-2, not order 1 |
| mine: the second reject rule also fires | miss: the numerator difference grows 18x, the residual 2.3e9x; it does not fire |
| mine: at 3.028 the difference is carried by orders 3 to 6 | miss: order 15 carries it (orders 3 to 6 are under 1e-3 of it); 90% up to order 19 |
| mine: at 3.0155 the largest term moves to high order | hit: 78 at 3.016, 100 (the last kept) at 3.0155 |

## What this says

- The first difference is the aliasing of D p_2 (p_2 contains 1/c0), as predicted, and it grows only 12x. It is not amplified by a closing denominator.
- The idx 18 residual is carried by the high-order terms of the centre series at x0, which are noise in the seed and decay in the M 320 state. Their per-order growth passes 1 between 3.020 and 3.016, which is where the idx 18 spike and the pivot collapse begin.
  The open question is the mechanism of that growth: the same recurrence that lets the M 320 state's own terms decay at 0.5 to 0.86 per order lets the seed's noise grow at 0.68 to 1.07.
- Not tested: whether the converged M 384 state's series decays at x0 at theta_18 (it would settle whether the divergence is a property of the seed's noise or of the problem at that theta); the kc truncation (101 orders kept; a seed series cut at lower kc would change the residual).
- No follow-on run until t5 reads this.
