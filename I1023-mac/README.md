# I1023-mac: the held-coordinate re-solve at D 40.02 (q held), its planted checks and controls

Machine: the coordinator's Mac (Apple silicon, 10 cores, 32 GB), runs under `nice -n 10`, at most two at once, Python
3.14.7, numpy 2.5.4, scipy 1.18.1, python-flint 0.9.0 (`/Users/nathan/venv-314`). Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1023. Design, bars and results: notes/RT_FORMULATION.md section
14.1 of the code branch `wip/i1023-held`; the code is `solver/rt/rt_held.py` at the commit in `logs/code_commit.txt`.

## Inputs (read in place from a sparse checkout of this repository)

- c: `I951-win/solves/k0c_D40_mutnorows_D40.0201_32x121.npz` (sha256 0c8f3de8...), D 40.020065, 32 x 121, K 0.
- q: `I1018-win/Q_c24.npz` (sha256 54e91230..., the same file as `I1022-win/Q_c24.npz`), rows q0 and q1 of
  `rt_angles.py --complement`. It holds no sigma_q; #1022's printed max|F| of the moved states plays that part.
- Moved starts: `I1022-win/states/c_q1_d1e-17.npz` and `c_q0_d1e-17.npz`. `rt_perturb.py` on this Mac reproduces both
  bit for bit (every key equal). `states/c_q1_d1e-16.npz` is made the same way (`--dir_k 1 --delta 1e-16`).
- U0's start: `I145-mac/fol/fol_32x121_D40.0201_32x121.npz` (sha256 a6767a7d...), #951's start for c.
- P: `P_c24.npz` (sha256 bc0fe415...), made on this Mac: the four rows of an orthonormal basis of the deep span,
  `rt_xcount.count(read_x(I1006-win/x/T1_c24.npz))['P'][:, :4]` transposed, with T1_c24's x's. q0 and q1 lie in its
  span to 4.6e-14 and 1.35e-13. `states/c_P0_d1e-17.npz` and `c_P1_d1e-17.npz` are c moved by 1e-17 along its rows 0
  and 1 (`rt_perturb.py --dir P_c24.npz --dir_k 0|1 --delta 1e-17`, `logs/perturb_P*.log`).

## Files

- `run_checks.sh WORKTREE`: selftest_same and the planted cases with their controls; `logs/<name>.log`, `.exit`, and
  `planted.jsonl`.
- `run_checks4.sh WORKTREE`: the four-hold planted cases with their controls (code at `logs/code_commit4.txt`).
- `logs/map.log`: `rt_held_map.py . I1023-mac/runs/runs.jsonl I1023-mac/P_c24.npz H4q,H5q,H1q,H2q --floor H0q`,
  run from this repository's root; `logs/map_selftest*.log` and `.exit` are its planted test and control.
