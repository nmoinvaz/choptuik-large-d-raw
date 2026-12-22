# I1128-sprite: raw output of join2_mp.py, the two-series join at small M (#1128)

Machine: Fly sprite (x86-64 Linux, 8 cores), run for t5. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1128 (step 1 of the
route in notes/SLAVING_REVIEW.md section 8). Code: `solver/factored_s/join2_mp.py` and `join2_table.py` of branch wip/i1128-join.
The sprite has no credentials and no clone of the raw-data repository, so this folder is written beside it and t5 moves it
there as `I1128-sprite/`.

- `check_pass.log`, `check_mutate_<name>.log`, `check_mutate_<name>.rerun.log`, `exitcodes.txt`: `join2_mp.py --check` and its four
  mutations (the .rerun logs and exitcodes.txt are the second runs that recorded the exit codes).
- `M<M>_D1000.log/.json`: the A0-alone join at D 1000 (order 170, 420 bits), with perturbed starts; `_scan` adds Delta held at
  shifts; `_ks60/_ks100/_ks240` the order scan at M 3; `M8_D1000_b700` M 8 at 700 bits and order 200; `pilot/` the first runs (M 4).
- `M<M>_D300_*`: the control with the horizon band (a = 0, order 506), `_band_start` J at the stored state's low harmonics, and
  `_A0only_ks140` A0 alone at the same D. `M3_D1000_band_start` the band at D 1000 (order 1500).
- `*_stalled.log`, `M5_D300_band_lm.log`, `M5_D300_band_a0_ks506p.log`, `M8_D300_band_a0_ks506p.log`, `M3_D1000_band_a0_ks800.*`,
  `M5_D1000_band_a0_ks800.log`: runs stopped or not converged (the band's Newton from the truncated start; order 800 below the
  band's convergence at D 1000, tails 7.8e-17).
- `rerun_exitcodes.sh`: the script that wrote exitcodes.txt.
