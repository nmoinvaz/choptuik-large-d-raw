# I1153-dh610/nh/junk: the walk's Newton calls with the near-null centre pair removed from the step (pilot.py --junk)

Machine: dh610. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153. Order of the coordinator t5 (hc 01:43 UTC, 13 Dec 2026).
Worktree `~/Source/choptuik-1153-nh` at fcf6368e (wip/i1153-nh-hold merged with main 78031fc98; `--junk` is in pilot.py, `junk_call`).
Driver: the worktree's `hp/python/hpkernel/driver.py` through the overlay `~/Source/scratch1153/overlay` (PYTHONPATH) over the
venv's kernel (`~/Source/venv-1153`, no rebuild; its Solver has no `newton_loop` or `weak_subspace`, so the Python paths run).
The venv's installed driver is the 3 Dec copy, which has no `engine` argument; the planted check needs the new one.

| run | state | command (cwd hp/, 10 threads, nice 10) | pass |
|---|---|---|---|
| C | D 3.0184 build start (`cont384/D3.0184/c30184qs_D3.0184_M384.npz`, \|F\| 4.68e-3) | `pilot.py STATE C --tag junkC --junk 8 --junk_keep --it_max 1 --start_max 1e-2 --tol 1e-12 --floor_cut 10` | call 1: lam 1/64, max\|dz\| and \|F\| after equal the failed walk's (829.9164, 4.6026e-3) |
| A | D 3.0193 build start (`cont384/D3.0193/c30193qs_D3.0193_M384.npz`, \|F\| 4.18e-3) | same with `--junk 8 --it_max 6`, tag junkA | converges (1e-12), Delta equals 2.1947123741127874216... to 1e-12 |
| B | D 3.0184 build start | same as A, tag junkB | t5's forecast and mine in `desk_junk.md` |

The walk's builds had no `--prev` or `--prev2` (the cubic start is in the state); A 1.45e-3 and kappa 5.5 are the defaults.
`--junk_delta_max` stays at its default 1e-9: right.delta of the pair vectors in the nullvec runs of steps 3, 4, 7, 8 gives sqrt 5e-16..4.7e-11.
Forecasts and scoring: `desk_junk.md`. The checker: `junk_check.py` (`--selftest` breaks its input and must fail). The chain: `run_junk.sh`.

## C, the control (13 Dec 2026, 04:41:40 to 06:49:04 UTC, 127 min)
`junk_check.py C`: lam 1/64, max|dz| 829.9163913 and |F| after 4.602609799e-3, both equal to the failed walk's call 1 (relative 0.0); pass. The removal of 8 directions was computed and not applied (`--junk_keep`): sigma 2.6e-11, 2.6e-11, 8.4e-13, 8.4e-13, 1.2e-14, 1.1e-14, 7.7e-18, 6.4e-18, no weak direction with Delta content. The last two are the near-null pair of the nullvec runs (7.7e-18 at D 3.0184). A and B did not run here (the frontier took the machine); see desk_junk.md.


## A and B (13 Dec 2026, 12:08:20 to 16:10:05 UTC, alone, `run_junk3.sh`)
A (D 3.0193): converged in 3 calls, |F| 1.83e-16, Delta 2.1947123741127874, 1.59e-16 from the stored converged value; `junk_check.py A` pass; 7343 s. B (D 3.0184, the case the walk failed at its first call, lam 1/64): converged in 3 calls, |F| 9.64e-17, Delta 2.183457742196045 (50 digits in `B/junkB_D3.0184_M384.json`); 7161 s. At every call the removal takes the 8 directions of sigma 2.6e-11 to 4e-18 (B) and 1.9e-10 to 2.1e-16 (A) out of the step and the step has lam 1 (B call 1: max|dz| 829.9 -> 0.088). Each call costs 2350 to 2420 s at M 384, 10 threads, alone on venv-1153. Forecasts and scoring: `desk_junk.md`.
