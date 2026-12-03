| id | README | command (dir) | exit | files | number printed vs quoted | wall | cpu | rss | verdict |
|---|---|---|---|---|---|---|---|---|---|
| git_clone_raw | 2228 | `git clone https://github.com/nmoinvaz/choptuik-large-d-raw ../choptuik-large-d-raw` | 0 | all 1 exist | none quoted | 473 s |  |  | OK |
| pip_install | 2210 | `pip install .` |  | none named | none quoted |  |  |  | NOT RUN: build: no builds on this pass (coordinator) |
| cargo_test | 2211 | `cargo test --release` |  | none named | none quoted |  |  |  | NOT RUN: cargo build: no builds on this pass (coordinator) |
| test_bindings | 2212 | `python tests/test_bindings.py` (tests/) | 1 | all 1 exist | none quoted | 1 s | 0 s | 31 MB | NOT RUN: needs a build (hpkernel or rustkernel): second pass |
| build_sh_main | 2213 | `./build.sh main` |  | none named | none quoted |  |  |  | NOT RUN: build: no builds on this pass (coordinator) |
| hp_build_sh | 2196 | `hp/build.sh` |  | none named | none quoted |  |  |  | NOT RUN: build: no builds on this pass (coordinator) |
| states_module | 2199 | `hp/states.py` |  | none named | none quoted |  |  |  | NOT RUN: a module the profile scripts import (where the states are read from), not a command; the README quotes no invocation |
| reproduce_sh | 2183 | `./reproduce.sh` | 1 | none named | none quoted | 264 s | 263 s | 114 MB | FAIL: exit 1; 13 checks (11 passed, 1 failed, 1 skipped), README says 14 |
| reproduce_sh_full | 2192 | `--full` | 1 | none named | none quoted | 219 s | 219 s | 102 MB | FAIL: exit 1; 14 checks (12 passed, 1 failed, 1 skipped), README says 15 |
| reproduce_sh_hp | 2183 | `./reproduce.sh` |  | none named | none quoted |  |  |  | NOT RUN: needs an existing hpkernel build: second pass (the checks on saved solutions) |
| reproduce_sh_full_hp | 2192 | `--full` |  | none named | none quoted |  |  |  | NOT RUN: needs an existing hpkernel build: second pass (the checks on saved solutions) |
