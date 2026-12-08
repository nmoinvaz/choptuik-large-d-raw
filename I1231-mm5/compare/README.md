# I1231-mm5/compare: lifted Delta against hp/data/delta_all.csv, every converged lift on all four machines

Machine: mm5 (Mac mini M5 Pro), desk work only. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1231

Criteria first: [criteria.md](criteria.md) (raw 4844f0f6e, amended once before the grader ran, 594c4de3d).
Graded 2026-12-08 20:38 UTC, from raw origin/main 594c4de3d and the table at choptuik-large-d b160eb04.

## Answer

No row is WATCH or BAD. Step 3 is not stopped.

| class | rows | OK | WATCH | BAD |
|---|---|---|---|---|
| ordinary (one per D, its top converged M) | 30 | 30 | 0 | 0 |
| floor-stalled (dh370 D 3.08125 and 3.0875 at M 384, D 3.1 at M 512; |F| 1.2e-28 to 2.1e-28) | 3 | 3 | 0 | 0 |
| provisional (pass 1 only: dh170 D 3.125 at M 384) | 1 | 1 | 0 | 0 |

- r = |Delta_lift - Delta_table| / err_table runs from 5.0e-6 (D 3.68) to 0.53 (D 3.72), median 0.0036.
  The table's err is the change from the next lower M (`dM`). It overstates the error of the table value by a median
  factor of 280. The six M 80 rows (D 3.72 to 3.8, err 1.3e-9 from neighbours) have r 0.028 to 0.53 and hold four of
  the five largest r; the fifth is D 3.2 (0.051), a one-step ladder.
- Prediction in criteria.md (every ordinary row OK; the M 80 rows and the one-step ladders the likeliest to fail): hit.
  Of the ten one-step ladders, D 3.2 (0.051) and D 3.175 (0.0165) are the largest r; the other eight are below 0.01.
- Ten ordinary rows are one step above the table M (D 3.0475, 3.05, 3.06875, 3.075, 3.1, 3.11875, 3.125, 3.175, 3.2,
  3.6). Their `err_new` is the change from the table value, so no lift-to-lift change checks them. D 3.1 has one
  (M 384 to the floor-stalled M 512: 3.8e-18).
- No ladder ended by the 1e-25 rule. The smallest last change is 2.0e-21 (D 3.65, M 192 to 256).
- All 30 D keep the old value inside its err, so the issue's acceptance holds (each new value lies within the table's
  err of the old one).

`err_new` is |Delta(M_top) - Delta(M next lower)| of the same ladder, the issue's estimator, not a bound.
The verdict's `err_table` is an estimator too (kind `dM`).

## Controls and the independent check

| check | result |
|---|---|
| C1 table Delta moved 10 x err away | 30 of 30 BAD |
| C2 table Delta := lifted value | 30 of 30 OK |
| C3a err x 1e-9 | 30 of 30 BAD |
| C3b err x 1e9 | 30 of 30 OK |
| C4 floor rows counted in the totals | totals change (33 OK against 30) |
| `--mutate=err1e9`, `--mutate=nofloor` | grader exits 1, C3a and C4 fire |
| `check_independent.py` (exact Fractions, own row choice; shares only the data files) | 30 of 30 agree to 1e-3 |
| `check_independent.py --mutate=droplo` (drops Delta_lo) | 13 of 30 disagree |

The table's own `Delta` string equals `Delta_q0 + Delta_q1` to 1e-30 for all 41 rows below D 4, which confirms hi + lo.

## Per D

`abs diff` and `r` are against the table row. `class`: lift = top converged M, floor and provisional are not counted.
A `failed` note is the lane's own log line for the next M. D 3.7 is in no list (its err is 3.2e-21).

