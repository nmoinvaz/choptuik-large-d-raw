# cx_fix: bit check of hp/modecount_cx after the multishoot 5.3.2 port, and its controls

Machine: dh170 (x86-64 Linux, Fedora). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1169 (comment of
4 Dec 2026). Branch `fix/modecount-cx`, commits a5ab4a65 (port) and 1a06989a (CI job), PR https://github.com/nmoinvaz/choptuik-large-d/pull/1172, from origin/main ae8dd49d.

What it checks: the Python module `modecount_cx` built at 90fa4f57 (the last commit where its pins agree with hp's:
multidouble 6.4.0, multishoot 5.1.0) and the module built from the fix (multishoot 5.3.2, `PeriodicLu` factors) give the
same bits on one stored state, `hp/data/modecount_state_D8.2500_M32.npz` (sha256 58a41cc43b9d35d7...), at six
lambda: 0, 0.3, -0.1, 0.3+0.2i, -0.1+1.17i, 1.7-0.5i. Per lambda five items, 30 in all: `mode_det` (hex floats of ln|det|
and arg), `test_det`, `test_det_control` (mode 2), and the SHA-256 of `mode_matrix` and of `test_matrix`.

| run | file | result |
|---|---|---|
| 90fa4f57 module | `equal_v0.json` | reference |
| fix module | `equal_fix.json` | 30 of 30 items equal `equal_v0.json` bit for bit |
| both, lambda one ulp up in each nonzero part (`--ulp`) | `equal_v0_ulp.json`, `equal_fix_ulp.json` | each differs from its unperturbed run in 25 of 30 items (the 5 at lambda 0 stay equal); the two perturbed runs equal each other in 30 of 30 |
| mutant: real-rate tangents use A, not A + lr (`test_field.rs` line 301) | `equal_mut.json` | 24 of 30 equal the fix; the 6 that differ are `test_det`, `test_det_control`, `test_matrix` at 0.3 and -0.1 |

Controls: the ulp run shows the comparison sees a one-ulp change of the input; the mutant shows it sees a change in the
ported real-rate path (`lu_t`), which is the part of `psolve_c` that the port rewrote. The complex rates use `lu_c` and
rate 0 uses `lu`, so the mutant leaves them equal, as it must. `equal_mut_compare.txt` and `compares.txt` are the compare's output
(`cx_equal.py --compare` exits 1 for the mutant and for each ulp run, 0 for v0 against the fix).

`cargo_check_main.log`: the CI command (`cargo check --locked --offline` in `hp/modecount_cx`) on origin/main ae8dd49d
exits 101 (`multishoot =5.1.0` of modecount_cx against `=5.3.2` of hp); on the fix it exits 0.

Error bars: none. Every number is a bit comparison on one state at six lambda, not a sample or an enclosure. One stored
state and six rates say nothing about other states.

Commands, from this folder (the venv is `~/Source/choptuik-1157/.venv`; `HPDIR` holds a built `modecount_cx`):

    ./run_equal.sh TAG HPDIR [--ulp]        # writes equal_TAG.json, refuses to overwrite
    python3 -I cx_equal.py --compare equal_v0.json equal_fix.json    # exit 0 only if all 30 items are equal

Sequence: `exits.txt`. `cx_equal.py` first wrote its output path relative to the hp checkout after a `chdir`; it now
takes `os.path.abspath` before the `chdir`, and the stray files were moved here.

## CI job `hp` and its controls (t5's add-on, 4 Dec 2026)

Job `hp` of `.github/workflows/build.yml` on ubuntu-latest, windows-latest and macos-latest: `cargo check --locked
--all-targets --manifest-path hp/Cargo.toml`, then `cargo check --locked` in `hp/modecount_cx`. Rust is
`dtolnay/rust-toolchain@stable` (1.100.1 on the runs below).

Controls: each is a scratch branch made from the PR's tree by `make_controls.sh` (6151528a's tree; the PR head 1a06989a
differs from it by one comment line in build.yml), changed in one place, dispatched with `gh workflow run build.yml --ref
<branch>`. All four fail the `hp` job on all three systems at the step named; the baseline passes on all three.
`ci_controls_jobs.txt` lists run, job, conclusion, failing step and job id.

| control | branch (head) | change | failing step | message (ubuntu log) |
|---|---|---|---|---|
| pin | `wip/i1169-ctl-pin` (95065afd) | hp's `Cargo.toml` multishoot pin `=5.3.2` -> `=5.3.1`, `Cargo.lock` left | Check hp | `ci_ctl_pin_ubuntu.log`: cannot update the lock file because --locked was passed |
| cxpin | `wip/i1169-ctl-cxpin` (05eb6689) | modecount_cx's multishoot back to `=5.1.0` | Check modecount_cx | `ci_ctl_cxpin_ubuntu.log`: failed to select a version for `multishoot` (`=5.1.0` against `=5.3.2`) |
| api | `wip/i1169-ctl-api` (2b00cb81) | `horizon_lus(..., Rate::ZERO)` in `hp/src/form_s.rs` with the `Rate` argument dropped | Check hp | `ci_ctl_api_ubuntu.log`: E0061 in the lib |
| apitest | `wip/i1169-ctl-apitest` (94b0ee42) | `Rate::new(lr, DD::from_f64(h))` in `hp/src/mode_tests.rs` (a `#[cfg(test)]` module) with the second argument dropped | Check hp | `ci_ctl_apitest_ubuntu.log`: E0061 in the lib test only (`mode_tests.rs:62`); plain `cargo check` passes it (checked locally), `--all-targets` does not |

Runs: probe 47331912284, pin 47331917762, cxpin 47331923062, api 47331927630, apitest 47331931919.

Debug test build probe (`wip/i1169-hp-testprobe`, ee31fca3, run 47331912284): `cargo test --no-run` on the hosted
runners, with `/usr/bin/time`. ubuntu: built in 2:57, largest process 12122416 kB (`ci_probe_ubuntu.log`; the runner has
15700 MB). macOS: built in 88 s, 1942585344 bytes max resident per `time -l` (`ci_probe_macos.log`). Windows: the probe's
machine step called `wmic`, absent from the runner (`ci_probe_windows_wmic_error.log`, exit 127), so no Windows number;
a rerun (47332168429) was cancelled on t5's order to keep `cargo check` only. Locally (dh170) the same build took 6:54
at 15.9 GB, and the run of the tests overflows the default 2 MiB test-thread stack at once. The 12.1 GB and 1.9 GB are
the largest single process of one run each, not peaks of the whole machine.

Decision (t5): `cargo check --locked --all-targets` only; `cargo test` is not in CI.
