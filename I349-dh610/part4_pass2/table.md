| id | README | command (dir) | exit | files | number printed vs quoted | wall | cpu | rss | verdict |
|---|---|---|---|---|---|---|---|---|---|
| largeD_scaling | 960 | `hp/largeD_scaling.py` | 0 | none named | none quoted | 1 s | 1 s | 50 MB | OK (existing build) |
| largeD_F | 960 | `hp/largeD_F.py` | 0 | none named | D = 20: 5/5; D = 30: 5/5; D = 40: 5/5; D = 50: 5/5; D = 60: 5/5 | 3 s | 3 s | 51 MB | OK (existing build) |
| plot_wave_family | 984 | `hp/plot_wave_family.py` | 2 | all 1 exist | none quoted | 1 s | 0 s | 40 MB | FAIL: exit 2 || adapted `python3 plot_wave_family.py ../../choptuik-large-d-raw` (hp/): exit 0, none quoted, OK (existing build) |
| largeD_exponent | 1230 | `hp/largeD_exponent.py` | 0 | none named | n<G(1)>/2: 5/5; <F^2>: 5/5; shift: 5/5 | 2 s | 2 s | 51 MB | OK (existing build) |
| largeD_Fratios | 1576 | `hp/largeD_Fratios.py` | 0 | none named | ratios (|F5/F1| derived as |F3/F1||F5/F3|): 6/6 | 4 s | 4 s | 52 MB | OK (existing build) |
