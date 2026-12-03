### Limits and open problems

| id | command | from | exit | files | number printed vs quoted | wall | verdict |
|---|---|---|---|---|---|---|---|
| singularity_type | `hp/singularity_type.py planted` | hp | 1 | none named | sqrt exponent: 1/1 | 7 s | FAIL: exit 1 |
| track_c_fold | `hp/track_c_fold.py` | hp | 1 | all exist | none quoted | 1 s | FAIL: exit 1. Adapted `python3 track_c_fold.py run` from hp/: exit 0, OK |
| horizon_toy | `hp/horizon_toy.py` | . | 0 | none named | none quoted | 1 s | OK |
| plot_dropoffs | `hp/plot_dropoffs.py` | hp | 1 | all exist | none quoted | 1 s | FAIL: exit 1. Adapted `python3 plot_dropoffs.py ../../choptuik-large-d-raw/T76` from hp/: exit 0, OK |
| plot_gamma | `solver/plot_gamma.py` | . | 0 | all exist | none quoted | 1 s | OK; the regenerated file differs from the committed one: solver/gamma.svg |
| plot_modecount | `hp/plot_modecount.py` | . | 0 | all exist | none quoted | 1 s | OK; the regenerated file differs from the committed one: hp/modecount.svg |

### Computations and checks

| id | command | from | exit | files | number printed vs quoted | wall | verdict |
|---|---|---|---|---|---|---|---|
| mutation_controls | `solver/proof/mutation_controls.py` | . | 0 | none named | eight versions: 1/1 | 1 s | OK |
| check_numbers_selftest | `check_numbers.py` | . | 0 | none named | none quoted | 26 s | OK (existing build) |
| check_numbers | `check_numbers.py` | . | 0 | none named | none quoted | 47 s | OK (existing build) |

