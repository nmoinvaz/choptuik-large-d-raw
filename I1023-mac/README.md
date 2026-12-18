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

## Files

- `run_checks.sh WORKTREE`: selftest_same and the planted cases with their controls; `logs/<name>.log`, `.exit`, and
  `planted.jsonl`.
- `run_rt.sh WORKTREE NAME ARGS`: one RT re-solve; `logs/NAME.log`, `.exit`, a record in `runs/runs.jsonl` and the
  returned iterate in `states/NAME.npz` (double-double with lam; rounding it to double-double raises max|F| to about
  1e-31, so the readings are the records', made from the arb iterate in memory).

## Results so far (2026-12-18 13:33 UTC)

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
