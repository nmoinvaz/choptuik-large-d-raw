# fail_tails on the six M 192 checkpoints at ks 400, expectation written 2026-12-10 12:39 UTC before the run (t5's order 12:39 UTC)
Inputs: ~/Source/choptuik-i1153m3/hp/data/lowD_states/lift1231_p1_D<D>_M192_ckpt.npz, D 3.72 3.74 3.75 3.76 3.78 3.8, as saved by the stopped lifts (ks 400, 2 accepted damped calls past the ks 250 checkpoints).
The tool: hp/i1231/fail_tails.py of ~/Source/choptuik-i1231m3c (a4abee4bb), venv-macm3-i1153b, --threads=6, one process each, 900 s alarm.
At ks 250 all six read horizon (block 13, the last; tail_h 1.5e-11 to 8.3e-11, ratio_h 0.888 to 0.906). The terms fall by ratio_h per order, so at ks 400 tail_h should be
tail_h(250) x ratio_h^150 = 1e-18 to 1e-20.
- Max |F| stays 5e-12 to 3e-11 (the calls cut it 1.0-2x), so tail_h is below 0.1 max|F| by seven or more decades: reading "other", not horizon, not centre: 85% for each point (all six: 70%).
- tail_h: 1e-17 to 1e-21 (ratio_h unchanged within 0.02). tail_c: below 1e-22.
- Block holding max |F|: not block 13 (the last), 85%. I do not predict which block; the f64 step's own rounding is spread over the blocks.
- Wall per point: seconds (the M 160 reads took 20-60 s at six threads). Prediction 30 s each, 15 min limit.
Consequence by t5's rule: none of the six reading horizon or centre -> rerun D 3.72 alone with --jac=f64hg.
