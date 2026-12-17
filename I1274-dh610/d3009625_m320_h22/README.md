# I1274-dh610/d3009625_m320_h22: gamma at D 3.009625 on the walk state W41, M 320, 22 nodes

Machine: dh610 (Fedora 45, i7-12700, 12 cores / 20 threads, 62 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274 (runner t2t).
Order: t5 (nathans-macbook-air-m5-3/t5), hc m400, 2026-12-16: gamma at D 3.009625 on W41's state, by the recipe of job 4 (`d300975_m320_h22/`) unchanged on the same venv-1294, except the state, D, paths and sigma; it starts when job 3 (`d31025_m320_h22`) prints DONE (about 09:10 UTC), so that the machine keeps two jobs (job 4, `d300975_m320_h22`, is running beside it, left alone); forecast before the start; the Newton step seconds of jobs 4 and 5 go beside jobs 2 and 3's (7,634 / 5,542 and 8,441 / 8,005 s); report at each Newton gate and at the end, with cpu and memory.
Written 2026-12-16 08:41 UTC by t2t, before any check line; `forecast.md` the same.

## Input

`I1153-mm5/frontier/h22/W41/nh309625h22w_D3.009625_M320.npz`, first at raw ea172d8cb (mm5, "W41 and W42 at M 320, venv-1294"), read at raw 0acfeafe4 (`git show 0acfeafe4:<path>` from `~/Source/raw-1274-push` after a fetch into `~/Source/i1274-dh610-work/w41_fetch/`, no checkout of a live clone; git blob 97fbebb800069439de5b8aae69f29d69001ca89a).
sha256 9fb738ca29dd87ee968faf82fea32ac2f00ab24daad726ea7e3062d1e67b103f (starts 9fb738ca29dd87ee, as in the order), 1,016,290 bytes (copy in the work dir: `~/Source/i1274-dh610-work/states/nh309625h22w.npz`, cmp equal to the `git show` output; hash checked again by chain.sh into probe_stop.txt at the start).
From its json and log in the same raw commit: D 3.009625, M 320, 22 nodes (21 segments), the stored plan has the same 5691 steps as W37's and W21's (segment steps 6, 11, 23, 51, 121, 435, 2431, 88, 79, 69, 73, 73, 108, 119, 139, 172, 233, 386, 378, 372, 324), 2431 of them tilted in the valley segment (segment 6), its own plan 2385 tilted steps; Delta 2.0585834473318360371061786334051443120344337161037, converged at tol 1e-26 with |F| 4.908e-27 (max abs F, the file's own; 5 steps, 3 Newton calls and 10 chords, the last chord 2.78e-25 -> 4.91e-27), from the state of D 3.009688 (W38 file `nh3096875h22w_D3.009688_M320.npz`); mm5's run: 8,489 s, 10 threads, peak 2,866.6 MB, hp rev d069412f; mm5's check.txt: `yes True tol`, dDelta -3.234e-9 against the predicted -3.325e-9. The checks below print the |F| of this machine's kernel.

## Build and settings

Kernel: venv `~/Source/venv-1294` as for job 4 (main 55e8acb2e8506dc50fb3cba836d447a431c90599, worktree `~/Source/choptuik-large-d-1294`, low-memory recipe, multidouble 10.3.0, multishoot 10.1.1, multisolver 0.9.1; banner `hpkernel avx2 multidouble avx2`; raw `I1294-dh610/`). `HP_FFT_DMAT` unset. Scripts (`hp/i1274/rii.py`, `mode_matched.py`, `tilt_det.py`) from main a7141fb1, worktree `~/Source/choptuik-1274-h22` (detached, clean). `nice -n 10`, `timeout 48h` on the main run, 10 threads.
Checks (`--tilt --check_only --sigma 0 --threads 10`): `plain`, `stored` (`--plan stored`), `control` (`--mutate=chart --plan stored`); then `rule.py` (go: stored at most 1e-14 and control above 1e-10; plain is information). A no-go stops the chain, so the main run does not start.
Main run: `rii.py run <state> --tilt --storage block --plan stored --sigma 8.98037 --threads 10 --tol 1e-15 --max_it 16 --newton 2 --compare --save run_newton.npz`.
sigma 8.98037 (t5): a quadratic in (ln(D - 3), ln lambda) over the lowest 6 M 320 readings (`la.polyfit`) with job 2's D 3.0105 among them; degrees 2 and 3 over the lowest 5 to 10 readings give 8.98036 to 8.98038. Without job 2's row the same fit predicted 8.83743 for D 3.0105 (read 8.837432813).
Gate (`gate.py` through gate.sh, a second unit; the file is cmp-identical to job 4's): Newton step 1 stops the run only if it cuts |F| by less than 3 times; |F| after step 2 above 1e-26 stops it before the factor. `gate.py --selftest` passes and the mutations `--mutate no3x|no1e26|step1abs|swap` each exit 1 (run 2026-12-16 08:41 UTC, from this folder; the watcher was run on planted logs and throwaway units for job 4 on 2026-12-15, the same file). `rule.py` is cmp-identical to job 4's. chain.sh, stamps.sh and gate.sh differ from job 4's only in the paths, the unit names, the state, sigma (SG) and a comment (diffs read before the start).
Units: chain-h22-1274-d3009625-dh610 (chain.sh), gate-h22-1274-d3009625-dh610 (gate.sh), stamps-h22-1274-d3009625-dh610 (stamps.sh).

Files: forecast.md, chain.sh, gate.sh, gate.py, stamps.sh, rule.py, checks.log, chk_*.log, probe_stop.txt, run.log (with /usr/bin/time -v), run (the json records), run_newton.npz, stamps.log, gate.log.

## Restart rule (t5's hc m379, as for jobs 3 and 4)

The step-2 limit stays 1e-26. If |F| after step 2 is above 1e-26 and step 2 cut it by at least 3 times, restart in `restart_s2/` from the state saved after step 2 (`run_newton.npz`, copied there with its sha256 in that README), one Newton step and the same 1e-26 gate (`gate_restart.py` as `restart_s2/gate.py`), then the factor and the rest as here. If step 2 cut by less than 3 times: a stall, stop and report, no restart. A stop after step 1 (cut under 3) is reported, no restart.

## Result (2026-12-17 01:31 UTC, main exit 0)

lam 8.9803689721487306511, gamma 0.11135399927345415615 (3 steps from sigma 8.98037, which was 1.03e-6 above lam; corrections 2.983e-07, 2.360e-15, 7.651e-22; residual max|M(lam) x| / max|x| 8.117e-29); compare step lam(after) - lam(before) +2.040e-25 (gamma -2.530e-27). Factor of M(sigma): pivots 2.43e-05 to 4.56e+03, 40,589 s of run time, printed 01:23:01 UTC 17 Dec beside job 4's factor. Newton steps: |F| 8.786e-25 -> 1.969e-27 -> 1.032e-27 (9,062 s and 9,111 s), both passed the gate. Wall 16:27:58 (run clock 59,278 s), 976% cpu, peak 3.16 GB (3,314,048 kB), unit ended 01:31:06 UTC (16:34:40 with the checks). The records are in `run`. Scored forecast: forecast.md. Raw commit: see the push after this edit.
