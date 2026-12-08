# I1232-dh370: the jump of Delta across the formula's cut from complex-D solves, against the jump the cut formula implies

Machine: dh370 (Linux, float64 numpy, one thread per job, nice 10, beside the #1231 lifts).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1232
Code: branch wip/i1232 of nmoinvaz/choptuik-large-d (off wip/i1225-complexd b6d20b1a), `solver/complexd/`:
`cut_jump.py` (step 1), `march_cut.py` (step 2 marches), `refine_c.py --dref` (the N 48 re-solve).

- `criteria.md`  the pass rules, controls and time predictions, written before any #1232 number; amendments dated at its end
- `inputs/`      the A7 coefficient files of origin/main ba27c49e (K 48 blob d274663c6, K 56 blob c005d6457), #1227's evaluator
                 `cutcont.py` (raw I1227-sprite, blob 96fef9f09), the stored #1225 states used by check S1e
- `tables/`      `step1_jump.json`: step 1's checks and the formula's jump at the 8 points
- `logs/`        `step1.log`, `step1_selftest.log` (the four controls), the pilot logs
- `scripts/`     the two pilot chains (`chain_N32.sh`, `chain_N48.sh`)
- `march/`       the solves (jsonl and states), pushed with the pilot report
