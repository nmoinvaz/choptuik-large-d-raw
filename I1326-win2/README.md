# I1326-win2: the second echoing solution the selection rule predicts, looked for at D 1291 and 8000

Machine: win2 (the seeds: the Mac), from 2026-12-22.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326
Code: `hp/second_seed.py`, branch wip/second-solution.

- `inputs/`: the D = infinity data of each start (`second_seed.py inputs`) and the second zero's first-order solve
  (`first_order_hier.py 5 --xi1=0.19 --omega-only`). `knownB`, `secondB`: the zero moved by 1e-4 relative in A and omega.
- `seeds/`: the form-S starts and their logs. `g1291_mut.log`: K_1 dropped, which must fail.
- `second.sh`: the held solve and the releases; `verdict.py`: the issue's rules. Output in `<which>_D<D>/`.

Runs, in order. Table: `hp/data/second_solution.csv`; note: `notes/SECOND_SOLUTION.md`.

- `known_D1291/`, `basin_D1291/`: the control and the start moved by 4e-3 in p1. `basin_D1291_nosympy/`: a run that ended at once (no sympy).
- `second_D1291/`: the second solution at D 1291; `rls13/` harmonics 5 to 13, `tail/` 13 to 19 at M 48.
- `walk_known/`, `walk_second/`: the walk down to D 250, harmonics 5 to 13 held (freed at 896, 747 and 272.7).
- `walk2_second/`, `walk3_second/`: harmonics 5 to 13 freed at 747, 519, then 360, 300, 250. `walk2_second/D519` had not settled; the table reads `walk3_second`.
- `cond250/`, `cond250s/`: conditioning of the harmonic 11 and 13 steps at D 250, 392 terms.
- `near250/`: D 275 (430 terms), D 250 (504 terms). `near262/`: held solves at 262 and 240, not converged.
- `d275k/`: D 275 with 560 terms, D 300 with 610. `tail13/`: harmonics 15 to 19 held at extended values, no change (`D275_zero`: its control).
- `ksheld/`: held solves at 262 and 240 with a longer series, not converged.
- `h3first/`, `h13fin/`: harmonic 3 released in its own step, then 5 to 13, at D 262 and 240.
- `known_D8000/`: the control at D 8000.
- `second_D8000/`: the first try from the old start; its held solve did not converge. `second8p_D8000/`: no start (the states' layouts differ, `graft.py`).
- `second8q_D8000/` (`second8q.sh`): the second solution at D 8000 from the 1/n polynomial of the solved D. Harmonics 3 to 11 solved; harmonic 13 stopped at
  max |F| 8.3e-42 with a step left whose dDelta is -1.2e-12, so its verdict against --tol 1e-48 is FAIL. Delta 1.498134793887, good to that step.
