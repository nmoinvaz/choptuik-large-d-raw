# I1232-dh370: the jump of Delta across the formula's cut from complex-D solves, against the jump the cut formula implies

Machine: dh370 (Linux, float64 numpy, one thread per job, nice 10, beside the #1231 lifts).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1232
Code: branch wip/i1232 of nmoinvaz/choptuik-large-d (off wip/i1225-complexd b6d20b1a), `solver/complexd/`:
`cut_jump.py` (step 1), `march_cut.py` (step 2 marches), `refine_c.py --dref` (the N 48 re-solve), `rho_extrap.py` (step 2's
extrapolation, pass rule, E1), `cut_scope.py` (step 3's propagation).

- `criteria.md`  the pass rules, controls and time predictions, written before any #1232 number; amendments dated at its end
- `inputs/`      the A7 coefficient files of origin/main ba27c49e (K 48 blob d274663c6, K 56 blob c005d6457), #1227's evaluator
                 `cutcont.py` (raw I1227-sprite, blob 96fef9f09), the stored #1225 states used by check S1e
- `tables/`      `step1_jump.json`: step 1's checks and the formula's jump at the 8 points
- `logs/`        `step1.log`, `step1_selftest.log` (the four controls), the pilot logs
- `scripts/`     the pilot chains (`chain_N32.sh`, `chain_N48.sh`, and `chain_N48_from10.sh`, the route's fallback)
- `march/`       the solves (jsonl and states), pushed with the pilot report

## Pilot status (2026-12-08 23:18 UTC, pushed with the pilot report)

- Step 1 (done): the formula's jump on the cut is not a usable reference (`tables/step1_jump.json`): at x = 2.9 rho_K48 = 2.17 and
  rho_K56 = -1648. E1 passes only because its band is vacuous; E1' (criteria A5) fails at 2.9 and 2.5 (`logs/step2_E1.log`).
- N 32 stopped: its march from 5+1i (`march/march_N32_cut.jsonl`, `logs/march_N32_cut.log`) reached 4.71875+1i and could not
  pass the floor rule (max|F| < 1e-7) below it: floors 9.85e-8 (4.71875), 1.12e-7 (4.70117), 1.05e-7 (4.70996) at sub-steps down to
  1/32 of the first. No N 32 state is saved at 4.71875 (the stop message said so by mistake; fixed in 7b19546b2).
- N 48 at 5+1i by re-solve: ended at maxit with max|F| 0.78 (`logs/refine_N48_5p1.log`). The fallback march from the stored
  10+1i state is running (`logs/march_N48_cut.log`, not pushed until it ends).

## Stage A (on-cut solver), state at 2026-12-09 03:31 UTC

Records: criteria.md A6-A18 (predictions written before each run; misses recorded). No on-cut result is quoted.
- N 32 at Im D 2 from 9.75 down to 5.22 (`march/march_A_N32_P2.jsonl`, `march/pts_A_N32_P2/`): stalls at about 5.16 (floor 4.5e-7 at 5.22).
- N 48 at Im D 2 from 10 (`march/march_A_N48_P2.jsonl`, floor watcher `scripts/floor_watch.py`): running.
- C1 (return to the real solution at D 5) fails for every descent from 5+1i (`march/pts_A_C1_N32`, `pts_A_C1bb_N32`, `logs/A_C1*`).
  The reverse march from the real solution up to 5+1i (`march/pts_A_C1up_N32`) follows the formula (`logs/A_C1_cr_desk.log`).
  `logs/A_nearnull.log` (singular vectors against the time shift, control `A_nearnull_control.log`), `logs/A_state_diff.log`,
  `logs/A_roots.log` (|F| on the segment between the two roots at D 5; N 48 refinements, `march/roots_real`, `roots_land40`).
- Scripts in `scripts/`; code `cr_desk.py`, `near_null.py`, `state_diff.py`, `seg_F.py` in `solver/complexd/` of wip/i1232.
