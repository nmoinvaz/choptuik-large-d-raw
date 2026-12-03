| id | README | command (dir) | exit | files | number printed vs quoted | wall | cpu | rss | verdict |
|---|---|---|---|---|---|---|---|---|---|
| pip_install | 2210 | `pip install .` | 1 | none named | none quoted | 1 s | 0 s | 18 MB | NOT RUN: no existing build on this machine has rustkernel (the 5 venvs under ~/Source tried) (existing build) |
| test_bindings | 2212 | `python tests/test_bindings.py` | 1 | all 1 exist | none quoted | 1 s | 0 s | 31 MB | NOT RUN: no existing build on this machine has rustkernel (the 5 venvs under ~/Source tried) (existing build) |
| hp_build_sh | 2196 | `hp/build.sh` | 0 | none named | none quoted | 1 s | 0 s | 18 MB | OK (existing build) |
| reproduce_sh_hp | 2183 | `./reproduce.sh` | 1 | none named | none quoted | 211 s | 210 s | 125 MB | FAIL: exit 1 (existing build) |
| reproduce_sh_full_hp | 2192 | `--full` | 1 | none named | none quoted | 244 s | 244 s | 125 MB | FAIL: exit 1 (existing build) |
