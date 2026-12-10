# Prediction: D 3.06875 M 512 pass 2 row by the default two-pass path (written 2026-12-10 21:51 UTC, before the run)
Start: inputs/lift1231h_D3.068750_M512.npz (macm3g's state, |F| 2.09e-26, 21 nodes incl. x0/2 = 0.0001565, 1133 steps). highm_check.py lift without --no_replan, --it_max=3, tag lift1231p: pass 1 (tol1 1e-14: F is below it, so one Newton evaluation, no step) then "pass 2 (re-planned)" on the plan of the pass-1 state (same state, so the same plan, about 1133 steps), tol 1e-28, accept 1e-25, floor 0.1. I stop the run once the points file holds the pass 2 row.
- Pass 1: one call, about 3000 s. Pass 2: call 1 about 3000 s (the last was 3076 s with lam 2^-10), call 2 about 3000 s; floor_stop fires after call 2 (2.1e-26 -> 2.1e-26); then the LU refresh about 3000 s. The pass 2 row at about 12000 s (9000-16000) after the start; limit 2x = 24000 s.
- Row |F| 2.1e-26 (2.0-2.2e-26, 85%) which is below 1e-25: accepted at the node-0 floor; stall above 1e-25 (5%). Pass 2 reaches 1e-28: 5%.
- Delta 2.610334178842134 + 7.91e-17 (unchanged to 1e-18); Delta(512) - Delta(384) = -1.70e-15.
- Peak RSS 6 GB (5-8), limit 12 GB; steps 1133 (1100-1170).
