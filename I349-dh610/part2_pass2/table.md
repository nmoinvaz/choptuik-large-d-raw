| id | README | command (dir) | exit | files | number printed vs quoted | wall | cpu | rss | verdict |
|---|---|---|---|---|---|---|---|---|---|
| gamma_compare | 353 | `cd hp && python3 gamma_compare.py data/gamma_dd.jsonl data/local/gamma_dd.jsonl` | 0 | all 2 exist | lambda-2 by powers: 5/6 MISMATCH; lambda a1: 1/1 (3.0324=3.03239); gamma a1 = lambda a1 / 4 (derived): 1/1 (0.7581=0.758055); lambda a2 (not printed by this script): not checked | 2 s | 2 s | 85 MB | FAIL: lambda-2 by powers: not printed: 2.2×10⁻⁶ (nearest printed 0.0000021, 1 digits agree) (existing build) |
| eeg20 | 721 | `solver/eeg20/` | 0 | none named | ratio: 2/2 (0.98=0.98776, 1.06=1.0569) | 2 s | 2 s | 50 MB | OK (existing build) |
| tilt | 721 | `solver/eeg20/` | 0 | none named | measured/predicted at x = 1 (derived): 4/4 (0.69=0.70, 0.78=0.778354, 0.84=0.843050, 0.88=0.877706) | 1 s | 1 s | 50 MB | OK (existing build) |
| maxc | 721 | `solver/eeg20/` | 0 | none named | ratio: 2/2 (0.36=0.3572, 0.86=0.8570) | 2 s | 2 s | 50 MB | OK (existing build) |
| gamma_dd | 345 | `hp/gamma_dd.py` | 1 | all 2 exist | none quoted | 2 s | 1 s | 85 MB | FAIL: exit 1 (existing build) |
| gamma_m48_gap | 349 | `hp/gamma_m48_gap.py` | 1 | none named | none quoted | 1 s | 0 s | 38 MB | FAIL: exit 1 (existing build) |
| modecount_test | 583 | `hp/modecount_test.py` | 1 | none named | none quoted | 1 s | 1 s | 85 MB | FAIL: exit 1 (existing build) |
| dd_D5 | 635 | `hp/compare/dd_D5.py` | 0 | all 1 exist | D = 5: 2/2 (3.22170194461806=3.22170, 3.22170194462672=3.22170) | 80 s | 1058 s | 377 MB | OK (existing build) |
