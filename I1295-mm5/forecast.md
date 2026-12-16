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
