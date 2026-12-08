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