- `run_rt.sh WORKTREE NAME ARGS`: one RT re-solve; `logs/NAME.log`, `.exit`, a record in `runs/runs.jsonl` and the
  returned iterate in `states/NAME.npz` (double-double with lam; rounding it to double-double raises max|F| to about
  1e-31, so the readings are the records', made from the arb iterate in memory).

## Results (2026-12-18 13:59 UTC)

Checks (`run_checks.sh`, 13:27): selftest_same exit 0 and its control halfstep exit 1; planted set 0, set
wrongdir 1, iso 0, iso delta0 1, iso_mix 0, iso2 0, as the design requires.

| run | start max abs F | end max abs G | Phi | lam | stop | reading by the bars |
|---|---|---|---|---|---|---|
| U0 | 4.453e-31 | 2.817e-49 | 2.817e-49 | | floor after step 2 | control passes |
| H0 | 6.912e-31 | 4.993e-50 | 4.993e-50 | -5.5e-58 | floor after step 2 | control passes |
| H1 (q1, 1e-17) | 2.339e-26 | 5.328e-35 | 5.328e-35 | +4.4e-50 | floor after step 2 | UNDECIDED: G not solved |
| H2 (q0, 1e-17) | 5.330e-28 | 4.555e-36 | 4.555e-36 | -6.6e-50 | floor after step 2 | UNDECIDED: G not solved |

U0 repeats #951's step to its printed digits (4.453e-31 to 2.817e-49 with 67 products) and ends 2.2e-30 from the
stored c. In H1 and H2 the second step moved 1.4e-13 and 6.9e-13 along the free deep directions and raised max abs G
to 3.0e-25 and 7.8e-24; the floor rule ended them and the best iterate (step 1) is returned. See section 14.1.

Four holds (`--q P_c24.npz --q_k all`, runs H0q to H5q, 13:43 to 13:56). Checks (`run_checks4.sh`, 13:42): set4 exit
0, set4 wrongdir 1, iso4 0, iso4 delta0 1, iso4_2 0.

| run | start | end max abs G | Phi | Phi / offset 2-norm | reading by the bars |
|---|---|---|---|---|---|
| H0q | c | 2.521e-56 | 2.508e-56 | | control passes |
| H1q | q1 at 1e-17 | 2.531e-56 | 4.121100e-50 | 1.392e-33 | SET |
| H2q | q0 at 1e-17 | 2.088e-56 | 2.872514e-50 | 9.34e-34 | SET |
| H3q | q1 at 1e-16 | 2.718e-56 | 4.121100e-49 | 1.392e-33 | ratio to H1q 9.9999998 |
| H4q | P row 0 at 1e-17 | 3.825e-56 | 1.775161e-51 | 4.38e-35 | context |
| H5q | P row 1 at 1e-17 | 2.915e-56 | 5.191571e-51 | 3.23e-34 | context |

The bars read SET (their floor is U0's 2.817e-49). The scaling is first order (each lam scales by 10 to 1.7e-8), and
the map's gains 5.07e-32, 1.54e-32, 1.54e-37, 8.73e-38 are all at least 100 times their noise, 8.6e-40. Both read an
isolated root at first order. See section 14.1.

## Coordinator's rerun (2026-12-18)

`review/H1q_t5.log` and `review/t5_rerun.jsonl`: H1q rerun on the Mac from the merged code (main c85331cf, the same
tree as the branch head 7ec02ac5), with H1q's arguments. It reproduces `logs/H1q.log` in every printed digit (4 steps,
max|G| 2.531e-56, Phi 4.121e-50, the same lam and hold), in 172 s. `--selftest_same`, `--planted set4`, `--planted
iso4` exit 0 and `--planted set4 --mutate=wrongdir` exits 1, as recorded.

## Three grids (`grids/`, the follow-up of 2026-12-18 14:13 UTC)

The held re-solve at N = 101, 121 and 141 (Nt 32), design and bars in notes/RT_FORMULATION.md 14.1.1 (code branch
`wip/i1023-held2`, commit of each step in `grids/logs/code_commit_*.txt`).
- `grids/run_rt.sh WORKTREE NAME ARGS`: one re-solve, as `run_rt.sh` but into `grids/logs`, `grids/runs/runs.jsonl`
  and `grids/states`.
- `grids/states/U0_101.npz`, `U0_141.npz`: c_101 and c_141, #145's roots refined by one unheld run.
- `grids/x/X_<N>.npz`: `rt_sigma.py c_N --rough --starts 12 --save_x` (`grids/logs/sigma_<N>.log`; the first attempt,
  stopped after one start to rerun unbuffered, is in `grids/logs/killed_buffered/`).
- `grids/run_grid.sh`, `run_grid4.sh`, `run_121.sh`, `run_tau.sh`, `lanes.sh`: the drivers, run as two lanes of one
  process each (`logs/lanes.log`). `grids/P_<N>.npz` (rt_xcount `--save_P`), `P4_<N>.npz` (its top four, the context
  of a grid with d != 4), `x/*.json` (rt_xcount), `logs/map*_<N>.log` (rt_held_map), `logs/tau_<N>.log`
  (rt_resample_res to 32 x 201), `logs/readings.log` (`rt_held_grids.py`, every reading) and `readings_noise.log`
  (its control, exit 1).

Results (2026-12-18 15:29 UTC): deep counts d = 2, 4 and 6 on 32 x 101, 121 and 141. Per grid by the bars: 101
ISOLATED (two holds), 121 ISOLATED (fresh H0 equal to H0q; q0, q1 at 3e-17 and 3e-16 met the stored map to six
digits; the seed-1024 control within factors of 1.04 to 1.69), 141 SET (2) with its two smallest gains below its
noise. Across the grids UNDECIDED (d != 4 on two grids); tau_N is at the double-double floor of the stored states.
With four holds every gain falls by rank from 101 to 121 (570 to 5500) and from 121 to 141 (63 to 880, the last two
to the noise). See notes/RT_FORMULATION.md 14.1.1.
