# I364-labelflow-sprite: ball enclosures of the exact label flow of Lemma J1 at M = 3 (j1_labelflow_M3.py)

Machine: Fly sprite (x86-64 Linux, 8 cores), headless run for t5. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/364
Code: `solver/proof/j1_labelflow_M3.py` on branch `wip/i364-labelflow3` (python-flint 0.9.0, FLINT 3.6.0); note: proof/J1_flow_M3.md section 6.

Files (every run: `--M=3 --z1=5.042898757493765e-4 --rY=0.03 --pp=256`, the stored double-precision kernels are
`../I364-j1flow-sprite/adj_M3_u<u*>.npz`, passed as `--compare=`):
- `lf_M3_u<u*>.json|log`: the flow at the point, u* = 0.0045, 0.0060, 0.0072, 0.0081, 0.00855 (`--ustar=<u*>`, `--trace=20`).
- `lf_M3_u0.00855_box<b>.json|log`: the same on the real box x +- b of the four parameters (`--box=<b>`), b = 1e-12 ... 1e-6.
- `lf_M3_u0.00855_rerun.*`, `lf_M3_u0.0045_rerun.*`: reruns with the final code; every number is the same bit for bit.
- `close_M3_cal1.*`, `close_M3_cal5.77.*`: Part 2, `j1_labelflow_M3.py close --M=3 --flows=<the five lf_M3_u*.json> --epsG=../I364-j1flow-sprite/epsG_M3.json --cal=<c>`.
- `close_M3_boxes_cal1.*`: Part 2 on the box flows (the sups of lemma L over the same box).
- `lf_M1_control.*`: M = 1, `--M=1 --ustar=0.00919681 --z1=0.0005 --rp=0.141 --box=1.2e-9,1.2e-9 --rY=0.2 --pp=640 --control=solver/proof/b5_labelflow_path_u0.00919681.json`.
- `lf_M1_compare.*`: M = 1 against the stored double kernels (z1 a grid point).
- `mut_<m>.log`, `mut_exit.txt`: the mutations (`--mutate=dropP|sign|pathout|sigma`, none) at `--ustar=0.0072 --z1=0.004524881427043898`.
- `tube_x<F>.*`: the same short path with `--tubefac=<F>` (0, 1, 1e6).
- `forecast.md`: the forecasts of the runs and their scores.
The first runs of u* >= 0.0072 (raw-frame ball product, blown up) are not kept; their symptom is in section 6 of J1_flow_M3.md.