| D | machine | table M | table err | top M | abs diff | r | verdict | err_new | err/err_new | class |
|---|---|---|---|---|---|---|---|---|---|---|
| 3.04315 | mm5 | 384 | 1.0e-10 | - | - | - | - | - | - | none; M 512 failed rc 142 after 143999 s |
| 3.04335 | mm5 | 384 | 9.6e-11 | - | - | - | - | - | - | none; M 512 failed rc 142 after 143999 s |
| 3.04355 | mm5 | 384 | 9.2e-11 | - | - | - | - | - | - | none |
| 3.04375 | mm5 | 384 | 8.8e-11 | - | - | - | - | - | - | none |
| 3.044375 | mm5 | 384 | 7.7e-11 | - | - | - | - | - | - | none |
| 3.045 | mm5 | 384 | 6.7e-11 | - | - | - | - | - | - | none |
| 3.0475 | macm3 | 384 | 3.8e-11 | 512 | 3.212e-13 | 0.00845 | OK | 3.212e-13 | 118 | lift |
| 3.05 | mm5 | 384 | 2.1e-11 | 512 | 1.904e-13 | 0.00907 | OK | 1.904e-13 | 110 | lift |
| 3.05625 | mm5 | 320 | 4.1e-10 | - | - | - | - | - | - | none |
| 3.0625 | mm5 | 320 | 2.0e-10 | - | - | - | - | - | - | none |
| 3.06875 | dh370 | 320 | 1.0e-10 | 384 | 2.699e-13 | 0.00270 | OK | 2.699e-13 | 370 | lift; M 384 failed rc 1 after 28000 s |
| 3.075 | dh370 | 320 | 5.0e-11 | 384 | 1.427e-13 | 0.00285 | OK | 1.427e-13 | 350 | lift |
| 3.08125 | dh370 | 320 | 2.1e-11 | 384 | 7.147e-14 | 0.00340 | OK | 7.147e-14 | 294 | floor; M 384 failed rc 1 after 72409 s |
| 3.0875 | dh370 | 320 | 7.0e-12 | 384 | 2.675e-14 | 0.00382 | OK | 2.675e-14 | 262 | floor; M 384 failed rc 1 after 69622 s |
| 3.1 | dh370 | 320 | 7.2e-13 | 384 | 1.391e-15 | 0.00193 | OK | 1.391e-15 | 518 | lift; M 512 failed rc 1 after 85731 s |
| 3.1 | dh370 | 320 | 7.2e-13 | 512 | 1.395e-15 | 0.00194 | OK | 3.782e-18 | 1.90e+5 | floor; M 512 failed rc 1 after 85731 s |
| 3.1125 | macm3 | 256 | 3.8e-10 | 384 | 4.508e-13 | 0.00119 | OK | 5.505e-16 | 6.90e+5 | lift |
| 3.11875 | macm3 | 256 | 2.8e-10 | 320 | 3.169e-13 | 0.00113 | OK | 3.169e-13 | 883 | lift; M 320 failed rc 1 after 6596 s |
| 3.125 | dh170 | 256 | 1.9e-10 | 320 | 1.731e-13 | 0.000911 | OK | 1.731e-13 | 1.10e+3 | lift; M 384 failed rc 142 after 86401 s |
| 3.125 | dh170 | 256 | 1.9e-10 | 384 | 1.732e-13 | 0.000912 | OK | 1.584e-16 | 1.20e+6 | provisional; M 384 failed rc 142 after 86401 s |
| 3.15 | dh170 | 256 | 9.3e-12 | 384 | 4.554e-15 | 0.000490 | OK | 6.176e-18 | 1.51e+6 | lift |
| 3.175 | dh170 | 192 | 3.3e-10 | 256 | 5.430e-12 | 0.0165 | OK | 5.430e-12 | 60.8 | lift; M 320 failed rc 1 after 16198 s |
| 3.2 | dh170 | 192 | 2.4e-11 | 256 | 1.222e-12 | 0.0509 | OK | 1.222e-12 | 19.6 | lift; M 320 failed rc 1 after 57252 s |
| 3.25 | dh170 | 192 | 1.4e-11 | 320 | 1.241e-13 | 0.00887 | OK | 1.573e-18 | 8.90e+6 | lift |
| 3.3 | dh170 | 160 | 1.9e-10 | 320 | 7.233e-13 | 0.00381 | OK | 1.348e-20 | 1.41e+10 | lift |
| 3.35 | dh170 | 160 | 7.3e-11 | 256 | 2.501e-13 | 0.00343 | OK | 7.943e-16 | 9.19e+4 | lift |
| 3.4 | macm3 | 160 | 3.5e-12 | 256 | 2.725e-14 | 0.00779 | OK | 1.587e-16 | 2.21e+4 | lift |
| 3.425 | macm3 | 160 | 6.8e-12 | 256 | 2.872e-14 | 0.00422 | OK | 5.894e-17 | 1.15e+5 | lift |
| 3.45 | macm3 | 160 | 6.2e-12 | 256 | 9.277e-15 | 0.00150 | OK | 1.299e-18 | 4.77e+6 | lift |
| 3.475 | macm3 | 160 | 2.9e-12 | 256 | 5.565e-16 | 0.000192 | OK | 4.002e-18 | 7.25e+5 | lift |
| 3.5 | macm3 | 160 | 6.4e-13 | 256 | 6.106e-16 | 0.000954 | OK | 4.227e-18 | 1.51e+5 | lift |
| 3.55 | macm3 | 160 | 1.6e-13 | 256 | 5.422e-16 | 0.00339 | OK | 3.543e-20 | 4.52e+6 | lift |
| 3.6 | macm3 | 128 | 2.1e-11 | 160 | 1.580e-13 | 0.00753 | OK | 1.580e-13 | 133 | lift; M 192 failed rc 1 after 857 s |
| 3.65 | macm3 | 128 | 4.6e-11 | 256 | 1.147e-14 | 0.000249 | OK | 1.997e-21 | 2.30e+10 | lift |
| 3.68 | macm3 | 128 | 4.4e-11 | 256 | 2.193e-16 | 0.00000499 | OK | 3.869e-21 | 1.14e+10 | lift |
| 3.69 | macm3 | 128 | 3.9e-11 | 256 | 1.532e-15 | 0.0000393 | OK | 3.982e-21 | 9.79e+9 | lift |
| 3.72 | macm3 | 80 | 1.3e-09 | 160 | 6.925e-10 | 0.533 | OK | 5.476e-15 | 2.37e+5 | lift; M 192 failed rc 1 after 2850 s |
| 3.74 | macm3 | 80 | 1.3e-09 | 160 | 3.221e-10 | 0.248 | OK | 5.300e-15 | 2.45e+5 | lift; M 192 failed rc 1 after 3235 s |
| 3.75 | macm3 | 80 | 1.3e-09 | 160 | 2.050e-10 | 0.158 | OK | 4.575e-15 | 2.84e+5 | lift; M 192 failed rc 1 after 3024 s |
| 3.76 | macm3 | 80 | 1.3e-09 | 160 | 1.248e-10 | 0.0960 | OK | 3.668e-15 | 3.54e+5 | lift; M 192 failed rc 1 after 2988 s |
| 3.78 | macm3 | 80 | 1.3e-09 | 160 | 4.673e-11 | 0.0359 | OK | 1.889e-15 | 6.88e+5 | lift; M 192 failed rc 1 after 3037 s |
| 3.8 | macm3 | 80 | 1.3e-09 | 160 | 3.643e-11 | 0.0280 | OK | 6.714e-16 | 1.94e+6 | lift; M 192 failed rc 1 after 2929 s |

