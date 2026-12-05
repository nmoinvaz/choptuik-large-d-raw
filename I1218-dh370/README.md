# I1218-dh370: why the direct rows at D 250-259.9 misfit the 1/D series (the reader's float64 D, not the rows)

Machine: dh370 (dh370-fedora, i7-8700, 6 cores / 12 threads, Fedora 45). Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1218 (order from t5, 2026-12-05). Code: `hp/delta_rows.py` and the
exact-decimal reader of `hp/delta_end.py` on `wip/i1218-rows` d9eefc15 (254bd048 reader, d9eefc15 audit; from
`wip/i1205-delta-end` fd9d2c5c). Data pinned at main 0ba3e99b, `hp/data/delta_all.csv` blob
`90aeee3b71a52b64724783c2dee923ff2906d3ea`. Run records read from this repository at origin/main 420114bab. Interpreter:
python-flint 0.9.0, numpy, scipy 1.18.1 (`~/Source/venv-1169`), 384 bits. Every command is run from `hp/` of the
checkout, as `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 10 python delta_rows.py <sub> ...`; one process each.

Result: the fit that misfits reads each row's D as float64(D string). Δ is the value at the exact decimal of the
string, so the abscissa is off by up to half an ulp, and Δ's slope turns that into 23 to 1.1e4 err at D 253-265. Reading
the decimal exactly, the 37 direct rows pass with no row removed. Reading F is the float64 reader, reading S is the
exact decimal.

| file | what | command |
|---|---|---|
| `criteria.md` | hypotheses, definitions, steps, pass rules, planted check; amendments A1, A2, A3 (all before any fit of the real rows' y) | by hand |
| `plants/plants_1-20.{log,json}` | the planted check under A3, seeds 1-20, PASS (14.5 s) | `delta_rows.py plants --seeds 1-20` |
| `plants/plants_1-20_A1_FAIL.*`, `plants/plants_1-20_A2_FAIL.*` | the runs under A1 (P4 shift rules) and A2 (P5 abscissa 0 of 20) that failed; kept | same, at the earlier code |
| `ident/ident.log` | each CSV row against its run record: D string, Δ, err_sum (2 significant digits); 0 mismatches | `delta_rows.py ident` |
| `ident/ident_mutate_digit.log` | control: D 263 given as 263.0000000000001; 1 mismatch, names D 263 | `delta_rows.py ident --mutate digit` |
| `fits/fits.{log,json}` | steps 1a-1d, readings F and S, verdict table (15.8 s) | `delta_rows.py fits` |
| `records/records.{log,json}` | step 2: M, kf, k*, err_sum's parts, F at the last step, 11 rows | `delta_rows.py records` |
| `pair/pair.log` | step 3: 259.899 against 259.903 through the fit's local slope; F fails (z 368), S passes | `delta_rows.py pair` |
| `pair/pair_mutate_d.log` | control: a shifted pair; both readings fail | `delta_rows.py pair --mutate d` |
| `sens_unpatched/`, `sens_patch/` | #1205's `sens` (set A, no rows dropped) with the float64 reader and with the exact reader (4 s each) | `delta_end.py sens --set A --drop 0 --out <folder>` |

Planted amendments (the failed logs are kept, no threshold was changed):
- A1: P1's noisy row moved from D 622 (leverage 1-h 5.6e-6 at K 19, untestable by leave-one-out) to D 4628; M2 matched
  by |D-300| < 1e-9. The P4 shift rules then failed, because the base fit's prediction sd at the rows below 267 is 5
  to 8.4e6 err.
- A2: the verdict statistic moves to the 1a leave-one-out z; P4 is a null calibration only. P5 abscissa then named 0 of
  20, because in reading F the biased rows contaminate the one-shot z of their clean neighbours.
- A3: "abscissa" is defined through the sequential 1a deletion of reading F. P1-P5, M1, M2 pass (19 or 20 of 20).

Discrepancy with the issue: its seven rows are not the misfit set. D 250 and D 259 do not misfit (D 250's 1-h is 2.8e-9,
so no leave-one-out can test it; D 259 is an exact double), and D 259.903 and D 265.08 do. The list came from #1205's z,
which carried no prediction variance. The rows F removes: 253.07, 255.06, 256.57, 258.07, 259.899, 259.903, 265.08.

Times: all runs under 20 s, one process, at load 12-16 from other jobs.
