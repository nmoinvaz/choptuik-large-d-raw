# I1203-mm5/D3.075/pivot_where: where the extreme pivots of D_out's and D_m's mode matrices sit at D 3.075, M′ 96, λ 5.4206, with the five predictions scored

Machine: mm5. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1203. Requested by t5 as the next gate case: D_out's gate ratio is 1.35e-11 to 2.3e-11 in scan A (D_m 5.5e-06), the smallest of the grid above D 3.05.
Script `../../followon/pivot_where.py`, predictions scored with `../../followon/pivot_predict.py`.

## Predictions, written 2026-12-05 21:00 UTC before the run

Basis: D 3.1 and D 3.2 (`../../D3.1/pivot_where/`, `../../D3.2/pivot_where/`) and the scan A rows at D 3.075 (D_out and D_m have the same pmin 2.0953e-04 at λ 5.4206; D_out pmax 1.55e7, D_m pmax 38.1).
1. P = 2112 (match node 5, P = (m + 0.5) · 4M with M 96).
2. The smallest pivot of both matrices lies in the shared columns (k < P).
3. D_out's largest pivot lies in its own columns (k ≥ P).
4. D_out's smallest pivot over its own columns is in [0.3, 1.0] (D 3.1 0.455, D 3.2 0.540).
5. D_out's own-column ratio (item 4's pivot over its largest) is in [1e-8, 1e-7].
Command: `python3 -I ../../followon/pivot_predict.py pivot_where.json --P=2112 --pmin=shared --pmax_out=own --own_min_out=0.3:1.0 --own_ratio_out=1e-8:1e-7`.

## Result

Run 21:01:07 to 21:25:48 UTC, 3 threads, `pivot_where.log`, `pivot_where.json`, as-run script `pivot_where_as_run.py` (md5 54ecd23ced0fe3dfd39797a22804b427, the version before `--expect`). Code origin/main 0ba3e99b, `~/venv-i1157`.
Four of the five predictions hold and one misses (`predict_score.txt`, rc 1):

| prediction | found |
|---|---|
| 1. P = 2112 | holds: P = 2112 |
| 2. smallest pivot of both in the shared columns | holds: both at k 0 (row 95), 2.0957e-04 |
| 3. D_out's largest pivot in its own columns | holds: 1.5539e+07 at k 2112 (row 2313), the first own column |
| 4. D_out's smallest own-column pivot in [0.3, 1.0] | **misses**: 0.2332 at k 2708 (D 3.1 0.455, D 3.2 0.540) |
| 5. D_out's own-column ratio in [1e-8, 1e-7] | holds: 1.501e-08 |

The interval of item 4 came from two points (D 3.1, D 3.2) and 0.2332 lies 22% below its lower end. I did not widen it.

| | D_out | D_m |
|---|---|---|
| matrix | 7680 × 7680 (M 96, K 19, match node 5 at x 0.01) | same layout |
| first differing column P | 2112 | |
| smallest \|u_kk\| | 2.0957e-04 at k 0 (row 95) | the same |
| largest \|u_kk\| | 1.5539e+07 at k 2112 (row 2313), own | 38.10 at k 1746 (row 2015), shared |
| next largest | 5.7250e+06 (k 2113), 4.2051e+05 (k 2114) | 24.46 (k 1745), 23.30 (k 1743) |
| shared columns k < 2112: min, max, sum ln | 2.0957e-04, 38.10 (k 1746), −350.859 | identical |
| own columns (5568): min, max, own ratio | 0.2332 (k 2708), 1.5539e+07, 1.501e-08 | 0.9033 (k 7536), 21.62 (k 2996), 4.18e-02 |
| own columns, sum ln | 3368.192 | 983.761 |
| ln\|det\| (kernel, double-double LU) | 3017.332923 | 632.901267 |
| gate ratio, all columns | 1.349e-11 | 5.50e-06 |

ln|D_out| − ln|D_m| = 2384.4317, all from the own columns (the 2112 shared pivots agree bit for bit, largest difference 0.0; float64 LU and kernel agree; the kernel reruns reproduce the stored scan A rows bit for bit).
Own-column ratios from here: D 3.075 D_out 1.50e-08, D_m 4.18e-02. D_out's own ratio falls from 6.3e-04 (D 3.1) and 3.66e-04 (D 3.2) to 1.5e-08 here, because its largest pivot grows (3073.6, 1473.1, 1.55e7 at k 2112) while its own minimum stays between 0.23 and 0.54.

## Reading

- The old script's log ends `pivot_where: FAIL`: its `extremes` check expected the D 3.1 outcome (`shared`). The run's JSON has that line in `checks_failed`. `recheck.txt`: `--recheck --expect=own` passes (rc 0) and `--expect=shared` fails (rc 1), on the same JSON. I did not rerun the 24-minute job with the new script; the check reads only the stored extreme positions and P.
- The hypothesis of D 3.1's README (the large pivots at k 2112 and 2113 lie in the shared prefix at match node 6 and in the own columns at node 5) holds again: at D 3.075, node 5, D_out's two largest pivots (1.55e7, 5.7e6) are at k 2112, 2113, in D_out's own columns, and D_m's largest (38.1) is in the shared block.
  Three D now fit P = (m + 0.5) · 4M: 2496 (m 6), 2112 (m 5), 2112 (m 5). I have not derived it.
- D_m's gate figure 5.50e-06 is the shared block's: its smallest and largest pivots are both at k < P (D 3.2's D_m had its largest, 40.68, in an own column, k 3167). D_m's own ratio is 4.18e-02.
- D_out's gate figure 1.35e-11 is the smallest pivot (shared, k 0) over a largest pivot that sits in D_out's own first column. It is above the 1e-20 gate and about 4 orders below D 3.2's 2.74e-07. The fall comes from the growth of that one pivot, not from a smaller minimum.
- One λ (5.4206, the cubic's value, not the root) and one M′. The kernel returns no pivot positions; the positions are the float64 LU's.
- Controls (`predict_controls.txt`, each a FAIL line, rc 1): P 2496, pmin in own columns, pmax_out in shared columns, an own-ratio interval the data miss, and D 3.075's predictions scored on the D 3.1 JSON (P, pmax_out and the ratio fail there).

