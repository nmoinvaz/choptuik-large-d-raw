# Forecast for the bench of PR #1295 (d1d5147d9) against main 55e8acb2, written 2026-12-16 00:52:30 UTC, before the first run (t5 m388, item 3)

The order: five runs of `bench_step.py step` on W37's converged state (`W37/nh30975h22w_D3.009750_M320.npz`, the 22-node M 320 state at D 3.00975), threads P, each under `timeout 5400` and nice 10: base_1 (main 55e8acb2, venv-1294), branch_1, branch_2 (d1d5147d9, venv-1295), base_2, branch_fft (the branch with HP_FFT_DMAT=1). Then two compares. They run when W41 and W42 have ended (about 02:48), with nothing else of mine running; the lanes are held by h22/lane_stop.txt.
P = `sysctl -n hw.perflevel0.physicalcpu` = 6 (read 00:46:16 and again 00:52 UTC).

Basis: the mixed Newton step at M 320 on the 22-node state D 3.01090625 took 1,998 s and 1,942 s (10 threads, beside an 8-thread pilot, so 18 cores full; I1274-mm5/d31090625_m320_h22), 1,861 s and 1,826 s at 21 nodes (same load), 1,411 to 1,441 s on D 3.03 (I1274-mm5/D3.03_M320_vsn, load not read), 2,176 s at M 384. Here P = 6 threads alone on the six performance cores, so a step is slower per thread and the machine is quiet. The PR's description: a profile of the f64 Jacobian on a 22-node M 320 state put 22% of its time in memmove called from taylor_coeffs_tilted, the part the branch removes. No earlier run logged t_jac and t_lu apart, so the split rows rest on that 22% and on guess.