D without a graded value (8 of the 40 listed, all mm5, none yet converged to a final pass 2):

| D | state at 2026-12-08 20:38 UTC |
|---|---|
| 3.04315, 3.04335 | M 512 killed by the 144000 s cap (rc 142) before pass 1 converged |
| 3.04355, 3.04375, 3.044375 | still running (call 2 of pass 2; D 3.04355 has a pass-1 record in the live folder only) |
| 3.045, 3.05625, 3.0625 | never started: the 46 h start deadline (12-08 17:15 UTC) passed while the three lanes were busy |

Records not used: D 3.175 and 3.2 at M 320, D 3.6 at M 192, D 3.72 to 3.8 at M 192 did not converge (|F| 2.4e-8 down to
2.2e-12, 14 Newton calls at most). They are in compare.csv with class `unconverged`. dh170 D 3.125 M 384 converged in
pass 1 (28138 s), then pass 2 hit the 24 h cap (rc 142); its value is the provisional row.

## Notes and discrepancies

- The first run of the grader stopped at its own input check (rc 3): it read each stored double as its shortest decimal
  (`Decimal(repr(x))`), which differs from the double by up to 1e-16 and failed the table's hi + lo check. Fixed to
  `Decimal(float)`, exact, before any row was graded. Criteria C3 was replaced before the grader ran (it could not fire
  if every row is OK); both changes are in the folder's git history.
- The three lifts running here (D 3.04355, 3.04375, 3.044375) will end with FileNotFoundError after they converge
  (t5's note on 191bf1139). Their records are not here. Rerun `run_compare.sh` after they end.
- Pass 1 against pass 2 of the same (D, M) differs by 0 to 1.7e-19 over 57 pairs (column `pass1_minus_pass2`); the
  largest is D 3.78 at M 160 (against a change from the table of 4.7e-11), the next 3.8e-21. D 3.1 at M 512, the
  floor row, is 7.6e-24.

## Files

| file | what |
|---|---|
| criteria.md | written before the grader ran |
| compare_lifts.py | the grader, with the controls and `--mutate=err1e9|nofloor` |
| check_independent.py | the second implementation |
| run_compare.sh | runs all of it; `run_compare.txt` has the return codes |
| compare.csv | one row per (D, M): table row, each lifted M, class, change from the previous M, verdict on the top row |
| summary.md | the per-D table above |
| grader.txt, grader_mutate_*.txt, indep.txt, indep_mutate_droplo.txt | outputs |

Reproduce, from this folder, with a raw clone that has the history:

```
git -C ~/Source/choptuik-large-d show b160eb04:hp/data/delta_all.csv > /tmp/delta_all.csv
bash run_compare.sh ~/Source/raw-i1177-pub 594c4de3d /tmp/delta_all.csv .
```
