# diag_m435: design builds and block residuals for t5's m435 diagnosis of the design's state 0 |F| (h22 walk, chart renewal)

Machine mm5 (Mac mini M5 Pro). Issue #1153 (https://github.com/nmoinvaz/choptuik-large-d/issues/1153), order m435 of 2026-12-17; the renewal's stop is in `../renew_stop.txt`.
Nothing under `../W*` or any renew.sh file was touched. Tools: march_rn.py of choptuik-1153r (b9e24d62, renew.sh's), fblocks.py of choptuik-1153q (d069412f), venv-1274, 4 threads, nice 10.

- `forecast.md`: forecasts written before the runs, an addendum, and the scoring.
- `run_batch1.sh` (sha256 16 44758cb3778727c1): `batch1` = D1, D1b, D3; `batch2` there was not used; D2 ran from `run_batch2.sh` (sha256 16 4e03ec605baa4f1b). D4 ran from `run_D4.sh` (sha256 16 f1a15024af66edac): one solve of the W58 design npz into `D4/`. `fblocks_*.out` hold the block residuals of each npz read (D1_W19, D2_W30, D2_W40, D2_W50, W58design, W58conv, D4conv).
- `D1_W19/`: renew.sh's design command (`--at_z1`) at point 20 (W19) from its own state. `D1b_W19old/`: the old recipe (build_start.sh's flags: states of W17..W14, `--delta0 quad --hold_k 0 --z4`) with today's march_rn.py.
- `fblocks_W58design.out`: D3, the residual by block of the W58 design. `fblocks_W58conv.out`: the same tool on W58's converged state (control).
- `diag.log`: the batch's log. `results.md`: the numbers.
- `D5/` (t5 m438): `run_probe.sh` (plan-size probes of D4's state at tol_step 1e-33, 1e-35, 1e-37), `run_D5.sh` (D5a old chart W58 converged, D5b new chart D4 converged, valley replanned, no Newton call needed), `forecast.md` (scored), outputs in `D5a/`, `D5b/`; `fblocks_D5a.out`, `fblocks_D5b.out`.
