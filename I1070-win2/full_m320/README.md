# I1070-win2/full_m320: gamma at D 3.125, M 320, on the lift1231 state

Machine win2 (Core Ultra 7 265K, 20 threads, 95.5 GB RAM). Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1070 (coordinator t5, m451). Written before the start (clock 2026-12-17 09:08:45 UTC). Partner run: `../full_m256/` (raw 654cb233f): lam 4.655043450730611, gamma 0.21482076603238787.

**Order (quoted):** gamma = 1/lam of the growing mode at D 3.125 on the M 320 state, with `hp/lowD_gamma.py`, the same method and flags as the M 256 run. The state has the same 18 nodes (0.000625 to 0.95), so gamma(320) - gamma(256) is a change of M alone. Stops: polish gate (F above 1e-27 stops), bracket limit +-4e-2 about lam0 with no sign change, 9 h cap. No memory kill (Nathan's rule); `memlog.txt` (every 20 s) is the alert. If the kernel refuses M 320, stop and report; no rebuild. If the bracket limit or the polish gate stops the run, report and wait; no change of guess or bracket without t5's word.

**Input:** `I1231-dh170/states/lift1231_D3.1250_M320.npz` of the raw repository, git blob 53944da3a2bd (checked at origin/main and by `git hash-object` of the file on disk), 432794 bytes, sha256 b3c15c0ff3454cde58a6e0a5850ac4eca2b73ea985a66c10831dfec285fb0d76, meta D 3.125, M 320, 18 nodes 0.000625 to 0.95, kt 36, kc 100, ks 250, zh/zl length 24321. Converged to |F| 8.2e-29 on 512 steps (`I1231-dh170/out/lift_D3.125.log` lines 9-13). Checked out by `git show` into `D:/i1070-runs/inputs320/`, not by a pull.

**Code:** D:/choptuik-large-d at main 02dd559d, venv-i1239 (python-flint 0.9.0, FLINT 3.6.0, hpkernel pyd of 2026-12-11 20:56 UTC). `full320.ps1` (in this folder) is `full256c.ps1` with only these changes: `HP_DENSE_M_MAX=320`, the state path, the run folder `D:/i1070-runs/full_m320`, `--lam0=4.655043`, no memory kill. Command, from D:/choptuik-large-d/hp: `python -u lowD_gamma.py D:/i1070-runs/full_m320/D3.125_M320.jsonl <state> --threads=18 --polish=2 --xtol=1e-11 --lam0=4.655043`, 18 threads, BelowNormal, beside the D 100000 job (untouched).

**Forecast, registered before the start:**

| Quantity | Forecast | Basis |
|---|---|---|
| seconds per determinant | about 1,900 | M 256: 956 to 1,003 s at n = 19457; n = 24321, (24321/19457)^3 = 1.95 |
| n_det | about 8 | M 256 took 8 |
| wall | about 4.3 h | |
| peak working set / commit | about 18 GB / 30 GB | M 256 peaks times 1.56 |
| free at start | 24.9 GB physical, 31.9 GB virtual | win2, D 100000 job at about 49 GB working set |
| lam / gamma | near 4.655043 / 0.2148 | M 256 row; gamma(320) - gamma(256) expected small |

The commit forecast (30 GB) is within 2 GB of the free virtual memory (31.9 GB). Nothing kills the run for memory.

## Result (ran 2026-12-17 09:08:47 to 14:20:11 UTC, from the clock)

Started by `run_full320.cmd` (wrapper `full320.ps1`). It ended by itself: `exit=0` in `full.exit`, record in `D3.125_M320.jsonl`. `accept_1070.py` (`../../I1070-dh170/accept_1070.py`, unchanged, same controls as `../selftest_accept*.log`) on the record: exit 0, `accept_result.txt`, PASS. Check 0: the kernel took M 320 with `HP_DENSE_M_MAX=320`; the state's |F| line printed at 09:27 UTC.

| Quantity | Value | Forecast |
|---|---|---|
| lam | 4.655043450727268 | near 4.655043 |
| gamma = 1/lam | 0.21482076603254213 | near 0.2148 |
| gamma(320) - gamma(256) | +1.5427e-13 (exact difference of the two doubles 2779/2^54; M 256 row 0.21482076603238787) | small |
| lam(320) - lam(256) | -3.3431e-12 (M 256 row 4.655043450730611) | |
| n_signchanges | 1 | |
| F after the polish | 8.174571130352735e-29 (the polish gave up at its first step: no decrease along the Newton step) | |
| determinants | 7 | about 8 |
| seconds per determinant | 2548.1, 2555.7, 2474.7, 2445.1, 2414.6, 2561.9, 2494.3 (mean 2499) | about 1,900 |
| wall | 18684 s = 5.19 h; the record's `seconds` 18664.1; before the first determinant 19 min | about 4.3 h |
| cpu | 217584 s (11.6 cores on average) | |
| peak working set / commit | 17.85 GB / 29.66 GB (wrapper's `PeakWorkingSet64` / `PeakPagedMemorySize64`; the 20 s samples in `memlog.txt` reach 17.5 / 19.06 GB, since the commit peak falls between samples) | about 18 / 30 GB |

Memory held as forecast. Time did not: each determinant took 1.31 times the forecast (2499 s against 1900 s), against 1.95 times the M 256 determinant for the matrix growth, so the run was about 2.6 times the M 256 cost per determinant (M 256: 956 to 1003 s). The D 100000 job (python pid 25284, about 51 GB working set) ran beside it throughout; the contention is not measured.

Determinant sequence (lam0 4.655043): lam0 - 1e-4 sign -1, lam0 sign -1, lam0 + 1e-4 sign +1, then brentq to xtol 1e-11 in four steps: 4.655043356236 (-1), 4.655043450757 (+1), 4.655043450727 (-1), 4.655043450732 (+1); the root is bracketed to 5e-12. Input checks before the run: blob 53944da3a2bd, 432794 bytes, sha256 b3c15c0ff3454cde, meta D 3.125, M 320, 18 nodes 0.000625 to 0.95, zh/zl length 24321.
