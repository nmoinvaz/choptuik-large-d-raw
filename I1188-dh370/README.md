# I1188-dh370: value_mp check1 on a float64 row, its controls (shift, conv, no row), and the raw guard of four writers

Machine: dh370-fedora (Fedora 45, i7-8700, 6 cores / 12 threads, 31 GB), `~/Source/venv-1169`: Python 3.14.10, mpmath 1.3.0 (python backend, no gmpy2), numpy 2.5.4. Every run at `nice -n 10`, one process each.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1188

Branch `wip/i1188` on main `6abfc6c5`, head `64f58c58`: `256450ed` check1 skips `fu = mp` rows and prints the cache line; `5b15e388` check1 fails when it selects no row; `5c5fc5f5` the raw guard in `argcount.py`, `value_mp.py batch`, `zero_mp.py` and `start_path.py`; `64f58c58` `check1 --mutate=shift`. Run 2026-12-05.

The cache is `I1021-macm3/fu022mp/m3/points_M3_r0.17.jsonl` of this raw-data repository (3605 lines, 30 of them `fu = mp`, git blob 3a12c8143381b64a57303fc2a8d03de50c47bfb2); it is not copied. The row checked is its line 65: A 2.5123456, wf 1.20654321, float64 sigma 3.893e-6, |R|/sigma 3.72e8. The selection of `6abfc6c5` took line 3446 (`fu = mp`, |R|/sigma 2.79e20).

| Folder | What it holds |
|---|---|
| `check1/` | item 1: `value_mp.py check1 CACHE --n=1` at `256450ed`: `check1.log` (PASS: 824.0 s, \|R_mp - R_f64\| 1.824e-6 against sigma 3.893e-6, \|v_mp - v_f64\| 2.2e-16, sigma_mp 1.7e-24; exit 0), `start.txt` (07:12:43 UTC). Predicted 72 min (range 50-88, from the Mac's 26+16 calls at 82 and 116 s per call); it took 13.7 min because the float64 v is already at the solution: 7 residual calls at 34 digits and 2 at 42 (`head_twin/check1.err`), not 30 and 16 |
| `head_twin/` | the same run at the head `64f58c58`, `VALUE_MP_PROGRESS=1`: PASS, 826.0 s, the same printed values; 9 calls |
| `control_shift/` | item 2: `check1 --n=1 --mutate=shift` at `64f58c58`, same start as the twin (07:27:19): FAIL, 838.0 s, \|R_mp - R_f64\| 3.956e-5 = 10.2 sigma (the stored R moved by 10 sigma), exit 1 |
| `control_conv/` | `check1 --n=1 --mutate=conv` at `256450ed` (07:16:18): FAIL, 1685.7 s (28 min), \|R_mp - R_f64\| 5.7e10, \|v_mp - v_f64\| 7.4e-2: the solve ends at the root of the mutated equations (17 calls at 34 digits, 4 at 42, `check1_conv.err`) |
| `control_norow/` | check1 on `points_mp_only.jsonl` (the 30 `fu = mp` rows): `256450ed` prints "check 1: PASS" with no row tested (exit 0), `5c5fc5f5` prints that no float64 row qualifies and FAIL (exit 1), 0.06 s; `selection.py` and `selection.log` give the old and the fixed selection on the full cache |
| `guards/` | item 3: `refuse.sh TREE CACHE SCRATCH` and its log `refuse.log`: each of the four writers refused once (exit 1) for an output outside a raw task folder, let through with `--allow_unraw` (exit 124 = timeout while working, 0 for `batch`) and in a planted raw checkout, and `batch` refused at the planted checkout's root; `start_path_numba.log` the pass-through of `start_path.py` (needs numba: `venv-i1080-numba`, not `venv-1169`, which stops at `import hier_nb` after the guard), `argcount_selftest*.log`, `zero_mp_selftest.log`, `raw_out_selftest.log` the existing selftests |
| `cn/` | `check_numbers.py` (2489 of 2489) and its `--selftest` (2489 of 2489 reject a unit shift, 15 of 15 mutations rejected) at `5c5fc5f5`; `cn/head/` at `64f58c58` |
| `timing/` | `probe1.py` and the single residual call at line 65: 81.9 s (34 digits, order 40), 115.7 s (42, 50); 39.9 s (20, 20), 55.5 s (24, 24), 33.8 s (18, 14), 60.7 s (28, 30): no setting makes one check1 solve cheap |
