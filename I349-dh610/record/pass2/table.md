| id | README | command (dir) | exit | files | number printed vs quoted | wall | cpu | rss | verdict |
|---|---|---|---|---|---|---|---|---|---|
| pip_install | 2210 | `pip install .` | 1 | none named | none quoted | 1 s | 0 s | 18 MB | NOT RUN: no existing build on this machine has rustkernel (the 5 venvs under ~/Source tried) (existing build) |
| test_bindings | 2212 | `python tests/test_bindings.py` | 1 | all 1 exist | none quoted | 1 s | 0 s | 31 MB | NOT RUN: no existing build on this machine has rustkernel (the 5 venvs under ~/Source tried) (existing build) |
| gamma_compare | 353 | `cd hp && python3 gamma_compare.py data/gamma_dd.jsonl data/local/gamma_dd.jsonl` | 0 | all 2 exist | lambda-2 by powers: 5/6 MISMATCH; lambda a1: 1/1 (3.0324=3.03239); gamma a1 = lambda a1 / 4 (derived): 1/1 (0.7581=0.758055); lambda a2 (not printed by this script): not checked | 2 s | 1 s | 87 MB | FAIL: lambda-2 by powers: not printed: 2.2×10⁻⁶ (nearest printed 0.0000021, 1 digits agree) (existing build) |
| gamma_dd | 345 | `hp/gamma_dd.py` | 1 | all 2 exist | none quoted | 2 s | 1 s | 85 MB | FAIL: exit 1 (existing build) |
| gamma_m48_gap | 349 | `hp/gamma_m48_gap.py` | 1 | none named | none quoted | 1 s | 0 s | 38 MB | FAIL: exit 1 (existing build) |
| modecount_test | 583 | `hp/modecount_test.py` | 1 | none named | none quoted | 2 s | 1 s | 84 MB | FAIL: exit 1 (existing build) |
