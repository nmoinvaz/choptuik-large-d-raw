# I1274-dh610/d300975_m320_h22: gamma at D 3.00975, M 320, by residual inverse iteration (rii.py) on mm5's 22-node walk state W37 (#1153 h22)

Machine: dh610 (Fedora 45, i7-12700, 12 cores / 20 threads, 62 GB). It starts when the second gamma job `d3105_m320_h22` has ended and its DONE is reported, and runs beside the third, `d31025_m320_h22` (rii.py, 10 threads, left alone, its unit `chain-h22-1274-d31025-dh610` untouched). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274 (runner t2t).
Order: t5 (nathans-macbook-air-m5-3/t5), hc m386, 2026-12-15 23:47 UTC: gamma at D 3.00975 (the next point of the 0.00025 grid below dh170's 3.01) on W37, by the recipe of `d31025_m320_h22/` with only the input, the folder names, sigma and the venv changed; checks and stop rules as job 3, with m379's restart rule; `forecast.md` before any check line. Report: the checks line when the rule decides, the Newton lines, the factor line, DONE.
Written 2026-12-15 23:50 UTC by t2t, before any check line; `forecast.md` the same.

## Input

`I1153-mm5/frontier/h22/W37/nh30975h22w_D3.009750_M320.npz` at raw 050dbb8f4 (`git show 050dbb8f4:<path>` from `~/Source/raw-1274-push` after a fetch into `~/Source/i1274-dh610-work/w37_fetch/`, no checkout of a live clone; git blob 3d63bb628ffcf8982f081d76d41812ac745e6fee).
sha256 9e7a70a5da38f3416522a7e6a5816ae2225bb3ee30604c1ce281b95e2a9fa7e7 (starts 9e7a70a5da38f341, as in the order), 1,016,290 bytes (copy in the work dir: `~/Source/i1274-dh610-work/states/nh30975h22w.npz`, cmp equal to the `git show` output).
From its json and log in the same raw commit: D 3.00975, M 320, 22 nodes (21 segments), 5691 plan steps in all (the segments' steps 6, 11, 23, 51, 121, 435, 2431, 88, 79, 69, 73, 73, 108, 119, 139, 172, 233, 386, 378, 372, 324: the same as W21's), 2431 of them tilted in the valley segment (segment 6), the stored plan used (its own plan has 2289 tilted steps, W21's 1976), Delta 2.0605969141108632198534829933856021464687413520686, converged at tol 1e-26 with |F| 9.18e-28 (max abs F, the file's own; 3 Newton calls and 11 chords, the last chord 2.04e-26 -> 9.18e-28), from the state of D 3.009812 (W35); mm5's run: 7081 s, 10 threads, peak 2815.5 MB, hp rev d069412f. The checks below print the |F| of this machine's kernel.

## Build and settings

Kernel: venv `~/Source/venv-1294` (t5's m381 build: main 55e8acb2e8506dc50fb3cba836d447a431c90599 in worktree `~/Source/choptuik-large-d-1294`, low-memory recipe, multidouble 10.3.0, multishoot 10.1.1, multisolver 0.9.1; banner `hpkernel avx2 multidouble avx2`; Python package multidouble 7.2.0 at commit 40c4a553280afedf3249f054368c90ba1490926a; wheel sha256 00cc0e4b162ab7220c2c83ad11083adb5df4a3d7c4ba61babf30fd420d2391f6; raw `I1294-dh610/`). This is its first job. `HP_FFT_DMAT` unset. t5: hp_bits on #1294 passed all 14 jobs. The jobs 1 to 3 ran on `venv-1284` (main 937cee01).
Scripts (`hp/i1274/rii.py`, `mode_matched.py`, `tilt_det.py`) from main a7141fb1, worktree `~/Source/choptuik-1274-h22` (detached, clean, unchanged since the jobs 1 to 3; main 55e8acb2's `rii.py` differs by the refactor 63f23238, not used). `rii.py planted` passes in venv-1294 (relative error 6.4e-16, bar 1e-12) and fails with `--mutate=shift` (7.4e-10); `import hpkernel, multidouble, mode_matched, tilt_det` and `hpkernel.driver` load from venv-1294. `nice -n 10`, `timeout 48h` on the main run, 10 threads.
Checks (`--tilt --check_only --sigma 0 --threads 10`): `plain`, `stored` (`--plan stored`), `control` (`--mutate=chart --plan stored`); then `rule.py` (go: stored at most 1e-14 and control above 1e-10; plain is information). A no-go stops the chain, so the main run does not start.
Main run: `rii.py run <state> --tilt --storage block --plan stored --sigma 8.9593 --threads 10 --tol 1e-15 --max_it 16 --newton 2 --compare --save run_newton.npz`.
sigma 8.9593 (t5): lambda at 3.00975 is not measured; a quadratic in (ln(D-3), ln lambda) over the lowest 6 M 320 readings (`la.polyfit`) gives 8.95926, and degrees 2 and 3 over the lowest 5 to 10 readings give 8.9590 to 8.9603. The same fit gives 8.8772 at 3.01025 and 8.9332 at 3.00990625, the sigmas of job 3 and dh370.
Gate (`gate.py` through gate.sh, a second unit; the file is cmp-identical to job 3's): Newton step 1 stops the run only if it cuts |F| by less than 3 times; |F| after step 2 above 1e-26 stops it before the factor. `gate.py --selftest` passes and the mutations `--mutate no3x|no1e26|step1abs|swap` each exit 1 (run again 2026-12-15 23:50 UTC, from this folder). `rule.py` is cmp-identical to job 3's. chain.sh, stamps.sh and gate.sh differ from job 3's only in the paths, the unit names, the state, sigma (SG) and the venv (diffs read before the start).
Units: chain-h22-1274-d300975-dh610 (chain.sh), gate-h22-1274-d300975-dh610 (gate.sh), stamps-h22-1274-d300975-dh610 (stamps.sh).

Files: forecast.md, chain.sh, gate.sh, gate.py, stamps.sh, rule.py, checks.log, chk_*.log, probe_stop.txt, run.log (with /usr/bin/time -v), run (the json records), run_newton.npz, stamps.log, gate.log.

## Restart rule (t5's hc m379, 2026-12-15 18:15 UTC, as for job 3)

The step-2 limit stays 1e-26. If |F| after step 2 is above 1e-26 and step 2 cut it by at least 3 times, restart in `restart_s2/` from the state saved after step 2 (`run_newton.npz`, copied there with its sha256 in that README), one Newton step and the same 1e-26 gate (`gate_restart.py` as `restart_s2/gate.py`), then the factor and the rest as here. If step 2 cut by less than 3 times: a stall, stop and report, no restart. A stop after step 1 (cut under 3) is reported, no restart. The saved-state read of such a state was tested on job 1's `run_newton.npz` (`../d31025_m320_h22/restart_test/`).

## Checks of the gate before the start

`gate.py` was run on three planted logs and throwaway systemd user units (`sleep 300`), 2026-12-15 23:51 UTC, poll 1 s: a step-1 cut of 2 (4e-25 -> 2e-25) stopped its unit; a step-1 cut of 400 passed, and then a step 2 at 2e-26 stopped its unit; a step-1 cut of 400 and a step 2 at 6e-29 left its unit running. All three behave as the selftest says.

## Start and checks

The chain, gate and stamps units started 2026-12-16 08:36:16 UTC, after the second job `d3105_m320_h22` had ended (07:50:14, DONE reported 08:36). The checks read plain 3.587e-27, stored 3.264e-27, control 3.048e-04 (checks.log); rule.py: go at 08:37:22, and the main run started then. Scored: forecast.md.

## Result (2026-12-17 01:26 UTC, main exit 0)

lam 8.959281288211527892375129, gamma 0.1116160959602622627765391 (3 steps from sigma 8.9593, which was 7.1e-6 above lam; corrections 5.568e-06, 7.982e-13, 4.398e-18; residual max|M(lam) x| / max|x| 6.649e-24); compare step lam(after) - lam(before) +2.218e-20 (gamma -2.763e-22). Factor of M(sigma): pivots 2.50e-05 to 4.55e+03, 41,960 s of run time, printed 00:57:36 UTC 17 Dec beside job 5's factor. Newton steps: |F| 3.264e-27 -> 8.491e-28 -> 1.189e-27 (7,405 s and 9,449 s), both passed the gate. Wall 16:48:44 (run clock 60,524 s), peak 3.27 GB (3,271,984 kB), unit ended 01:26:06 UTC. The records are in `run`. Scored forecast: forecast.md. Raw commit: see the push after this edit.
