# series678 state of work (written 11:57 UTC 25 Dec)

Worktree D:/choptuik-1326ser (branch wip/i1326-series678, pushed 9994427fe + uncommitted data/conv_walk_sol{6,7}_M17_J130.csv,
conv_walk.py header). Outputs D:/choptuik-1326ser-out; raw folder I1326-series-win2 (push: bash sync_raw.sh "msg").
Run: ./run.sh NAME run/NAME.txt (T=threads); kill by cmd.exe command line *run\NAME.cmd*; cap 13:37 UTC; 30 GB, 8 threads.
t5 = nathans-macbook-air-m5-3/t5 (hc send "$(cat msg_t5.txt)"); wants format-patch of my commits at the cap.

## Results
- 6: D46 1.931096279 (M37 J118), D63 1.719281467 (M33 J118), D74 1.636290 (M17) / 1.635828 (M21); D inf 1.169526 (M17 J130).
- 7: D66 1.697945 (M37 J140, changes 3.4e-7 M, -8.8e-6 J; in data/conv_ladder.csv); second start done: ls.py from blend of 3-6 gives 1.69771752
  vs 1.69771749 at M17 J130. D74: 1.633662 (M17), 1.633621 (M21), 1.633809 (M25). D inf 1.119366 (M17).
- 8: D74, M17 J130 a 0.030: root by scripts/ls.py from states/fold_start_17_130.npz: states/ls8b_D74.npz, Delta 1.635558, A 6.1012,
  h3/A 0.1771, |R| 9.8e-14, omega 2 pi / Delta = 3.841616. Plain Newton and least squares stall at |R| 3.3e-10 (Delta 1.634483).
  t5's acceptance: M21 with |R| at the floor and Delta within 1e-3; a second start agreeing below 1e-6; profile distance from 6 and 7
  at one gauge; then M25 (29), forecast first. Then report table.

## Method that solves 8
Smallest two singular values of the column-scaled Jacobian (also in solved 6); solve R = U g, V^T D (z - z0) = t for each t,
then 2D Newton on g(t) = 0 (ls.py). Planted: 7's stalled state and 6 shifted by t = (0.2, -0.2) both come back.
