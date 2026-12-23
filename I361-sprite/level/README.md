# I361-sprite/level: Lemma Z at the level L0 = c nu, direct run with the cut, family in l (10.19)

Machine: Fly sprite (x86-64 Linux, 8 cores), 2026-12-23. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361

Code: `solver/proof/route3_super.py` (modes `--crude_cache`, `--exact_fast`, `--fm_check`, `--level_run`, `--level_closed`, `--lz_level`, `--family`,
`--second_eval`, `--planted_pair`), branch `wip/i361-level`. Files: `crude351.pkl` (Crude's pointwise bounds, nu <= 351), `exf99_2910.pkl` (the exact
majorant of the orders <= 99 at L0 = 2910), `exf99_120.pkl` (the same at 120, for the planted pair), and one log per command (`*.log`; `*_mut.log`,
`lz_lzl_*.log`, `planted_pair.log` hold the controls).

`rerun/`: every command and mutation again on the merged code, one `.out` each (the three tables came back byte for byte), and B1/D at order 501 for two values of rho (`s1310.txt`, `s65.txt`; `strue.txt` with the margin D'). `forecast.md`: the forecasts and their scores.
