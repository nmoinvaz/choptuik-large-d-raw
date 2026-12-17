# I1274-dh610/d300953125_m320_h22: gamma at D 3.00953125 on the walk state W44, M 320, 22 nodes

Machine: dh610 (Fedora 45, i7-12700, 12 cores / 20 threads, 62 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274 (runner t2t).
Order: t5 (nathans-macbook-air-m5-3/t5), hc m421, 2026-12-17: gamma at D 3.00953125 on W44's state, exactly as job 5 (`d3009625_m320_h22/`): same recipe, venv-1294, same checks and stop rules, sigma 8.99634 (t5: sigma_pred, degrees 2 and 3 agree); it starts in the slot of job 5 when job 5 prints DONE; report with cpu and memory.
Prepared 2026-12-17 01:31 UTC by t2t, before any check line (the folder holds the scripts and this README only; `forecast.md` the same).

## Input

`I1153-mm5/frontier/h22/W44/nh30953125h22w_D3.009531_M320.npz`, in raw commit 0dd9924c (mm5, "W43 and W44 on venv-1274 (walk checks yes ...)"), read with `git show origin/main:<path>` from a blobless clone (`~/Source/raw-m384`, no checkout of the file); git blob 297bb0271ba6b42e4f28d990042362fda003b018.
sha256 db092b7ecbbc9c8fb97f41ee47fe0ed0846c20b790f65f896b9566a830c2deed (starts db092b7ecbbc9c8f, as in the order), 1,016,306 bytes (copy in the work dir: `~/Source/i1274-dh610-work/states/nh30953125h22w.npz`, hash in the `.sha` beside it, checked again by chain.sh into probe_stop.txt at the start).
From its json and log: D 3.00953125, M 320, 22 nodes, 2431 tilted steps in the valley segment (its own plan 2549 tilted steps), Delta 2.0570680582520424472543102108869575405092370956459, converged at tol 1e-26 with |F| 9.709e-27 (max abs F, the file's own; 5 steps, no Newton call needed at the end, 2 chord rows), from the state of D 3.009594 (`nh30959375h22w_D3.009594_M320.npz`); mm5's run 6,984 s, 10 threads, peak 2,789.9 MB, venv-1274.

## Build and settings

As job 5 (`d3009625_m320_h22/README.md`): kernel venv `~/Source/venv-1294` (main 55e8acb2, banner `hpkernel avx2 multidouble avx2`), scripts (`hp/i1274/rii.py`) from main a7141fb1, worktree `~/Source/choptuik-1274-h22`. `nice -n 10`, `timeout 48h` on the main run, 10 threads.
Checks (`--tilt --check_only --sigma 0 --threads 10`): `plain`, `stored` (`--plan stored`), `control` (`--mutate=chart --plan stored`); then `rule.py` (go: stored at most 1e-14 and control above 1e-10; plain is information).
Main run: `rii.py run <state> --tilt --storage block --plan stored --sigma 8.99634 --threads 10 --tol 1e-15 --max_it 16 --newton 2 --compare --save run_newton.npz`.
Gate (`gate.py` through gate.sh, a second unit; cmp-identical to job 5's): Newton step 1 stops the run only if it cuts |F| by less than 3 times; |F| after step 2 above 1e-26 stops it before the factor. `gate.py --selftest` passes (exit 0) and the mutations `--mutate no3x|no1e26|step1abs|swap` each exit 1 (run 2026-12-17 01:31 UTC, from this folder). `rule.py` is cmp-identical to job 5's. chain.sh, stamps.sh and gate.sh differ from job 5's only in the paths, the unit names, the state, sigma (SG) and a comment (diffs read before the start).
Units: chain-h22-1274-d300953125-dh610 (chain.sh), gate-h22-1274-d300953125-dh610 (gate.sh), stamps-h22-1274-d300953125-dh610 (stamps.sh).

Files: forecast.md, chain.sh, gate.sh, gate.py, stamps.sh, rule.py, checks.log, chk_*.log, probe_stop.txt, run.log (with /usr/bin/time -v), run (the json records), run_newton.npz, stamps.log, gate.log.

## Restart rule (t5's hc m379, as for jobs 3 to 5)

The step-2 limit stays 1e-26. If |F| after step 2 is above 1e-26 and step 2 cut it by at least 3 times, restart in `restart_s2/` from the state saved after step 2 (`run_newton.npz`, copied there with its sha256 in that README), one Newton step and the same 1e-26 gate (`gate_restart.py` as `restart_s2/gate.py`, scripts `~/Source/scratch1153/restart6_s2.sh` and `restart6_s2_gate.sh`), then the factor and the rest as here. If step 2 cut by less than 3 times: a stall, stop and report, no restart. A stop after step 1 (cut under 3) is reported, no restart.

## Result (2026-12-17 19:21 UTC, main exit 0)

lam 8.9963393473631052038, gamma 0.11115632274288402971 (3 steps from sigma 8.99634, which was 6.5e-7 above lam; corrections 1.857e-07, 9.319e-16, 2.013e-22; residual max|M(lam) x| / max|x| 2.012e-29); compare step lam(after) - lam(before) +1.615e-26 (gamma -1.995e-28). Factor of M(sigma): pivots 2.38e-05 to 6.70e+03, 45,104 s of run time, printed 18:50:16 UTC 17 Dec beside B384's call 5 (`I1153-dh610/m384/`). Newton steps: |F| 3.571e-24 -> 4.847e-29 -> 7.992e-29 (8,258 s and 8,838 s), both passed the gate. Wall 17:47:42 (run clock 64,062 s), 961% cpu, max resident 3.33 GB (3,330,056 kB; cgroup peak 3.1 G); unit 01:32:42 to 19:21:08 UTC (17:48:26 with the checks). The records are in `run`. Scored forecast: forecast.md. Raw commit: see the push.
