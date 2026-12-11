# AC22-sprite1: Brownian alpha_max(D) to D 500 at 130, 210 and 300 bits, complex-D values, and the 1/D series' radius

Machine: Fly sprite choptuik-sprite1 (shared cores; at most 4 processes under `nice -n 10`), 2026-12-11 05:08 to
07:30 UTC. Task: agent-comms issue #22 (private tracker; its text is not reproduced here), run by a sprite agent and
merged by t5. Code: `solver/harmony/brownian/` of main at 45a1b35d plus the agent's changes (`sp_bvp2.py`'s `nl`
switch, `sweep_D.py`'s match and order arguments, `fit_dinf.py --data`, new `radius.py`, `sweep_circle.py`,
`check_alpha3.py`, `cmp_sweeps.py`). python-flint 0.9.0, mpmath 1.3.0.

- `sweep130/`, `sweep130c9/`, `sweep210/`, `sweep300/`: alpha_max(D) on the real axis (`sweep_D.jsonl` merged per
  folder): 44 values D 4 to 500 at 130 bits (match at sqrt(D), and at 0.9 sqrt(D) in `sweep130c9/`), 32 at 210 bits
  (D 5 to 300), 20 at 300 bits (D 5 to 28, N = 40).
- `acc1/`, `p3/`: alpha_max(3) at 130 and 210 bits (acc1 with the final code).
- `circ05/`, `circ05b/`: complex D = e^{i theta}/r at r = 0.05, theta to 67.5 degrees; `circ130/`: r = 0.1, which lies
  on the singularity and is not used in the final fits.
- `final/`: every analysis log, `controls_summary.log` (each control with its exit code) and `run_controls.sh`.
- `pilot_raw/`: the pilot's four files from `harmony-mac/brownian` (raw 18b193c1d), for the comparisons.
- `controls/`, `nl0/`, `c9/`, `p100/`, `p200/`, `p500/`, `dbg*.py`, `trunc_test.py`: the runs and scripts that found
  the fold of the inward start data at D 200 (fixed by `nl = 0`).
- `aside_failed_launch/`: logs of a failed launch, moved aside.

Status (t5's merge): the alpha_max values and the a1, a2 checks stand. The radius estimator passes its planted test
for a conjugate pair of branch points but fails it for a single branch point (reads 12 to 14% high against a 10%
criterion chosen while exploring), so the radius of the 1/D series is not established (notes/HARMONY.md).
- `final/controls_mac.log`: the same controls rerun by t5 on the Mac (MacBook Air M5) against these files, 2026-12-11 07:34 UTC; every exit code as on the sprite.
