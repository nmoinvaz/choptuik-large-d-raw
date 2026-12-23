# I1326-sprite-m7rates: the second echoing zero's three growth rates at M = 7, in multiprecision

Machine: Fly sprite choptuik-sprite2, x86-64 Linux, 8 cores (at most 4 processes under `nice -n 12`).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326
Code: `solver/inner_pert/growth_mp.py` (`check 7`, `root 7`, `det 7`), 192 bits, Taylor order 120, xi1 0.2.

- roots/: the check, the forecast and the two roots at the zero of radius 0.10 (zero7.json, from raw I1326-sprite-m7).
- other_zero/: det S at each root and at the root + 1e-4 from the zero of radius 0.09 (its last iterate).
- dA_control/: the same two determinants of the real root with A alone moved by 6.5e-14.
- z2m7_root_*.json: the `--out` files that `growth_mp.py rows` turned into rows of data/growth_count.csv.
