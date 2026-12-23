# I363-circle2-sprite: the circle |x| = 12 at M = 3 by sectors, with the contour chosen by cells (#363)

Machine: Fly sprite (x86-64 Linux, 8 cores), agent t5/g, 2026-12-22 to 23. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/363
Written by solver/inner_stokes/complex_amp_rays.py, complex_amp_cells.py and complex_amp_sector.py of branch wip/i363-circle2.
The note is proof/P5_scope.md 7.12. The start records of the earlier work are in `I363-r12-sprite/`, `I363-stall-sprite/` and `I363-contour-sprite/`.

- `R12K16/sector_R12_K16_J.jsonl`: sector J of K = 16 (J = 8, 9, 10, 14, 15 were run; 11, 12, 13 were not finished). 8, 9 and 15: `complex_amp_rays.py run`
  (plain contour, ray and arc, killed at 1150 s and resumed where it did not finish). 10: the arc from the end of 9 (`go --seed=`, a chain;
  the first records are the seed's, marked "seed"). 14: the arc run backwards from the end of 15's ray (`go --rev --seed=.. --seedray`).
  Each record has the contour of the lower sum (`contour` = p0, b1, Rb, b2 of `complex_amp_cells.spec_of`) and the width of the clear band.
- `R12K16/sector_*.log`, `sector_*_chain*.log`, `sector_*_rev_*.log`, `chain_status.log`: the logs (one per run; the first log of sector 10's
  second attempt was overwritten, `old_logs/` has the rest). `rays_stalled/`: the rays of 10, 11, 12, 13 that the plain run could not finish
  (not used in the circle). `control_band/`: the control, sector 10 from arg -2.273 with `--mutate=band` (no band, no choice).
- `checks/`: the checks of the note with their logs and exit codes (`rc N` is the last line of each log; `symm*`, `join_*`, `known_*`, `c_*` for the cells
  commands, `twocont.*`, `shift_rerun.*`, `map5.log`, `planted.log`) and the shell scripts that ran the sectors (`chain*.sh`, `chainr.sh`: each run under
  20 minutes, resumed up to 4 times). `find/`: the pole finder on the two stall records (`find_a`, `find_b`) and with `--mutate=tol`. `joint/`: `join` outputs
  (`circle_*` are the lower half's points before the last run; the tables of the note are in `data/` of the main repository). `forecast.md`: written before the runs.
