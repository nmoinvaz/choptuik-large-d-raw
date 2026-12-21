# I1274-dh370/d300696875_a320_h21: gamma at D 3.00696875 on W126's stretched-grid state at M' 320 (#1302 stage 4), 21 nodes

Machine: dh370 (Fedora 45, i7-8700, 6 cores / 12 threads, 31 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274
order: t5 m524
Written 2026-12-21 (before any check line, started only on t5's GO); `forecast.md` the same. W126 is the lowest D the stretched walk has reached.

## Input

`I1302-dh610/stage4/walk/w126s4r_D3.006969_M320.npz` at raw 5bf2bd108 (`git show 5bf2bd108:<path>` into `~/Source/i1274-scratch/in_W126_a320.npz`, outside this folder). sha256 6116baf4a1c412d221e9c11599588d2b81ccb84a718bbd817b21a4b475437287, size 937,158 bytes: checked before anything ran and equal to the order's. The state stores D 3.00696875, M 320, 21 nodes, map [1.94, 0.42]. Its walk record (`I1302-dh610/stage4/walk/points.csv`, k 223): |F| 3.613e-28, margin_min 1.84e-3, 490 tilted steps.

## Build and settings

Newest build on dh370: main b97a4b18 (worktree `~/Source/i1239-ctl`, venv `~/Source/venv-i1239ctl`, built 2026-12-21 for #1239), banner `hpkernel avx2 multidouble avx2`, multidouble package 40c4a553. It is not the a256/W98 build (55e8acb2): `hp/i1274/rii.py` differs only in where mpmath's precision is set, but the kernel crates and the Taylor-step code changed (multidouble 10.4.0, multishoot 10.2.0, multisolver 0.9.2; packed scratch layout by default), so the timings are not bit-for-bit comparable with W98's. `HP_FFT_DMAT` unset, `nice -n 10`, 10 threads.
Checks (`--tilt --check_only --sigma 0 --threads 10`): `plain`, `stored` (`--plan stored`), `control` (`--mutate=chart --plan stored`); `rule.py` unchanged from W98 (go when stored is at most 1e-14 and control above 1e-10; plain is information). The guard ` M 320 map [1.94, 0.42] ... chart designed` must be on every check line. Information beside them: the `--match out` check (`check_out.sh`, 2 threads, nice 19).
Main run: `rii.py rii_a320_block <state> --tilt --storage block --plan stored --sigma 9.4951 --threads 10 --tol 1e-15 --max_it 16 --newton 1 --compare --save d300696875_a320_h21_newton.npz`, under `/usr/bin/time -v`, `nice -n 10`, `timeout 30h`.
sigma 9.4951 is t5's: a degree-3 fit of lam in W to the five stretched M' 320 rows (W56, 66, 98, 102, 106; `hp/data/gamma_stretched_lowD.csv`); degree 2 gives 9.4936, so the error bar is ±0.002 (a spread over fit degree). The same fit gives 9.4813 at W124, macm3's sigma.

Changes from `../d300784375_a320_h22/`: state, paths, build and venv, sigma, output names, ONE Newton step (`--newton 1`; at W98 two steps moved lam by 1.9e-19 against 1e-9 between M' values, and AGENTS.md's floor rule ends a run at its floor). Units: `i1274w126` (chain.sh), `i1274w126g` (gate.sh), `i1274w126t` (stamps.sh on run.log). Gate: stop the unit before the factor if Newton step 1 ends above 1e-26, else it goes on; no restart.

Stop and report at once: more than 10 iterations; |lam - 9.4951| above 0.01; any guard or stop rule firing.

Files: forecast.md, chain.sh, gate.sh, check_out.sh, rule.py, then checks.log, chk_*.log, probe_stop.txt, run.log (with /usr/bin/time -v), rii_a320_block, d300696875_a320_h21_newton.npz, stamps.log.
