# I1169-dh170/resample: the exact resample_z, its check against planted truth, and the ref table with it

Machine: dh170 (Linux x86-64). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1169 (t5's order of 4 Dec 2026,
the resample task). Code: branch `hp/resample-exact` of nmoinvaz/choptuik-large-d (`hp/python/hpkernel/driver.py`,
`hp/highm_check.py`, `hp/resample_check.py`).

The ref table covers eight M: `8,16,32,48,64,80,96,128`. The seven old ones are those of `highm_check.py ref`'s default
and of the stored Mac (`T81/ref_main.json`) and Windows (`T45-win/scratch/t45/diag/ref_new.json`) files; M 32 is the
eighth and has no old file (t5, 4 Dec 2026).

| file | what |
|---|---|
| BAR.md | the bar, written before the check was first run, with one amendment (also before) |
| resample_check.py | the check, as run (copy of the branch's `hp/resample_check.py`) |
| check_exact.log, check_exact.json | the full check of the exact path: planted P1a/P1b, generic P2, the stored states, determinism |
| mutate_{table,weight,topk,parity}.log | the four mutation controls on P1a (each must fail, exit 1) |
| control_numpy_p1.log | numpy's path under the same bar (expected to fail) |
| ref_resample_exact.json, .log | `highm_check.py ref --Ms=8,16,32,48,64,80,96,128 --save=` with the exact resample |
| ref_resample_numpy.json, .log | the same with `--resample=numpy` (the control) |
| ref_compare_exact.log | `ref --Ms=8,16,32,48 --compare=ref_resample_exact.json` with the exact resample: PASS, 96 of 96 bit-identical, exit 0 |
| ref_compare_control_numpy.log | the same with `--resample=numpy` (the control): FAIL, 72 of 96 differ (24 at each of M 8, 16, 32; M 48 equal), exit 1 |
| compare_tables.py, compare_tables.txt | equal hashes per M between the exact file, the numpy control, the stored Mac and Windows files, and between the jets files (`python3 -I compare_tables.py <raw clone root>`, exit 0 when the expected pattern holds) |
| jets_resample_exact.json, _inputs.npz, .log | `highm_check.py jets --Ms=32,48,64 --save=` on this machine's own plans and inputs, with the exact resample (M 32's input is the exact resample) |
| jets_compare_md680_exact.log | the exact driver against `../jets_md680/jets_md680.json` (stored plans and inputs): PASS, 28 of 28, exit 0; the M 32 input line reads DIFFERENT, which is the point of this task and does not enter the hashes |
| jets_compare_resample_exact.log | the exact driver against `jets_resample_exact.json` (the file made above, a reproducibility run): PASS, 28 of 28, exit 0 |
| lu_resample_exact.json, .log | `highm_check.py lu --threads=4 --inputs=jets_resample_exact.json --save=` at M 32 and 48 on the exact inputs (M 32 input sha 45a3907043cbce9e, plan 59c72ee221b7616b; M 48 input 3ea9b762941f6ae2, plan 74a6203d3b5b1d6c), 31 hashes; against `../lu/lu_md680.json`: M 48 11 of 11 equal, M 32 0 of 20 equal |

After the review of PR #1179 the driver gained a `ValueError` for an unknown `method` and `resample_check.py` three fixes (the bound case now judges the last field block, the determinism case clears the kernel cache before its patched call, unknown `--method` and `--only` values exit 1). The exact path is unchanged. Refreshed with the driver at sha256 0f21c336852e: `resample_check.py`, `check_exact.{log,json}`, `check_bound.log` (31728 entries judged, was 31176), `control_bound_bits60.log` (17875 of 31728 not fixed), `control_numpy_p1.log`, `ref_compare_exact.log` (PASS, 96 of 96) and `ref_compare_control_numpy.log` (FAIL, 72 of 96). The other files (`ref_resample_{exact,numpy}`, `jets_*`, `lu_*`, `mutate_*`, `control_numpy_p2_stored`) were made with the driver at 1fa735394478, whose exact path is the same code, and are not repeated.

The ref table's wall times, exact against numpy, in s: M 8 0 / 0, 16 2 / 2, 32 11 / 10, 48 13 / 13, 64 34 / 32, 80 68 / 65, 96 336 / 322, 128 615 / 623.
The exact resample itself takes 0.00 to 0.09 s per M (`check_exact.log`, the stored states), so it is not a cost next to a ref run.
