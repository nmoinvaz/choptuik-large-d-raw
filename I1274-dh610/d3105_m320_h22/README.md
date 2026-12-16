# I1274-dh610/d3105_m320_h22: gamma at D 3.0105, M 320, by residual inverse iteration (rii.py) on mm5's 22-node walk state W13 (#1153 h22)

Machine: dh610 (Fedora 45, i7-12700, 12 cores / 20 threads, 62 GB), beside the first gamma reading `d3108125_m320_h22` (rii.py pid 2755000, 10 threads, left alone). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274 (runner t2t).
Order: t5 (nathans-macbook-air-m5-3/t5), hc m375, 2026-12-15 15:15 UTC: the recipe of `d3108125_m320_h22/` (rule.py copied unchanged; chain.sh, gate.sh and stamps.sh changed only in the state, D, sigma, paths and the unit names) with the input, the folder names, sigma and the units changed; the ten threads of the stopped #1153 ladder go to this job.
Written 2026-12-15 15:17 UTC by t2t, before any check line; `forecast.md` the same.

## Input

`I1153-mm5/frontier/h22/W13/nh3105h22w_D3.0105_M320.npz` at raw a8f338569 (`git show a8f338569:<path>` from a clone of the raw repository into the work dir, no checkout of a live clone; git blob 451e5923e70159f6ec956c299795e288e08032d6).
sha256 ad0849b82c636d99020155303cafea28b5dfa92fcd99fa291850ab7c9d05079f, 1,016,270 bytes (copy in the work dir: `~/Source/i1274-dh610-work/states/nh3105h22w.npz`, cmp equal to the fetch).
From its json and log in the same raw commit: D 3.0105, M 320, 22 nodes (21 segments), 5691 plan steps in all, 2431 of them tilted in the valley segment (segment 6), the stored plan used (its own plan has 1831), Delta 2.0725114180757750, converged, |F| 7.73e-29 (max abs F, the file's own), tol 1e-26; mm5's run: 1 Newton call and 7 chords, 2507 s, 10 threads, peak 1816 MB, hp rev d069412f. The checks below print the |F| of this machine's kernel.

## Build and settings

As `d3108125_m320_h22/`: scripts (`hp/i1274/rii.py`) from main a7141fb1, worktree `~/Source/choptuik-1274-h22` (detached, unchanged); kernel venv `~/Source/venv-1284`, hpkernel 0.1.0 (avx2, the `.so` of 12:23 UTC 14 Dec, unchanged). `nice -n 10`, `timeout 48h` on the main run, 10 threads.
Checks (`--tilt --check_only --sigma 0 --threads 10`): `plain`, `stored` (`--plan stored`), `control` (`--mutate=chart --plan stored`); then `rule.py` (go: stored at most 1e-14 and control above 1e-10; plain is information). A no-go stops the chain, so the main run does not start.
Main run: `rii.py run <state> --tilt --storage block --plan stored --sigma 8.8374 --threads 10 --tol 1e-15 --max_it 16 --newton 2 --compare --save run_newton.npz`.
sigma 8.8374 (t5): lambda at 3.0105 is not measured; a quadratic in (ln(D-3), ln lambda) over the lowest 6 M 320 readings gives 8.83743, and degrees 2 and 3 over the lowest 5 to 10 readings give 8.8373 to 8.8375.
Gate (gate.sh, a second unit): after each Newton line, max abs F above 1e-26 stops the run before the factor.
Units: chain-h22-1274-d3105-dh610 (chain.sh), gate-h22-1274-d3105-dh610 (gate.sh), stamps-h22-1274-d3105-dh610 (stamps.sh).

Files: forecast.md, chain.sh, gate.sh, stamps.sh, rule.py, checks.log, chk_*.log, probe_stop.txt, run.log (with /usr/bin/time -v), run (the json records), run_newton.npz, stamps.log, gate.log.

## Result (2026-12-16 07:50 UTC, main exit 0)

lam 8.837432812940322514550514, gamma 0.1131550328208139111568825 (4 steps from sigma 8.8374, which was 3.28e-5 below lam; residual max|M(lam) x| / max|x| 1.277e-27); compare step lam(after) - lam(before) -4.132e-24 (gamma +5.290e-26). Factor of M(sigma): pivots 2.84e-05 to 1.44e+03, 44,003 s of run time, printed 07:14:11 UTC. Wall 16:29:48 (run clock 59,388 s), peak 3.27 GB (3,274,932 kB). The records are in `run`. Scored forecast: forecast.md. Raw commit: see the push after this edit.
