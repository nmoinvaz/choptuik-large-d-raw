# I1169-dh170/bump: hp's bump to multidouble 6.8.0 (bit checks, jets size and truth, check 5)

Machine: dh170 (Linux x86-64, AVX2 i7-7700, glibc 2.44). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1169

Branch `bump/multidouble-6.8` of choptuik-large-d, commit c93191b2 on d9312649. Not merged, no PR yet.

- `run_bump.sh`: the build (low-memory recipe, unit `i1169bump`), the bit checks and the quick checks, in order. `exit_codes.txt` has one line per step.
- `build.log`, `mem.log`, `versions.txt`: the build (31:24, 8.01 GB peak) and what it built.
- `bits_ref*.log`, `bits_scaled*.log`, `bits_jets*.log`: `highm_check.py ref`, `scaled`, `jets` against the stored references in `refs/`, with the controls (tampered reference, `--mutate=kappa`). `jets` fails on 8 of 28 outputs.
- `jetsize/`: sizing the jets change. `jet_dump.py` dumps the dd, qd and (M 32) octo-double jets of the stored inputs as arrays, one dump per build (`jets_new.npz` 6.8.0, `jets_old.npz` 6.4.0); `jet_size.py` reads the two and prints the change and each build's distance from the octo-double jet, with controls (`jet_size_table.txt`). `jet_size_run1_control_flawed.txt` is the first run: its planted control used 6.4.0's jet as the base, which is BAD against the bar itself, and exited 1; the table is the rerun with the octo jet cut to four parts as the base. `synth_make.py` makes the planted-truth data it was tested on.
- `la_dd_*`, `la_selftest.log`, `fit_audit_selftest.log`, `names_check*`, `cargo_check_*`, `cx_build.log`: the other checks of the bump.
- `check_bump.log`, `det_bump.*`: `modecount_check.py --quick` and `sample_det.py` on the bump build (when present).
- `tamper_note.txt`, `ref_main_tampered.json`, `scaled_main_tampered.json`: the tampered references of the controls.
- Added 4 Dec 16:40 UTC: `check_bump.*`, `det_bump.*` and `exit_codes.txt` are complete (`modecount_check_quick 1` at check 5, `sample_det 1`); `jetsize/jet_size_table_m48.txt`, `m48_orders.txt`, `m48_where.txt` and the scripts `jet_dump_o48.py`, `m48_orders.py`, `m48_where.py` score the M 48 qd jets against the octo-double jets of `../m48o/`.
- Added 4 Dec 17:00 UTC: `tamper_t45.py`, `tamper_t45_note.txt`, `ref_T45win_tampered.json`, `bits_ref_T45win_control.log`: the control of `ref` against the T45-win reference (the one a Windows machine uses; FAIL 1 of 24, exit 1; `bits_ref_T45win.log` is the pass, 72 of 72). `check_numbers_selftest.log`: `check_numbers.py --selftest`, exit 0. `bump_commit_154aa4ea.patch` is the diff of the PR's commit (the AGENTS.md edit is fixed up into it). The build ran on the tree of `bump_pins.patch`, which differs from the commit in text only: a comment in `solver/rt/rt_mpsolve.py` and AGENTS.md prose; the pins, the Cargo files and `hp/src` are the same. The jets reference for 6.8.0 is `../jets_md680/`, the check-5 reference `../check5_md680/`.
