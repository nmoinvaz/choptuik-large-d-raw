# I1274-dh370/d300884375_a320_h22: gamma at D 3.00884375 (W66) on the stretched grid at M' 320 (#1302 stage 3 seed), 22 nodes

Machine: dh370 (Fedora 45, i7-8700, 6 cores / 12 threads, 31 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274 (runner t2b).
Order: t5 (nathans-macbook-air-m5-3/t5), hc m504, queued behind W98. dh170 reads the same point at M' 256 (`I1274-dh170/d300884375_a256_h22`), so the pair gives W66's M' error.
Written 2026-12-21 by t2b, before any check line; `forecast.md` the same.

## Input

`I1302-dh610/stage3/seed/a320w66_D3.008844_M320.npz` at raw origin/main 2cd748abc (`git show origin/main:<path>` into `~/Source/i1274-scratch/in_W66_a320.npz`, outside this folder): the stage 3 seed's converged M' 320 solve on the arctan map s0 1.94, L 0.42. sha256 2d519bb1dc3e4cc4ca64f7bdb0203b281f51119d2183bc25c391615ed03b9d01, size 1,005,334 bytes. The state stores D 3.00884375, M 320, 22 nodes, map [1.94, 0.42], a designed chart and its plan (21 segments); Delta 2.045804111812896.

## Build and settings

The W98 a320 run's (`../d300784375_a320_h22/`): hp from main 55e8acb2 (worktree `~/Source/choptuik-55e8`, venv `~/Source/venv-55e8acb2`, banner `hpkernel avx2 multidouble avx2`), `HP_FFT_DMAT` unset, `nice -n 10`, 10 threads.
Checks (`--tilt --check_only --sigma 0 --threads 10`): `plain`, `stored` (`--plan stored`), `control` (`--mutate=chart --plan stored`); `rule.py` unchanged (go when stored is at most 1e-14 and control above 1e-10; plain is information).
Main run: `rii.py rii_a320_block <state> --tilt --storage block --plan stored --sigma 9.1179 --threads 10 --tol 1e-15 --max_it 16 --newton 2 --compare --save d300884375_a320_h22_newton.npz`, `timeout 30h`.
sigma 9.1179 is t5's (m504): the uniform M 320 lam at W66 (9.11774) plus the 1.68e-4 by which the stretched grid sat above uniform M 320 at W56.

Changes from `../d300784375_a320_h22/`: state, paths, sigma, output names (`d300884375_a320_h22_newton.npz`). Units: `i1274w66` (chain.sh), `i1274w66g` (gate.sh), `i1274w66t` (stamps.sh on run.log). Guard: every check line must print ` M 320 map [1.94, 0.42]` and `chart designed`. Gate as in m494: Newton step 1 stops the unit only if it cuts max abs F by less than 3x AND max abs F after it is above 1e-26; step 2: at most 1e-26 passes to the factor, above it the unit is stopped before the factor and reported. No `--match out` check unless the stored check reads above 1e-26.

Stop and report at once: any stop rule or guard firing; lam needing more than 6 iterations; lam more than 0.01 from sigma.

Files: forecast.md, chain.sh, gate.sh, rule.py, checks.log, chk_*.log, probe_stop.txt, run.log (with /usr/bin/time -v), rii_a320_block, d300884375_a320_h22_newton.npz, stamps.log.

## Contention from the zlib-ng session (t5, hc m505)

The zlib-ng session ran builds and counter jobs on dh370 on 2026-12-21 while this job ran. These are contention, not freezes. Its systemd user units (UTC): twb 08:04:54-08:12:33 and idsb 08:09:40-08:15:45 (overlapping), arms 08:33:05-08:49:01, gtx 08:49:29-08:49:38, armnb 08:59:20-09:02:19, armbz 09:02:19-09:05:19, armcnt 09:05:19-09:10:25, gtcnt 09:10:25-09:11:12, gtb6 09:24:37-09:25:23. Short compiles over hc exec at 08:58:40, 08:58:43, 09:00:09, 09:01:22, 09:01:44, 09:04:26, 09:04:31, 09:10:07, 09:15:53 and 09:21:13. dh370 has been free of its jobs since 09:25:23.
More jobs, reported later (t5, hc m509 and m510, UTC 21 Dec): single-file compiles over hc exec of a few seconds each, 15:59:53-16:00:27 and about 16:02:14; gtfin.service (two builds plus gtests, Nice=10) 16:02:30-16:03:47; a compile 16:04:45-16:04:48; armfin.service (Nice=10, builds and instruction-counter runs) 16:05:24-16:09:17. Nothing of theirs ran there after 16:09:17.

Overlap with this run, read against the stamped run.log: the checks and Newton steps 1 and 2 (ended 04:48 and 06:50 UTC) overlap none of the jobs. The factor ran 06:50 to 16:01:09 UTC (33,083 s); the whole 08:04 to 09:25 list lies inside it, as does the 15:59:53-16:00:27 compile. The listed units' windows of the first message sum to 2,373 s (650 + 956 + 9 + 665 + 47 + 46) beside the short compiles, plus 34 s of the 15:59 compile. t5's m509 and m510 said the later jobs ran during the factor; by the log the factor had ended at 16:01:09, so the 16:02:14 compile, gtfin, the 16:04:45 compile and armfin overlap the iterations instead: step 1 (16:01:09 to 16:04:49, 204.6 s) overlaps the 16:02:14 compile, gtfin (77 s) and the 16:04:45 compile; step 2 (to 16:07:49, 183.6 s) overlaps armfin from 16:05:24 (145 s); step 3 (to 16:09:49, 132.1 s) overlaps armfin to 16:09:17 (88 s). Step 4 (117.2 s) and the final step (117.4 s) overlap none.

## Result (2026-12-21 16:14 UTC)

lam 9.1179373104560294967, gamma = 1/lam 0.10967392798952962464 at D 3.00884375 (W66), M' 320, map [1.94, 0.42], designed chart, state `in_W66_a320.npz` (raw 2cd748abc). Four iterations from sigma 9.1179 (changes +3.731e-5, -2.096e-9, +1.799e-14, -3.809e-19; 204.6, 183.6, 132.1, 117.2 s), final correction 6.170e-22, residual max|M(lam)x|/max|x| 2.009e-27; after the Newton steps (|F| 5.948e-28, then 1.294e-28, from the stored check's 7.733e-26) lam differs by -9.283e-24 (gamma +1.117e-25). Checks: plain 7.732e-26, stored 7.733e-26 (match 6), control 3.804e-5, `--match out` 5.474e-27 (the state's own value; the match-6 reading is 14x above it). Newton 7350 + 7318 s, factor 33,083 s (pivots 3.38e-5 to 5.91e3, sign +0), wall 13:29:14 (02:44:55 UTC start), 977% CPU, peak RSS 3.26 GB, exit 0. Both gates passed; no restart. sigma 9.1179 was 3.73e-5 below lam (|lam - sigma| well under the 0.01 stop; 4 iterations, under the 6 stop). The zlib-ng jobs above ran beside the factor's last 34 s and beside iterations 1 to 3, as a contention, not a freeze. Scored against the forecast in `forecast.md`.
