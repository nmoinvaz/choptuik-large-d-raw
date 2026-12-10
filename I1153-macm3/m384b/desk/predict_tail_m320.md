# desk/predict_tail_m320: theta-spectrum tails of the stored M 320 states (#1153, t5's H; written 2026-12-10 06:46 UTC, before the computation)

H (t5): the M 320 solutions below about 3.02 are under-resolved at the centre; the M 384 and 512 grids sample between M 320's points and show a residual. H2: the centre equations depend on M at fixed content.
Test (no solve): for each stored converged M 320 state (3.028 mq, 3.024 mq, 3.022 mq, 3.020 mqf, 3.019 m319, 3.018 m318b, 3.017 m317, 3.016 m317, 3.0155 m317; raw I1153-dh610), take the theta spectrum of
- node 0's a (the field of the centre block's residual), node 0's p, m, c;
- the centre unknowns p1 (odd harmonics) and c0 (even), which the centre series is built from;
with near_null.harmonics on the half grid theta_j = pi j / M (the parity class that carries the weight; the other class's weight is reported as a check).
Global tail = max |c_k| over k > 0.9 M (k 289..319) / max |c_k| over all k. Local tail: the same on the function times a Gaussian window (sigma 5 grid points of M 320, i.e. 5 pi / 320 in theta) at theta = pi 18 / 384 (the M 384 index 18) and at theta = pi 21 / 512 (the M 512 index 21), on the 2 pi-periodic extension of the field by its parity. The local spectrum has no relation to a fixed theta index unless windowed; this is why I window. Slowest decay: k10 and k14, the smallest k above which every |c_k| / max falls below 1e-10 and 1e-14 (319 when it never does).
Seed jump: the centre block of the M 320 -> 384 seed, known at 3.028 (1.2e-5), 3.020 (7.1e-5), 3.018 (1.1e-3), 3.016 (2.58); the others (3.024, 3.022, 3.019, 3.017, 3.0155) by jac_diag --blocks_only on a seed built for them, after the spectra.

Predictions.
1. The centre p1 tail at 3.020 is about 2e-4 (known from the 3.020 seed: |p1_301| 0.047 against 221.5 at k 1), far above 1e-16, and its k14 is 319 at every D (content does not reach round-off inside the band). 85 percent.
2. Node 0's a tail: between 1e-10 and 1e-3 at 3.016: 60 percent; at round-off (1e-14 or below): 25 percent; above 1e-3: 15 percent.
3. The tails grow as D falls: 3.016 / 3.028 ratio at least 100 for the centre p1 or node 0 a: 40 percent; a ratio of 3 to 100: 40 percent; below 3 (flat): 20 percent.
4. Local tails (idx 18, 21) are within a factor 10 of the global tail: 60 percent.

Reject and support rules (written before).
- H rejected if the node 0 a tail AND the centre p1 and c0 tails stay at or below 1e-14 relative at every D.
- H weakened (does not explain the growth of the jump) if the tails are flat within a factor 10 across 3.028 to 3.0155 while the seed jump grows by 1e5.
- H supported if the tail at 3.016 exceeds that at 3.028 by a factor of at least 100 and the rank order of the tails over D matches that of the seed jumps (Spearman at least 0.8 over the D with seeds).
- A tail above 1e-10 at every D with a flat trend says the M 320 states are truncated everywhere (including 3.028, where the seed jump is only 1.2e-5), so it fits neither H as the cause of the D dependence nor the rejection; I will say so.
Stop by 08:00 UTC; no solve; 2 threads, nice 10.