| Row | Forecast | Range |
|---|---|---|
| base_1 t_call | 1,900 s | 1,100 to 3,300 |
| base t_jac / t_call | 80% | 55 to 92% |
| base t_lu | 250 s | 30 to 900 |
| branch t_jac / base t_jac | 0.80 | 0.65 to 0.97 |
| branch t_lu / base t_lu | 1.00 | 0.93 to 1.07 |
| branch t_call / base t_call | 0.84 | 0.70 to 0.98 |
| base_2 t_call against base_1 | within 3% | 0 to 8% |
| branch_2 t_call against branch_1 | within 3% | 0 to 8% |
| branch_fft t_jac / branch t_jac | 0.6 (faster than branch_1 with P 0.6) | 0.2 to 1.5 |
| |F| before (all five runs read the same state) | 2e-27 | 3e-28 to 1e-24 |
| |F| after | 1e-27 | 1e-29 to 1e-25 |
| commit column: base | 55e8acb2e | |
| commit column: branch | d1d5147d9 | |
| per run build + load wall before the step | 40 s | 20 to 120 |
| peak memory of one run (time -l, not run under it: the log's own RSS if any) | 2.5 GB | 1.2 to 8 |
| a run fails or times out (5,400 s) | no, P 0.9 for all five | |
| compare base_1 base_2 branch_1 branch_2, exit | 0, P 0.85 (the branch adds only a form of the same sums; risk: main moved between 55e8acb2 and the branch's base) | |
| control line of that compare | OK, P 0.99 | |
| compare base_1 branch_fft, exit | 1, P 0.9 | |
| bench wall, first start to last end | 2.6 h (1.8 to 4.3) | |
| start | 03:15 (03:05 to 03:30); revised 02:22 UTC from 03:02 after W41/W42's call 2 also took 2,710 s and their ends moved to 03:10 to 03:11, before any bench run | |
| end | 05:55 (05:10 to 07:40); revised with the start | |
| lanes held (W41/W42 end to resume) | about 2.9 h | |


## old_1 (t5 m393 item 1), forecast written 03:21 UTC before the run, base_1 still running

old_1 = base_1's command with venv-1274 (low-memory build: LTO off, 16 codegen units, native; wheel built 2026-12-12 08:59 UTC from feat/tilt-inward 65bdff00; crates multidouble 7.3.0, multishoot 7.2.0, multisolver 0.6.0; against venv-1294: fat, multidouble 10.3.0, multishoot 10.1.1, multisolver 0.9.1).

| Row | Forecast |
|---|---|
| old_1 runs (the old kernel has what bench_step.py and rii.build call) | P 0.8 |
| old_1 t_call / mean(base_1, base_2) | 0.85 (0.70 to 1.02) |
| old_1 t_call at least 10% below that mean (t5's rule: lanes resume on venv-1274) | P 0.55 |
| old_1 t_jac / base t_jac | 0.85 (0.65 to 1.05) |
| old_1 t_lu / base t_lu | 1.0 (0.8 to 1.2) |
| old_1 |F| before (W37, stored plan) | 3e-27 (1e-27 to 1e-26), the new kernel's 3.264e-27 +- a factor 3 |
| old_1 |F| after | 1e-27 (1e-29 to 1e-25) |
| old_1 peak memory | 2.5 GB (1.2 to 8) |
| old_1 start | after the compares end, about 05:57 (05:15 to 07:45) |

## base_1 scored, 03:45 UTC (run 03:12:25 to 03:45:15, rc 0, 6 threads, venv-1294, commit 55e8acb2e, HP_FFT_DMAT unset)

| Row | Forecast | Actual | Hit |
|---|---|---|---|
| t_call | 1,900 s (1,100 to 3,300) | 1,940.7 s | yes |
| t_jac / t_call | 80% | 99.3% (1,926.5 s) | MISS |
| t_lu | 250 s (30 to 900) | 0.7 s | MISS |
| \|F\| before | 2e-27 (3e-28 to 1e-24) | 3.264e-27 | yes |
| \|F\| after | 1e-27 (1e-29 to 1e-25) | 8.491e-28 | yes |
| commit | 55e8acb2e | 55e8acb2e | yes |
| load wall | 40 s (20 to 120) | 16 s | MISS (low) |
| peak memory (max resident set) | 2.5 GB (1.2 to 8) | 1.84 GB (footprint 1.29 GB) | yes |
| failure | none, P 0.9 | rc 0 | yes |
| start | 03:15 (03:05 to 03:30) | 03:12:25 | yes |

The LU is not the cost: the Jacobian is 99.3% of the call. Wall 1,970 s, user 11,609 s (5.9 cores).

## branch_1 scored, 04:21 UTC (run 03:45:15 to 04:21:19, rc 0, 6 threads, venv-1295, commit d1d5147d9)

| Row | Forecast | Actual | Hit |
|---|---|---|---|
| t_call | branch/base 0.84 (0.70 to 0.98) | 2,135.0 s, ratio to base_1 1.100 | MISS (slower) |
| t_jac | branch/base 0.80 (0.65 to 0.97) | 2,120.9 s, ratio 1.101 | MISS (slower) |
| t_lu | branch/base 1.00 | 0.7 s, ratio 1.00 | yes |
| \|F\| before | 2e-27 (3e-28 to 1e-24) | 3.264e-27 (same digits as base_1) | yes |
| \|F\| after | 1e-27 (1e-29 to 1e-25) | 8.491e-28 (same digits as base_1) | yes |
| commit | d1d5147d9 | d1d5147d9 | yes |
| load wall | 40 s (20 to 120) | 15 s | MISS (low) |
| peak memory (max resident set) | 2.5 GB (1.2 to 8) | 1.88 GB (footprint 1.29 GB) | yes |

User time 12,774 s against base_1's 11,609 s (+10%), wall 2,164 s against 1,970 s. One run each: the repeats (branch_2, base_2) set the scatter, so no cause is drawn from this ratio yet.

## branch_2 scored, 04:57 UTC (run 04:21:19 to 04:56:51, rc 0, 6 threads, venv-1295, commit d1d5147d9)

t_call 2,105.3 s (branch_1 2,135.0 s: repeat spread 1.4%, forecast within 3%: hit), t_jac 2,091.2 s, t_lu 0.7 s, |F| 3.264e-27 -> 8.491e-28 (same digits as the other two), max resident 1.88 GB, user 12,603 s. Against base_1 (1,940.7 s) the ratio is 1.085, so branch_1 and branch_2 are both slower than base_1 by 8.5 to 10%; base_2 decides whether that is the build or the machine's state.

## base_2 scored and the repeats, 05:29 UTC (run 04:56:51 to 05:29:18, rc 0, venv-1294, commit 55e8acb2e)

base_2: t_call 1,920.4 s, t_jac 1,906.7 s, t_lu 0.7 s, |F| 3.264e-27 -> 8.491e-28, max resident 1.88 GB, user 11,522 s.

| Row | Forecast | Actual | Hit |
|---|---|---|---|
| base repeats (base_1 1,940.7 s, base_2 1,920.4 s) | within 3% | 1.06% | yes |
| branch repeats (2,135.0 s, 2,105.3 s) | within 3% | 1.41% | yes |
| branch t_call / base t_call, means of the repeats (2,120.2 s / 1,930.6 s) | 0.84 (0.70 to 0.98) | 1.098 | MISS: the branch is 9.8% slower, and the repeat spreads are 1 to 1.4%, so the gap is 7 times the spread |
| branch t_jac / base t_jac | 0.80 (0.65 to 0.97) | 1.100 (2,106.1 s / 1,916.6 s) | MISS |
| branch t_lu / base t_lu | 1.00 | 1.00 | yes |

All four runs give the same |F| before (3.264e-27) and after (8.491e-28) to four digits. The compare checks the step's bits.

## branch_fft and the compares scored, 06:00 UTC (run 05:29:18 to 06:00:16, rc 0; bench exit 06:00:17)

branch_fft (`HP_FFT_DMAT=1`, venv-1295, d1d5147d9): t_call 1,831.5 s, t_jac 1,817.2 s, t_lu 0.7 s, |F| 3.264e-27 -> 8.491e-28, max resident 1.87 GB, user 10,984 s.

| Row | Forecast | Actual | Hit |
|---|---|---|---|
| branch_fft t_jac / branch t_jac (mean of its two runs, 2,106.1 s) | 0.6 (0.2 to 1.5) | 0.863 | yes (in range, above the point) |
| branch_fft t_call / base t_call (1,930.6 s) | not forecast | 0.949 | |
| compare 1: base_1, base_2, branch_1, branch_2 | exit 0, P 0.85 | exit 0: all four the same bits, control (one ulp on dh[38]) unequal | yes |
| compare 2: base_1 vs branch_fft | exit 1, P 0.9 | exit 1: 29,441 entries of dh differ, control unequal | yes |
| failures | none, P 0.9 | none | yes |
| bench end | 05:55 (05:10 to 07:40) | 06:00:17 | yes |
| per-run load wall | 40 s (20 to 120) | 13 to 16 s in all six | MISS (low), all six |
| peak memory (max resident) | 2.5 GB (1.2 to 8) | 1.84 to 1.88 GB in all six | yes |

## old_1 scored, 06:32 UTC (run 06:00:18 to 06:31:30, rc 0, venv-1274, bench_step.py of main, commit 55e8acb2e of the worktree)

old_1: |F| 3.271e-27 -> 2.256e-27; call 1,842.2 s, Jacobian 1,827.8 s, LU 0.7 s; real 1,873 s, user 11,031 s, max resident 1.83 GB. The old kernel ran the script as it is (no missing call). Its bits are not compared (the crates differ); its |F| after is 2.256e-27 against 8.491e-28 of the new kernels.

| Row | Forecast | Actual | Hit |
|---|---|---|---|
| old_1 runs | P 0.8 | rc 0 | yes |
| old_1 t_call / mean(base_1, base_2) (1,930.6 s) | 0.85 (0.70 to 1.02) | 0.954 | yes (in range, above the point) |
| old_1 at least 10% below that mean (limit 1,737.5 s) | P 0.55 | no, 1,842.2 s | no: the rule gives venv-1294 |
| old_1 t_jac / base t_jac | 0.85 (0.65 to 1.05) | 0.954 | yes |
| old_1 t_lu / base t_lu | 1.0 (0.8 to 1.2) | 1.00 | yes |
| old_1 \|F\| before | 3e-27 (1e-27 to 1e-26) | 3.271e-27 | yes |
| old_1 \|F\| after | 1e-27 (1e-29 to 1e-25) | 2.256e-27 | yes |
| old_1 peak memory | 2.5 GB (1.2 to 8) | 1.83 GB | yes |
| old_1 start | about 05:57 (05:15 to 07:45) | 06:00:18 | yes |

venv-1294 over venv-1274 is 1.048 at 6 threads here (1,930.6 s / 1,842.2 s), against the 1.19 of the walk calls at 10 threads and the Newton calls with the Jacobian, chord and gate. The branch over venv-1274 is 1.151.
