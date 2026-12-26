# I1326-1326s34: the third and fourth echoing solutions above D 1291, and their 48-point solves

Machine: dh610-fedora (20 threads, at most 5 used), from 2026-12-25.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326
Code: choptuik-large-d branch wip/i1326-s34-up.

Contents: `grid/sol3`, `grid/sol4` (sixth_grid.py solves at 48 points: states, `.npz.jsonl` rows, `.log` files with the exit code on
the last line), `pilot_z2_D1291/` and `sol3/D1500/` (staged-route pilots, superseded), `m48/`. The Jacobian caches
(`*.J.npz`, 1.3 GB, rebuilt by a rerun in 6 to 17 minutes) are not pushed.

Stopped on the coordinator's order at 2026-12-26 01:08 UTC: the kf ladders at sol 4 D 140, 250 and 519 (`grid/sol4/kf9_d140`, `kf9_d250`, `kf7_d519`), the D 1291 solves, and the shifted solves at sol 3 D 120. Ended without converging (NOT SOLVED, 200 outer steps): sol 3 D 50 kf 9 (`grid/sol3/kf`) and sol 4 D 74 kf 9 (`grid/sol4/kf`).
