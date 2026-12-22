# I1326-win2: the second echoing solution the selection rule predicts, looked for at D 1291 and 8000

Machine: win2 (the seeds: the Mac), from 2026-12-22.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326
Code: `hp/second_seed.py`, branch wip/second-solution.

- `inputs/`: the D = infinity data of each start (`second_seed.py inputs`) and the second zero's first-order solve
  (`first_order_hier.py 5 --xi1=0.19 --omega-only`). `knownB`, `secondB`: the zero moved by 1e-4 relative in A and omega.
- `seeds/`: the form-S starts and their logs. `g1291_mut.log`: K_1 dropped, which must fail.
- `second.sh`: the held solve and the releases; `verdict.py`: the issue's rules. Output in `<which>_D<D>/`.
