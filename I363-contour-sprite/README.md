# I363-contour-sprite: singularities of the lateral sums and the contour past the third stall on |x| = 12 (#363)

Machine: Fly sprite (x86-64 Linux, 8 cores), agent t5/f, 2026-12-22. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/363
Written by solver/inner_stokes/complex_amp_sing.py of branch wip/i363-contour (the start records are in `I363-r12-sprite/`
and `I363-stall-sprite/`). The note is proof/P5_scope.md 7.11.

- `walk_ray12.*`: the ray at -pi/4 from |x| = 11.90 to 12 (`complex_amp_jac.py walk 0 --arcfrac=0.8 --xend=12`).
- `walk_f07.*`: the straight contour (arc 0.7 r1, out the real axis) from arg x = -2.548: stops at -2.4864.
- `walkc_*.jsonl|log`: the leg contour (`walkc`, leg at angle -0.1) from -2.487 to -2.184 (walkc_1 and walkc_2 and walkc_3 are
  restarts; walkc_23 joins 2 and 3; walkc_4 continues; walkc_1 was stopped by hand: it chose the leg from poles the finder missed).
- `walks_1|2|3.*`: the bulge contour (`walkc --spec=...`) from the stall record (arg -2.1031): walks_1 to -1.85, walks_2 to -1.76
  (outer radius 1.08), walks_3 from there with the outer radius 1.16.
- `sheets_*.csv|log`: the arc radii whose lateral sums agree (`sheets`); `poles_*.csv|log`: `map` runs; `shift_*`, `cmp*`, `rows_a*`:
  the moved-contour and same-root tests; `checks/`: the checks of the note with their exit codes (`rc.txt`).
- `scratch/`: the one-off scripts that wrote the pole lists (`m13*.log`) and other logs; not reviewed, not in the repository.
- `forecast.md`: written before the runs, scored after.
