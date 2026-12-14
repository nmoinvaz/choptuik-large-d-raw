# d31090625_m320: gamma at D 3.01090625, M 320, by residual inverse iteration (rii.py) on mm5's converged tilted state

Machine: mm5 (macmini-m5-pro, 18 cores, 48 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274
Order: t5 (nathans-macbook-air-m5-3/t5), hc at 00:12 UTC on 2026-12-14: gamma at the new lowest D, on the 10 threads of
D3.010875h's pilot as soon as it stops. Same recipe as macm3's `I1274-macm3/d3109375_m320/`.

Written 2026-12-14 00:15 UTC, before the run. `forecast.md` in this folder was written at the same time and before any line of the checks.

## Input

`I1153-mm5/frontier/D3.01090625cg/nh31090625cgr_D3.010906_M320.npz` (the replanned state of the D 3.01090625 walk, #1153).

- sha256 779f76758cf97ae9d53ead69a3c78280d1b4d24c88862fcea4e7b21a48e8c4a8 (970310 bytes)
- D 3.01090625 (the file name rounds it to 6 decimals), M 320, tilted chart, 2431 tilted steps, max |F| 6.27e-29 at the
  residual floor (calls 1 to 6 of the walk, raw I1153-mm5 `frontier/D3.01090625cg/`).

## Tool

`hp/i1274/rii.py` from the worktree `choptuik-1153m` (main 449a5924), venv-1274, `nice -n 10`, `timeout 48h`, through
`jobm3.sh` (the launcher of `job3.sh` with that worktree; no code changed). `rii.py`, `tilt_det.py` and
`tilt_newton.py` are byte-identical to the copies in `choptuik-1274` (8259d1c4) that made the other mm5 jobs.

- sigma 8.773959193417163: t5's parabola of the table's lambda at D 3.011, 3.015 and 3.02, evaluated at 3.01090625.
  The same parabola gives 8.7694 at 3.0109375, macm3's sigma.
- `--match` is the default `valley` (`--match out` fails with pivots of 1e17).
- Flags of the main run: `--tilt --storage block --threads 10 --tol 1e-15 --max_it 16 --newton 2 --compare --save
  nh31090625cgr_D3.010906_M320_newton.npz`.

## Run plan (chain.sh)

1. Wait for the pilot with `--tag nh310875h` (D3.010875h) to stop.
2. Chart checks, each `--check_only --sigma 0`: plain, `--mutate=chart` (the control) and `--plan stored`, into
   `checks.log`.
3. Stop rule: plain chart |F| above 1e-14, or a control with |F| not above 1e-10, stops the chain before the main run.
   It is evaluated by the chain and written to `probe_stop.txt`.
4. The main run `rii_m320_block`.

## Files

- `forecast.md`: the forecast, before the run. `chain.sh`, `probe_stop.txt`: the chain and its notes.
- `checks.log`, `chk_*.log`: the three chart checks. `rii_m320_block.log`: the main run.
- `nh31090625cgr_D3.010906_M320_newton.npz`: the state after the 2 Newton steps (if the run reaches them).

Note (2026-12-14 00:57 UTC): t5 had `hp/i1153/fblocks.py` (main 8b0eae05a) put into the worktree `choptuik-1153m`, staged as an added file.
It is imported by nothing the run uses (`rii.py`, `tilt_det.py`, `tilt_newton.py` are unchanged); the worktree HEAD stays 449a5924.

## Note on the input (2026-12-14 04:54 UTC)

This job's input is the 21-node solution at D 3.01090625. The 22-node solution of h22 (`I1153-mm5/frontier/h22/F/`) has Delta 2.0788489955216160626105839746405675896868180412162, which is -1.2517360776e-6 from the 21-node Delta. The lam found here belongs to the 21-node row.

## Result (2026-12-14 05:57 UTC)

`lam 8.7745424595647638298`, `gamma 0.11396605630529960988`, max|M(lam)x|/max|x| 1.160e-23, 5 iterations to tol 1e-15, `--compare` shift in lam +2.707e-21 (gamma -3.516e-23). Exit code 0, wall 19,687 s (factor 14,767 s), maximum resident set 3.736 GB, 10 threads, 21 nodes. Scored in `forecast.md`. Log `rii_m320_block.log`, records `rii_m320_block`, saved state `nh31090625cgr_D3.010906_M320_newton.npz`.
