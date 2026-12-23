# I363-s12-sprite: replay of I363-s12-mac on x86-64 Linux, the longest usable step at arg x = -1.5463, and the joined tables, #363

Machine: Fly sprite (x86-64 Linux, 8 cores), python-flint 0.9.0, under `nice -n 12`, 2026-12-23 07:41 to 07:50 UTC.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/363

Code: d161498ff of choptuik-large-d (branch wip/i363-s12).

- `jobs.txt`, `par.txt`, `par/`: 13 runs with the wanted exit code, the result and the output of each. `h030`, `h050` and `h100` are
  new: one arc step of 0.03, 0.05 and 0.1 from the last point of I363-s12-mac/walk.jsonl.
- `walknew.jsonl`: the five-point walk again.
- `jm/`: `complex_amp_sector.py join 12 16 DIR --sectors=8,9,10,11,12,14,15 --mirror=2 --wrap=<I363-r12-sprite/R12K16/sector_R12_K16_0.jsonl>`.
  `old_*`: DIR is I363-circle3-sprite/R12K16. `new_*`: the same with the five new records of I363-s12-mac/walk.jsonl added to sector 12.
