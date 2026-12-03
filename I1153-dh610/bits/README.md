# I1153-dh610/bits: native build of feat/i1153-tilt at 448c64b8 and its tilt-off bit checks

Machine: dh610 (Fedora, i7-12700, AVX2). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153
(task comment 7382595304). Worktree `~/Source/choptuik-1153` at 448c64b887b88e44becde0620fb561470ae6cc47, venv
`~/Source/venv-1153` (Python 3.14.10, python-flint 0.9.0), rustc 1.99.1, `hp/build.sh` run as systemd unit
`i1153-build` under `nice -n 10`. The tilt is off in every check (`Solver.set_tilt` is never called).

| step | command (from `hp/`, under `nice -n 10`) | exit | wall |
|---|---|---|---|
| build | `./build.sh` | 0 | 31.7 min (cargo 30m40s), start 15:08:58 UTC |
| ref | `highm_check.py ref --compare=T81/ref_main.json --Ms=48,64,80` | 0 | 1 min 9 s |
| scaled | `highm_check.py scaled --compare=T81/scaled_main.json` | 0 | 8 min 55 s |
| jets | `highm_check.py jets --compare=anm-mac/jets_inputs/jets_inputs.json` | 0 | 2 min 26 s |
| jets control | the same with `--mutate=kappa` | 1 (must fail) | 2 min 10 s |

- ref: PASS, 72 outputs bit-identical. scaled: PASS, its own wrong-scale control fires. jets: PASS, 28 outputs
  bit-identical. Control: 28 of 28 outputs differ.
- `kernel.txt`: `hpkernel` and `multidouble` load from `venv-1153`, both `avx2`. multidouble Python package at
  372709037a16909a23686d0f53b80f43eb550147 (6.4.0), multishoot 5.1.0.
- Build memory: the unit's cgroup `MemoryCurrent`, sampled every 30 s, peaked at 7.3 GiB. The samples can miss
  the link step's peak, so this is a lower bound, not the build's peak.
- `checks_rc.txt` holds the exit codes with UTC stamps, `build_start.txt` the build's start. References come from
  the raw clone's `T81/` and `anm-mac/jets_inputs/`.
