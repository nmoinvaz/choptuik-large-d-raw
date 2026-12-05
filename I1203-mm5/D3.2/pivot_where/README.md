# I1203-mm5/D3.2/pivot_where: the D 3.1 pivot-location check at D 3.2, M′ 96, λ 4.0061, with the three predictions scored

Machine: mm5. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1203. Script `../../followon/pivot_where.py` (`pivot_where_as_run.py` here, md5 54ecd23ced0fe3dfd39797a22804b427, the same file).
Run 2026-12-05 20:46:28 to 20:58:49 UTC, 3 threads, `pivot_where.log`, `pivot_where.json`. Code origin/main 0ba3e99b, `~/venv-i1157`.
The point: at D 3.1 the extremes of D_out and D_m coincide (shared columns); at D 3.3 and 3.2 they differed in scan A. This run asks where they sit where they differ.

## Result

| | D_out | D_m |
|---|---|---|
| matrix | 6912 × 6912 (M 96, K 17, match node 5 at x 0.02) | same layout |
| first differing column P | 2112 | |
| smallest \|u_kk\| | 4.0305e-04 at k 0 (row 95) | the same |
| largest \|u_kk\| | 1473.1 at k 2112 (row 2313), own | 40.68 at k 3167 (row 2958), own |
| shared columns k < 2112: min, max, sum ln | 4.0305e-04, 16.09 (k 1750), −359.171 | identical |
| own columns (4800): min, max, ratio | 0.5398 (k 2263), 1473.1, 3.66e-04 | 0.8560 (k 6720), 40.68, 2.10e-02 |
| own columns, sum ln | 2164.791 | 856.446 |
| ln\|det\| (kernel) | 1805.619412 | 497.274587 |
| gate ratio (smallest over largest) | 2.74e-07 | 9.91e-06 |

ln|D_out| − ln|D_m| = 1308.3448, all from the own columns (the 2112 shared pivots agree bit for bit, largest difference 0.0). Kernel reruns reproduce the stored scan A rows bit for bit; float64 LU and kernel agree.

## Predictions (`predict.txt`, `predict_controls.txt`)

Written before the run (recorded in raw 9ba510d00): P = 2112 at match node 5, the smallest pivot at k 0 inside the prefix, D_out's largest pivot outside it. All three hold (`../../followon/pivot_predict.py`).
Controls, each a FAIL line with rc 1: P 2496, pmin in own columns, pmax_out in shared columns, two intervals the data miss, and the same predictions scored on the D 3.1 JSON (P and pmax_out fail there, as they should).

## Reading

- The first run (`pivot_where.json`, `pivot_where.log`, as-run script `pivot_where_as_run.py`) exits 1: its `extremes` check asserted the D 3.1 outcome (same columns, inside the prefix), and at D 3.2 D_out's largest pivot is in an own column (k 2112 = P) and D_m's is at k 3167.
  That FAIL was the contrast the run was for, not a defect of either matrix, but an rc of 1 must mean a check failed. t5 asked for the expected outcome as an argument; see the next section.
- D_out's largest pivot is at the same position (k 2112, row 2313) at D 3.1 and D 3.2, where it is 3073.55 in both matrices at D 3.1 (column 2112 is shared at match node 6) and 1473.1 in D_out only at D 3.2 (column 2112 is the first own column at node 5).
  D_m's column 2112 at D 3.2 has no such pivot. This is consistent with the layout P = (m + 0.5) · 4M; I have not derived it.
- Gate figures: D_out's ratio 2.74e-07 is set by its own columns (own ratio 3.66e-04, the smallest pivot lies in the shared k 0 column). Own-column ratios from here: D 3.2 D_out 3.66e-04, D_m 2.10e-02.
- One λ and one M′. The kernel returns no pivot positions; the positions are the float64 LU's.

## Rerun with `--expect=own` (rc 0 when nothing failed)

`pivot_where.py` now takes `--expect=shared|own` (required for a real run, stored in the JSON): `shared` asks for the same extreme columns in both matrices, inside the shared prefix (D 3.1); `own` asks for at least one extreme in an own column (D 3.2, from P = (m + 0.5) · 4M, as the D 3.2 predictions said).
Rerun 21:12:16 to 21:24 UTC, same inputs as the 20:46 run, 3 threads: `pivot_where_rerun.log` ends `pivot_where: PASS`, rc 0 (`pivot_where_rerun_as_run.py`, md5 7c81b008077bf164d2ca52c4f3bb07fa, the followon script).
`pivot_where_rerun.json` equals `pivot_where.json` in every field except the timings, `expect` (`own`) and `checks_failed` (empty; the first run's was the extremes check expecting `shared`): every pivot, extreme position, sum and kernel value is identical.
Controls (`selftest_expect/`, each a FAIL line, rc 1 and no traceback where it should fail): `--recheck` of the stored JSONs gives D 3.1 `shared` PASS, D 3.1 `own` FAIL, D 3.2 `shared` FAIL, D 3.2 `own` PASS (`recheck.txt`); `--selftest` passes unmutated and its five mutations (`plant`, `prefix`, `lu`, `stored`, `expect`) each FAIL.
The D 3.1 run's JSON is unchanged; its recheck under `--expect=shared` passes.
