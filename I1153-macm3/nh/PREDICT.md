# Predictions (t5, 2026-12-10 08:23 UTC), written before the runs

Step 1: D 3.020 from in/mqfr_D3.0200_M320.npz (|F| 6.1e-28). node_half.py (N1-N3 must pass), the control --mutate shift (must exit 1),
then pilot.py on the new state (tol 1e-28, accept 1e-20, floor_cut 10, it_max 8). Step 2: D 3.018 from in/m318b_D3.0180_M320.npz, the same
without the control.

- node_half: N1-N3 pass; the block ending at x0 is 1e-18 to 3e-17 at 3.020 and 1e-13 to 1e-12 at 3.018.
- the solves: start |F| is that block; |F| below 1e-20 within 3 calls; |Delta(nh) - Delta(stored)| below 1e-18 at 3.020 (the null control:
  the extra node alone does not move Delta where the tail is negligible) and 1e-16 to 1e-14 at 3.018.
- Stop rule: the first Newton call is timed; one call over 3 h stops the run, and it is reported.
- Report each D's Delta as a decimal string next to the stored one, with the calls' |F|.
