# cx_fix: bit check of hp/modecount_cx after the multishoot 5.3.2 port, and its controls

Machine: dh170 (x86-64 Linux, Fedora). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1169 (comment of
4 Dec 2026). Branch `fix/modecount-cx`, commits a5ab4a65 (port) and 01c3dd21 (CI job), from origin/main ae8dd49d.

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
