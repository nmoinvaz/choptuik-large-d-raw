# Order (i): sigma of J along M on rn D 3.0220; state-independence at nh M 320; the low-k vector across D. Predictions, written 2026-12-11 02:59 UTC, before any run of this order.

Tool and settings as order (f)-(h) (`tools/weak_dir.py`, w 8, 24 iterations, 14 threads, exact |J x| in double-double), one lane, no Newton, compiled M only.

## 1. rn D 3.0220 at M 192 and M 256
States: the stored rn chain holds only M 320 and M 384 at this D (raw I1153-dh610/march/mq_D3.0220_M320.npz, aff3e979 for M 384), so M 256 and M 192 are
`tools/build_seed_nh.py` (resample_z exact, h and hp by FFT) applied to `inputs/spectra/mq_D3.0220_M320.npz`: `states/rnq_D3.0220_M256.npz`, `..._M192.npz`. These are cut-down
M 320 states, not solutions at M 192/256 (F is the truncation error). Order (g) found sigma state-independent to 1% at rn M 384 (seed against converged, |A-B|_2/|z|_2 1.2e-3), which is why a cut-down state is a probe of J.
Tool fix found while building: `trig` in build_seed_nh.py aliased q = -95 .. -33 when cutting to M below 2 x 96 (a later positive k overwrote the negative one); h and hp of any state cut to M 192 by the
earlier version are off by 2e-4 relative (the nh M 192 smoke state of order (f) is one: its sigma, 8.2e-7 .. 1.4e-6 and the dz.x identity, were measured with that h). Fixed (`lim = min(m, mn)//2`); round trip now 5e-16. I will rerun that M 192 check only if t5 asks.
Predictions (estimates, not bounds):
 a. sigma_1(256) = 1.0e-7 .. 3e-7 (60%): within 2x of the M 320 value 1.5e-7. sigma_1(192) = 1e-7 .. 4e-7 (55%). The nh values were 8e-7 (M 192) and 6e-7 (M 320).
 b. Threshold, not smooth: sigma_1(256)/sigma_1(320) < 10 (75%). A smooth exponential fall through all M would put it at (1.8e5)^1 = 2e5 above, i.e. 3e-2: I give that 3%.
 c. Between 320 and 384 the fall of 1.8e5 happens in the last 64 harmonics: it is a band-edge effect (vectors at k 0.84 .. 0.99 M); I expect the weak vectors' k/M at 192 and 256 to be the same 0.9 .. 0.99 band.
 d. Controls (a), (b) pass at both, if the tool starts: set_tilt needs hp = dh/dtheta to 1e-10, which failed for nh at M 160 (it failed with the wrong h; the bug above may have been the cause). 65% it starts at M 192.
Reading of (b): "threshold" means sigma stays within 10x of 1.5e-7 down to M 256 and the 1.8e5 happens between M 320 and M 384; "smooth" means a roughly constant factor per 64 harmonics (the ratio 256 to 320 near 1.8e5^(1) vs the M 192 to 256 ratio similar).

## 2. nh D 3.0120 at M 320, perturbed
States: `tools/perturb.py` on `inputs/nh/nh3120r_D3.0120_M320.npz` (|F| 1.1e-28): z + eps |z|_2 g/|g|_2, g standard normal over all unknowns but Delta, seed 20261211.
eps = 1e-6 as ordered, and eps = 1e-3 (the size of order (g)'s A against B, 1.2e-3, which is the test that found sigma state-independent; 1e-6 alone is a weaker test than (g)). Delta, h, hp unchanged.
 a. eps 1e-6: sigma_1..8 within 1% of the unperturbed values (8.23 8.33 8.34 10.8 10.9 12.8 12.8 15.0 e-7), shares of the unperturbed 8 in the perturbed span >= 0.99 (80%).
 b. eps 1e-3: sigma_1..8 within 3% (60%); the weak low-k vector (rank 1 at 3.0120) unchanged (share >= 0.95) in 55%. It can fail: if the random perturbation reaches the band-edge components it would move sigma by about |Delta J x| ~ 1e-3 x O(1) >> 1e-6, so a change of more than 10% is the outcome that says "not state-independent": 25%.
 c. F of the perturbed states is |F| 1e-3 .. 1e-1 (eps 1e-3) and 1e-6 .. 1e-4 (eps 1e-6), reported only.
 d. Controls (a), (b) pass. The comparison script's own control: weak_same.py with permuted rows gives shares near 0 (it did).

## 3. The low-k vector across D (no new run)
Vectors: `out/weak/nh3140r_M320_X.npz` (rank 5, j 4), `nh3130r` (j 2), `nh3125r` (j 2), `nh3120r` (j 0), `nh3115s` (j 0); from their k profile and Delta amplitude (energy above 0.9375 M below 0.05).
Mapping: the unknowns are values at nodes (the 21 nodes are identical at all D: checked, equal lists), the plans differ (segs equal only for ... 3.0120 against the others differ) but a plan only sets how the flow between nodes is integrated, not the coordinates of the unknowns,
so z of two D have the same layout and I take the overlap in those coordinates, not on a common grid. Caveat: the physical meaning of a coordinate shifts slowly with D (h, hp differ); the overlap is of coordinate vectors, which is what the Newton step lives in.
 a. |<v_D, v_D'>| between neighbouring D (0.0005 or 0.001 apart): >= 0.9 (65%). 3.0140 to 3.0130 (rank 5 to 3, a near-degenerate pair around it) may be lower: 0.5 .. 0.95.
 b. The share of v_D in the 8-span of D' is >= 0.99 (75%).
 c. The overlap of the low-k vector with the band-edge vectors of the same D' is below 0.05 (90%).
 d. Control: overlap with a permuted-rows copy is 0.00x, and the overlap of the low-k vector with a band-edge vector is small (c); a result near 1 for a random pair would fail the check.
Report the overlap chain 3.0140-3.0130, 3.0130-3.0125, 3.0125-3.0120, plus 3.0120-3.0115 (predictor), and the end-to-end 3.0140-3.0120.

Order of runs: rn M 256, rn M 192, nh perturbed 1e-6, nh perturbed 1e-3. Item 3 is numpy on the stored vectors. Cap 90 min from 02:58, so 04:28; no run starts after 03:55.

## Added 03:53 UTC (before the run): the 1e-3 run did not start
The eps 1e-3 run sat 28 min in `ch.replan(zh, zl, 1e-30, 0.05)` (tool's first step) with no first log line, where eps 1e-6 took 25 s; killed. Result of the 1e-6 run, already seen: sigma_1..8 within 0.1% .. 3.4% of the unperturbed (prediction 2a said 1%: wrong at 3 of 8),
shares of the unperturbed vectors in the perturbed 8-span 0.996 (low-k vector), 0.94, 0.93, 0.70, 0.73, 0.66, 0.53, 0.25. The lower shares are the near-degenerate band-edge pairs (sigma 10.8/10.9, 12.8/12.8): 24 iterations resolve a cluster only as a subspace.
Replacement run: eps 1e-4, timeout 25 min (a hang in replan is a finding). Prediction: replan finishes (55%); sigma_1..8 within 10% of the unperturbed (65%), low-k vector (sigma_1 here) keeps share >= 0.95 (60%); sigma_1 not moved by more than 3x (90%).

## Result of the replacement run (04:18)
eps 1e-4 also stayed in `ch.replan` until the 25 min timeout, no log line. Prediction (55% it finishes) wrong. No run at eps above 1e-6 exists; the cap (04:28) leaves no time for 1e-5.
