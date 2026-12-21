# I1239-mac/rulings/pr8: PR 8's checks, newton_od and junk_subspace_o on multisolver

Machine: Nathan's MacBook Air M5 (macOS 27, Apple M5), a native NEON release build of hp. Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1239

Branch `wip/i1239-octo`, on main 6a85d7fc:
- 167bc5d0 hp: run newton_od's plain path on multisolver's ladder
- c471f156 hp: take junk_subspace_o's directions from multisolver's subspace
- 7c8a83af hp: run newton_od's junk mode on multisolver's ladder

`build.log`: the release build (`hp/build.sh` with `CARGO_PROFILE_RELEASE_STRIP=false`, under the shared cargo lock at
nice 10 with 3 jobs, 54 min, rc 0; hpkernel neon, multidouble neon; multidouble's Python package at 40c4a553, the
commit hp/pyproject.toml names). It built the tree of a work-in-progress commit, c0ba41b3. 7c8a83af differs from that
tree only in hp/newton_od_check.py, in docstrings of hp/subspace_check.py, and in doc comments of hp/src/python.rs.
The probes read two of those doc comments ("8, 8, od", "od"), and both phrases are in the built and the final text.

`predictions.md` was written before the runs, with two amendments, each written before the runs it names. `run.sh`
runs each step from hp/ of the worktree under nice 10 with the venv's python and logs its exit code in `run.out`.
The `first_*` logs are the first runs of `newton_od_check.py`, one case at a time, from the check before its line
wraps; `newton_od.log` and `mutate_offset.log` are the reruns from 7c8a83af.

## Results

| check | log | exit | result |
|---|---|---|---|
| `newton_od_check.py --threads=3` | `newton_od.log` | 0 | plain: 3 steps each, both 9.8e-60 from z* (bound 9.8e-59), ends 1.5e-108 apart; junk: 8 junk directions (sigma 1.7e-24 to 1.9e-16), 1 step each, moves along V 1.7e-35 and 3.8e-37 (bound 1.2e-33), ends 8.2e-36 apart (bound 9.0e-31) |
| `newton_od_check.py --threads=3 --mutate=offset` (control) | `mutate_offset.log` | 1 | plain: rust end 1.0e-30 from z* (bound 4.0e-61); junk: ends 9.3e-27 apart (bound 9.0e-31) |
| `subspace_check.py --threads=3` (dd, qd, od) | `subspace.log` | 0 | od sines 4.9e-16 to 1.4e-15 at k 2, 4, 6, 8, sigma rel at most 2.0e-15 (bound 1e-10) |
| `subspace_check.py --threads=3 --cases=od --mutate=lu` | `mutate_lu.log` | 1 | sines 3.2e-1 to 9.6e-1 |
| `subspace_check.py --threads=3 --cases=od --mutate=sign` | `mutate_sign.log` | 1 | sigma rel 2.0 at every checked k |
| `subspace_check.py --threads=3 --cases=od --mutate=seed` | `mutate_seed.log` | 1 | TypeError for seed None and a Generator |
| `octo_corrector.py planted RAW T129-win2/chain/anm_pin3_D180.5246.npz --threads 3 --qd 0` | `planted.log` | 0 | (a) PASS: 5 steps, od max\|F\| 4.74e-42 < 1e-40, 343 s |
| `octo_corrector.py wall RAW T129-win2/chain2/pred_pin3_D194.2746.npz --threads 3` | `wall.log` | 0 | (b) PASS: 3 steps, od max\|F\| 1.83e-41 < 1e-36, 233 s |

planted's Delta is 1.700531269818162204386381200312382442797, 1.1e-31 from #1052's k1_off (an accept-natural run).
planted and wall run ElimO, so they exercise the Python loop. Their controls `--mutate_offset qd` and `--mutate 10`
were not run here (about 3 h and 1 h of CPU on dh610's timings).

`cargo_check.log` (`cargo_check.zsh`; each crate's sources are touched first, so each check rechecks it):
`cargo check --locked --all-targets` rc 0 in hp/ and in hp/modecount_cx at 7c8a83af, and `--features python` rc 0
in hp/ at 7c8a83af, c471f156 and 167bc5d0. `pilot/cargo_check_5a691846.log` holds the same checks on the commits
before the line wraps.

`pilot/`: `dz0_probe.py` (its log is `dz0_probe.log` here) prints the first pinned correction at z*, at z* rounded to
double-double, and with Delta one ulp up. `junk_pilot.py` and its logs ran the junk case at tol_dz 1e-45:
`junk_pilot1.log` from a start that had not moved, `junk_pilot2_ulp.log` with Delta one ulp up, and
`junk_pilot3_dd.log` from the double-double start. The last two were stopped before they ended, as amendment 1
records.
