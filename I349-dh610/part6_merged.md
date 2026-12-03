### Reproduce

| id | command | from | exit | files | number printed vs quoted | wall | verdict |
|---|---|---|---|---|---|---|---|
| reproduce_sh | `./reproduce.sh` | . | 1 | none named | none quoted | 264 s | FAIL: exit 1; 13 checks (11 passed, 1 failed, 1 skipped), README says 14 |
| reproduce_sh_hp | `./reproduce.sh` | . | 1 | none named | none quoted | 211 s | FAIL: exit 1 [14 checks (13 passed, 1 failed, 0 skipped), README says 14] (existing build) |
| reproduce_sh_full | `--full` | . | 1 | none named | none quoted | 219 s | FAIL: exit 1; 14 checks (12 passed, 1 failed, 1 skipped), README says 15 |
| reproduce_sh_full_hp | `--full` | . | 1 | none named | none quoted | 244 s | FAIL: exit 1 [15 checks (14 passed, 1 failed, 0 skipped), README says 15] (existing build) |
| hp_build_sh | `hp/build.sh` | . | 0 | none named | none quoted | 1 s | OK (existing build) |
| states_module | `hp/states.py` | . |  | none named | none quoted |  | NOT RUN: a module the profile scripts import (where the states are read from), not a command; the README quotes no invocation |
| pip_install | `pip install .` | . | 1 | none named | none quoted | 1 s | NOT RUN: no existing build on this machine has rustkernel (the 5 venvs under ~/Source tried) (existing build) |
| cargo_test | `cargo test --release` | . |  | none named | none quoted |  | NOT RUN: cargo build: no builds on this pass (coordinator) |
| test_bindings | `python tests/test_bindings.py` | . | 1 | all exist | none quoted | 1 s | NOT RUN: no existing build on this machine has rustkernel (the 5 venvs under ~/Source tried) (existing build) |
| build_sh_main | `./build.sh main` | . |  | none named | none quoted |  | NOT RUN: build: no builds on this pass (coordinator) |
| git_clone_raw | `git clone https://github.com/nmoinvaz/choptuik-large-d-raw ../choptuik-large-d-raw` | . | 0 | all exist | none quoted | 473 s | OK |

