# desk/predict_h3_margin: H3 (tilted chart's margin closes at the jump's theta index), written 2026-12-10 07:23 UTC, before the table is built (#1153)

Order: t5, 2026-12-10 07:24 UTC. Desk test, no solve, nice 10, 4 threads, stop by 09:30 UTC.

Disclosure first. Listing the JSON keys of the stored seed outputs earlier today printed the margin fields of the nine seeds
(gap_min, gap_theta_index, margin_min, margin_theta_index), so the margin half of this prediction is not blind. What I had not
looked at before writing this: the theta index of the seed's largest centre residual per D (other than 3.016, idx 18) and any ratio.

Data source. jac_diag.py --blocks_only on a seed prints and stores exactly the fields asked for (profile margin and min(c - x)
with theta indices, blocks with each field's max and theta index, pivots) and writes the residual F. The nine seeds were each run
that way (seedjumps/, diag3016/, diag3018/, diag3020/, lift3028/S3seed), same M 384 and same plan as the table rows. I re-derive the
residual peak from each stored *_F.npz instead of rerunning, and rerun nothing unless those files disagree with the JSON.
Definitions: "min(c - x)" is gap_min (the profile's d = c - (xi + h beta) over the valley segment's plan, theta index gap_theta_index);
"margin" with the chart term (omega x_theta) is margin_min. Both are tabulated; the rule below is applied to each.
Theta index = grid index j of theta_j = pi j / M on M 384, the same convention in the profile and in the residual's blocks.

Prediction (H3 as stated by t5): the largest centre residual sits within 3 theta indices of the margin's index at every D from 3.018 down,
and residual / a-tail grows as a power of 1/margin (p fitted on 3.020, 3.019, 3.018, 3.017, 3.016, 3.0155, with its spread).
Reject H3 if the peak is more than 3 indices from the margin's at two or more of 3.018, 3.017, 3.016, 3.0155, or if the margin shrinks
by less than 10x from 3.028 to 3.0155.

My own forecast, from what I had seen: H3 is rejected on both counts.
- Margin size: |min(c - x)| goes 9.3e-4 (3.028) to 1.9e-3 (3.016): it grows, it does not close; margin_min stays 5.5e-4 to 5.8e-4.
  Shrinkage factor below 1, rule 2 fires.
- Index: the centre residual peaks at idx 18 at 3.016 (all four fields), gap index is 38 and margin index 79: 20 and 61 apart. I forecast
  the peak stays at idx 17-21 for every D from 3.018 down, so rule 1 fires at all four D.
- The power fit p: 1/margin changes by a factor of 2 or less over 3.020 to 3.0155 while residual/tail changes by 1e5 or more, so p would
  be 20 or larger with a large spread and no meaning; I report it with that reading and do not use it as support.
Weak directions (diag3016, diag3018 *_weak.npz): theta index of the peak of each direction's centre data. Forecast: broad, no single index; the
p1 weight is spread over k 100-310 at 3.018, so no sharp peak near idx 18 or the margin's.
Controls written before the run: (1) the residual's peak index recomputed from F.npz must equal the JSON's blocks[0].theta_index;
(2) a planted check: the same peak finder on a synthetic residual with a known peak at idx 37 must return 37 (and fails if I shift it to idx 12).
