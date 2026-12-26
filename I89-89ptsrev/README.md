# I89-89ptsrev: review of the single-dimension certificates at D 175 and D 150 (#89)

Machine: macbook-air-m3. https://github.com/nmoinvaz/choptuik-large-d/issues/89

The note is `proof/A_points_review.md` and the program `solver/inner_conv/review_points_89.py`, on the code repository's
branch `wip/i89-points-review`. The centers the program reads are those of folder `I361-box4-win2`.

| files | what they are |
|---|---|
| `nkp/` | the rerun of `nk_point.py` at D 175: its log, time, saved center and the bound of every column (`d175_cols.npz`) |
| `check/` | the two runs of `review_points_89.py check`, D 175 and D 150, with the script as run (`snapshot.py`) |
| `check_first/` to `check_t120/` | earlier runs, stopped or failed while the program's own bounds were made sharper |
| `mut/` | the four mutations of `check`, each log, time and exit code |
| `est/` | the estimates of the column next to the block at lower D |
| `delta_*.log`, `delta_rc.txt` | the comparisons with the full solver's rows, and their mutation |
| `forecast.md` | the forecasts of the long runs and their scores |
| `run_*.sh` | the shell scripts that started the runs |
