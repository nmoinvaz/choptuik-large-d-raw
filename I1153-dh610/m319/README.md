# I1153-dh610/m319: D 3.019 at M 320 from the parabola through 3.020, 3.022, 3.024

Machine dh610 (Fedora, 10 threads, 6 used). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153. t5's order of 2026-12-09 after the trend.
Predictions: `../m318/loo/desk_loo.md` (step 2, written before the build). Cap 3 h. `run_m319.sh`: the two build controls (sign, zero: each must exit 1),
then `march_rn.py` with D 3.019, tag m319, Z1 `march/mqfr_D3.0200_M320.npz`, Z2 `mq_D3.0220_M320.npz`, Z3 `mq_D3.0240_M320.npz`.
Code: `~/Source/choptuik-1153-renode` branch `wip/i1153-renode` (rev in `kernel.txt`).
