# I1201-sprite2: the law of Delta as D -> 3 on the rows to D 3.01125 (mm5's pipeline, rerun; blind check; truncation)

Machine: Fly sprite (Linux x86-64, python 3.14.4, numpy 2.5.4, scipy 1.18.1, python-flint 0.9.0, mpmath 1.3.0), `~/venv`, at most 4 processes under `nice -n 10`.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1201 (task of t5, 2026-12-11). Worktree `~/w1201b` at main 780432ea; the one new file there is `solver/lowd_law/summary_today.py`.
Not pushed: `inputs/` (copies of files from the raw folders I1067-dh610, I1153-mac and I1200-sprite, which hold them), `trash/` and the task text.

- `REPORT.md` the answers, every number and what it is; `CRITERIA.md` the rules, written before the fits (06:58:34 UTC; Addendum A 07:56 UTC); `CHECKS.txt` command, exit code and output of each quick check.
- `tables/` the Delta tables (`delta_table_added.csv` primary, `_current.csv`, `_sprite.csv` = the report's), `build_*.log`, `series_at_below.txt`, `series_tail_ratio.csv`.
- `R1/` reproduction of the report's real_C; `R2/{added,current}` planted runs; `R3/` blind check (stored fits of mm5 and of the report, push times, start fields, planted bias);
  `R4/{added,current}` real-data runs, decisive-D runs (`wp_*`, `withpoint_*`), summaries, logslope; `R5/` verdict-flip controls and the weighting scan (`A/`); `R6/` K scan and the Delta(3) extra-point study; `R7/` truncation study.
- `inputs/` data copied from the raw repository's origin/main (I1200-sprite, the M 512 series, the pilot predictions); treated as data only.
- `scripts/` everything written for this task (also lists the commands); `pilot/` timing pilots and the control of `controls_check.py`; `trash/` a file moved aside.
