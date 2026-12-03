| id | README | command (dir) | exit | files | number printed vs quoted | wall | cpu | rss | verdict |
|---|---|---|---|---|---|---|---|---|---|
| formula_all | 267 | `solver/formula_all.py` | 0 | all 1 exist | D = 4: 2/2 (3.4454524=3.44545, 0.3739610=0.373961) | 1 s | 1 s | 80 MB | OK |
| rational_fit | 267 | `solver/rational_fit.py` | 0 | none named | none quoted | 5 s | 5 s | 80 MB | OK |
| plot_extrapolation | 387 | `solver/plot_extrapolation.py` | 0 | all 1 exist | none quoted | 1 s | 1 s | 81 MB | OK; regenerated, not as committed: solver/extrapolation.svg differs: 8 8 lines +/- |
| data_all | 638 | `solver/data_all.py` | 0 | none named | D = 5 f64: 1/1 (3.221701945=3.22170) | 1 s | 1 s | 77 MB | OK |
| plot_echo | 219 | `hp/plot_echo.py` | 0 | all 2 exist | none quoted | 1 s | 0 s | 35 MB | OK; regenerated, not as committed: hp/echo_shapes.svg differs: 1 1 lines +/-, hp/data/echo_shapes.csv differs: 1 1 lines +/- |
