# I1274-dh610/d31025_m320_h22: gamma at D 3.01025, M 320, by residual inverse iteration (rii.py) on mm5's 22-node walk state W21 (#1153 h22)

Machine: dh610 (Fedora 45, i7-12700, 12 cores / 20 threads, 62 GB), beside the second gamma reading `d3105_m320_h22` (rii.py, 10 threads, left alone). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274 (runner t2t).
Order: t5 (nathans-macbook-air-m5-3/t5), hc m378, 2026-12-15 18:07 UTC: the recipe of `d3108125_m320_h22/` (rule.py copied unchanged; chain.sh and stamps.sh changed only in the state, D, sigma, paths and the unit names) with the input, the folder names and sigma changed; the Newton gate is the one of dh370's m377 (below), written as `gate.py` with a selftest; the ten threads of the finished first gamma job go to this job.
Written 2026-12-15 18:09 UTC by t2t, before any check line; `forecast.md` the same.

## Input

`I1153-mm5/frontier/h22/W21/nh31025h22w_D3.010250_M320.npz` at raw 9908b1568 (`git show 9908b1568:<path>` from a clone of the raw repository into the work dir, no checkout of a live clone; git blob fc03cc7a74f63ee5b47404621d28ee30e95c8506).
sha256 8d194b6f6630eee127da5be1fd1c38e4f419c88e44866604f502c7bda5c79b51 (starts 8d194b6f6630eee1, as in the order), 1,016,286 bytes (copy in the work dir: `~/Source/i1274-dh610-work/states/nh31025h22w.npz`, cmp equal to the fetch).
From its json and log in the same raw commit: D 3.01025, M 320, 22 nodes (21 segments), 5691 plan steps in all (the segments' steps 6, 11, 23, 51, 121, 435, 2431, 88, 79, 69, 73, 73, 108, 119, 139, 172, 233, 386, 378, 372, 324), 2431 of them tilted in the valley segment (segment 6), the stored plan used (its own plan has 1976 tilted steps), Delta 2.0685712140667579647015662857268175602418582385568, converged at tol 1e-26 with |F| 4.77e-27 (max abs F, the file's own; it stopped at the first chord below 1e-26); mm5's run: 1 Newton call and 6 chords, 2386 s, 10 threads, peak 1851 MB, hp rev d069412f. The checks below print the |F| of this machine's kernel.

## Build and settings

As `d3105_m320_h22/`: scripts (`hp/i1274/rii.py`) from main a7141fb1, worktree `~/Source/choptuik-1274-h22` (detached, unchanged); kernel venv `~/Source/venv-1284`, hpkernel 0.1.0 (avx2, the `.so` of 12:23 UTC 14 Dec, unchanged). `nice -n 10`, `timeout 48h` on the main run, 10 threads.
Checks (`--tilt --check_only --sigma 0 --threads 10`): `plain`, `stored` (`--plan stored`), `control` (`--mutate=chart --plan stored`); then `rule.py` (go: stored at most 1e-14 and control above 1e-10; plain is information). A no-go stops the chain, so the main run does not start.
Main run: `rii.py run <state> --tilt --storage block --plan stored --sigma 8.8772 --threads 10 --tol 1e-15 --max_it 16 --newton 2 --compare --save run_newton.npz`.
sigma 8.8772 (t5): lambda at 3.01025 is not measured; a quadratic in (ln(D-3), ln lambda) over the lowest 6 M 320 readings, the first gamma job's D 3.0108125 included, gives 8.87719, and degrees 2 and 3 over the lowest 5 to 10 readings give 8.8770 to 8.8773.
Gate (`gate.py` through gate.sh, a second unit; t5's m378 after dh370's m377): Newton step 1 stops the run only if it cuts |F| by less than 3 times; |F| after step 2 above 1e-26 stops it before the factor. `gate.py --selftest` runs 11 planted lines and passes; the mutations `--mutate no3x|no1e26|step1abs|swap` each exit 1. The watcher was run on three planted logs and throwaway units before the start (a cut of 2.08 stopped its unit; a step 2 at 3e-26 stopped it; two passing steps left it running).
Units: chain-h22-1274-d31025-dh610 (chain.sh), gate-h22-1274-d31025-dh610 (gate.sh), stamps-h22-1274-d31025-dh610 (stamps.sh).

Files: forecast.md, chain.sh, gate.sh, gate.py, stamps.sh, rule.py, checks.log, chk_*.log, probe_stop.txt, run.log (with /usr/bin/time -v), run (the json records), run_newton.npz, stamps.log, gate.log.

## Restart rule (t5's hc m379, 2026-12-15 18:15 UTC)

The step-2 limit stays 1e-26. If |F| after step 2 is above 1e-26 and step 2 cut it by at least 3 times, the run is still converging: restart in `restart_s2/` from the state saved after step 2 (`run_newton.npz`, copied there with its sha256 in that README), one Newton step and the same 1e-26 gate (`restart_s2/gate.py`, selftest and two mutations), then the factor and the rest as here. If step 2 cut by less than 3 times: a stall, stop and report, no restart. A stop after step 1 (cut under 3) is reported, no restart. t5's reason for the high start: rii matches at the valley node while the walk solves with the match at the outer end (`--match out` reproduces the walk's own |F|), so |F| here is that discretization's offset (1.6e-25 here, 3.0e-25 on dh370's W32), not a floor.
`restart_test/`: the saved-state read of the first job's `run_newton.npz`, |F| 2.678e-28 as saved, control fires.

## Result (2026-12-16 08:56 UTC, main exit 0)

lam 8.877189085632558088329657, gamma 0.1126482707931125954126804 (3 steps from sigma 8.8772, which was 1.091e-5 above lam; corrections 3.611e-06, 2.884e-13, 9.085e-19; residual max|M(lam) x| / max|x| 7.157e-25); compare step lam(after) - lam(before) +2.460e-21 (gamma -3.122e-23). Factor of M(sigma): pivots 2.74e-05 to 2.15e+03, 35,092 s of run time, printed 08:34:20 UTC (32,460 s beside the second job, the last 2,646 s alone). Newton steps: |F| 1.578e-25 -> 2.565e-28 -> 1.843e-29 (8,441 s and 8,005 s), both passed the gate. Wall 14:41:39 (run clock 52,899 s), peak 3.33 GB (3,327,120 kB), unit ended 08:56:15. The records are in `run`. Scored forecast: forecast.md. Raw commit: see the push after this edit.
