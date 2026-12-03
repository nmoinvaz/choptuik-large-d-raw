# I1161-mac: harmonic tables, moved/held flags and extrapolation tests for #1161

Machine: the Mac (helper t5d). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1161

- `harmonics_vs_D_k23.csv`, `harmonics_vs_D_k23.log`, `harmonics_vs_D_k23_limit.csv`: `hp/harmonics_vs_D.py --kmax=23` on the 22 ladder records' final states
  (`I1098-mac-a/ladder_records`). The k <= 17 value strings equal `hp/data/harmonics_vs_D.csv` in all 396 cases. k = 23 is zero in every state but D 300.
- `moved_flags.csv`: which far-point harmonics were moved by a Newton step and which are the patch's own values (`hp/moved_flags.py`).
- `planted_extrap.csv`, `planted_extrap.log`: the planted test of `hp/extrap_tail.py` (step 1; exit 2 = checks pass, part B2 has misses).
  `planted_extrap_mutate.csv` is the `--mutate` control (exit 1, as it must).

Reproduce the planted test from a checkout of `wip/i1161-extrap-start`, with this repository cloned beside it (`../choptuik-large-d-raw`):

    cd hp && python3 extrap_tail.py planted --k23=../../choptuik-large-d-raw/I1161-mac/harmonics_vs_D_k23.csv \
        --main=data/harmonics_vs_D.csv --main_limit=data/harmonics_vs_D_limit.csv \
        --flags=../../choptuik-large-d-raw/I1161-mac/moved_flags.csv --out=<scratch dir>
- `extrap_predictions.csv`, `extrap_estimators.csv`, `extrap_predict.log`: step 2 of `hp/extrap_tail.py predict` (stated predictions at D 32000
  and D 100000, the held-out tables, and the retro run of every moved far row from the pool below it). `pred_tables.py` turns the CSV into the
  tables posted on #1161.
- `outers_saved.log`, `outers_saved_table.csv`, `outers_saved_mutate.log`, `i1161_start_error.svg`: step 3 (`hp/outers_saved.py`, graph by `hp/plot_start_error.py`):
  the gain G of the h15 and h17 stages, the step or skip of each stage with the patch start and the extrapolated start, the break-even start error.
  `outers_saved_mutate.log` is the `--mutate` control (exit 1, as it must). `live_0703/` holds the D 32000 and D 100000 rls.log reads of 2026-12-03 07:09 UTC.

Reproduce step 3 from a checkout of `wip/i1161-extrap-start`, with this repository and the #1146 folder (`I1146-mac/`) beside it:

    cd hp && R=../../choptuik-large-d-raw && python3 outers_saved.py run --shifts=$R/I1146-mac/far_shifts.csv \
        --live=$R/I1146-mac/live_0203b/far_shifts_D50000_0203b.csv --moved=$R/I1161-mac/moved_flags.csv \
        --csv=$R/I1161-mac/harmonics_vs_D_k23.csv --csv=data/harmonics_vs_D.csv --pred=$R/I1161-mac/extrap_predictions.csv \
        --rls32=$R/I1161-mac/live_0703/d32000_tail_rls.log --rls=32000:$R/I1161-mac/live_0703/d32000_tail_rls.log \
        --rls=100000:$R/I1161-mac/live_0703/d100000_tail_rls.log --rls=50000:$R/I1146-mac/live_0203b/D50000_live_0203b/rls.log --out=table.csv
