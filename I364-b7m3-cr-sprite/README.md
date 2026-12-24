# I364-b7m3-cr-sprite: point values of the label flow of B7(3) at complex p (second reader)

Machine: Fly sprite (x86-64 Linux, 8 cores), for the coordinator t5. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/364

Written by `solver/proof/b7_M3_complex_check.py` of the repository (branch wip/i364-b7m3-complex-review). Each file is one
`run --set=NAME --out=...` call: base.json (the centre, four forward differences of step 1e-6, four points of |delta_j| = 2e-9 and
two corners of the square |Re|, |Im| <= 2e-9), small.json (the same points scaled by 250: |delta_j| = 5e-7), big.json (by 1000:
2e-6). Per point: the 4 x 4 matrix I + R~ and its raw form V(I+R~)V^-1, ||R~||, ||(I+R~)^-1||, Sigma, mu_lo, mu_hi. Point values
(float64, DOP853 rtol 1e-12), not enclosures.

Files: `z1e4_base.json`, `z1e4_worst.json`: the same points with the label flow started at z1 = 1e-4 (`--z1=1e-4`; the true tail), `t6_*.json/.log`:
B7's `b7cx` at 2e-9, ln n = 102.5, u* chain, with and without `patch_complex()` (`t6.py`; needs the author's records of I364-b7m3-cx-sprite in a work
folder), `ctl_*.sh` and `*.log`: the control commands and their output (exit codes in the logs), `krawczyk_*.log`: the by-hand Krawczyk inequality of
`b7_M3_complex_check.py krawczyk`. The records the points are compared with are those of I364-b7m3-cx-sprite (`flow_cx_2e-9_0.00855.json`, `flow_cx_5e-7_0.00855.json`,
`seg_cx_2e-9_0.00855.json`).

`b7cx_fixed/` (Mac, python-flint 0.9.0): `b7_M3_complex.py b7cx` at 1.5e-9, 2e-9 and 5e-7 after the fix that widens the box in
the complex pass only, on the work folders of I364-b7m3-cx-sprite, `b7_M3.py b7` at kappa 1.0001 and 1.0028, and three controls.
