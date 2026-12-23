# I1326-sprite-m5: the second echoing zero's growth rates at M = 5, in multiprecision (#1326)

Machine: Fly sprite, x86-64 Linux, 8 cores (at most 4 processes under `nice -n 10`), t5's task for #1326.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326
Code: choptuik-large-d branch `wip/i1326-modes5`, `solver/inner_pert/growth_mp.py` (python-flint 0.9.0, FLINT 3.6.0, acb
at 128 bits, Taylor order 100). Profile: `I1272-mac-mp/m5/zero.json` (A, w/w0, B3, C3, B5, C5 to 60 digits).

- meas/: `growth_mp.py smeas 5` at lam 0 and 1 (sizes, singular values, S against the double S) and its variants
  (x rounded to float64, start data rounded, 96 / 128 / 192 bits); `stage_table.txt` compares them.
- m5/: the pilot `check`, the roots, the counts (odd and even class, planted and coarse controls), the sensitivity runs.
- m3/: the M = 3 known-good roots at the second zero, in multiprecision, against the stored ones.
- forecast.md, queue1.sh, queue2.sh: the forecast written before the first M = 5 count and the job queues.
Files named `z2m5_*.json` are the `--out` files that `growth_mp.py rows` turned into rows of data/growth_count.csv.
