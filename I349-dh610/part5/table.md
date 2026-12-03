| id | README | command (dir) | exit | files | number printed vs quoted | wall | cpu | rss | verdict |
|---|---|---|---|---|---|---|---|---|---|
| check_numbers_selftest | 2173 | `check_numbers.py` | 1 | none named | none quoted | 1 s | 1 s | 105 MB | NOT RUN: needs a build (hpkernel or rustkernel): second pass |
| mutation_controls | 2171 | `solver/proof/mutation_controls.py` | 0 | none named | eight versions: 1/1 (8=8) | 1 s | 0 s | 46 MB | OK |
| singularity_type | 2015 | `hp/singularity_type.py planted` (hp/) | 1 | none named | sqrt exponent: 1/1 (0.5=0.5) | 7 s | 6 s | 42 MB | FAIL: exit 1 |
| horizon_toy | 2036 | `hp/horizon_toy.py` | 0 | none named | none quoted | 1 s | 0 s | 18 MB | OK |
| plot_dropoffs | 2055 | `hp/plot_dropoffs.py` (hp/) | 1 | all 1 exist | none quoted | 1 s | 0 s | 34 MB | FAIL: exit 1 || adapted `python3 plot_dropoffs.py ../../choptuik-large-d-raw/T76` (hp/): exit 0, none quoted, OK |
| plot_gamma | 2124 | `solver/plot_gamma.py` | 0 | all 1 exist | none quoted | 1 s | 1 s | 82 MB | OK; regenerated, not as committed: solver/gamma.svg differs: 1 1 lines +/- |
| plot_modecount | 2131 | `hp/plot_modecount.py` | 0 | all 1 exist | none quoted | 1 s | 1 s | 78 MB | OK; regenerated, not as committed: hp/modecount.svg differs: 1 1 lines +/- |
| check_numbers | 2173 | `check_numbers.py` | 1 | none named | none quoted | 1 s | 1 s | 104 MB | NOT RUN: needs a build (hpkernel or rustkernel): second pass |
| track_c_fold | 2023 | `hp/track_c_fold.py` (hp/) | 1 | all 1 exist | none quoted | 1 s | 0 s | 33 MB | FAIL: exit 1 || adapted `python3 track_c_fold.py run` (hp/): exit 0, none quoted, OK |
