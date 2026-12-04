# I1169-dh170/lu: the references and checks of `highm_check.py lu` (quad- and octo-double Newton steps and LU solves), multidouble 6.8.0 and 6.4.0

Machine: dh170 (Linux x86-64, AVX2 i7-7700, glibc 2.44). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1169 (t5's order, 4 Dec 2026, part 1).

The kind `lu` is in the branch `check/lu-bits` (one commit on main c175f716). It hashes, per output, the quad-double paths at M 32 and 48 (`residual_q`, `jacobian_q`, `newton_q` dz, F and pivots, `qlu_solve` with the factors it kept) and the octo-double paths at M 32 (`residual_o`, `jacobian_o`, `newton_o`, `olu_solve`), at the stored state z_0 of the jets reference, with the stored plans, so no numpy resample and no `pow` enters. The solves J x = b and J^T x = b are for b = e_Delta and a seeded direction.

Builds: the bump build (multidouble 6.8.0, `~/Source/choptuik-1169-bump-venv`, hp c93191b2, `../jets_md680/versions.txt`) and the 6.4.0 build of #1157 (`~/Source/choptuik-1157/.venv`, main's multidouble). Inputs: `../jets_md680/jets_md680.json` and `jets_md680_inputs.npz` (M 32 and 48's plans and states; this machine's own resample is not used).

## Files

- `lu_md680.json`: the reference on 6.8.0 (31 hashes: 20 at M 32, the input, the plan, 9 quad-double and 9 octo-double outputs, and 11 at M 48, the input, the plan and 9 quad-double outputs). `lu_md640.json`: the same on 6.4.0. Both made with `highm_check.py lu --inputs=<jets_md680.json> --save=<file> --arrays=<npz>` at `--threads=2` by `run_lu_md680.sh` and `run_lu_md640.sh` (logs `lu_md680.log`, `lu_md640.log`; exit codes in `exit_codes.txt`). The logs print HEAD c175f716: the file of the run is the first of the branch's commits, before the `--skip` option and the `--save` guards were added and the commits were squashed to 6ead98ad. The default paths are unchanged by those.
- `lu_compare_md680.log` (`run_lu_compare_md680.sh`): 6.8.0 against its reference at `--threads=4`, a different thread count from the reference's. `lu_final_md680.log` (`run_lu_final_md680.sh`): the squashed head 6ead98ad against the reference, with `--skip=jacobian_o,newton_o` (23 outputs).
- `lu_mutate_md680.log` (`run_lu_mutate_md680.sh`): the control, `--mutate=norefine` (model.rs `QD_MUT_NOREFINE`, the horizon solves without their refinement), M 32 only, must fail.
- `hash_diff.py`, `hash_diff_680_vs_640.txt`: which of the 31 hashes the two builds share.
- `lu_size.py`, `lu_size_680_vs_640.txt` (log `lu_size_680_vs_640.log`): the sizes of the differences. `python3 -I lu_size.py NEW.npz OLD.npz --inputs=../jets_md680/jets_md680_inputs.npz --out=table.txt`, `--selftest` (exit 0) and `--selftest --naive` (a plain float sum in place of `math.fsum`, must exit 1: it does). The two `--arrays` npz files (541 MB each) are not in this repository: rerun the save commands with `--arrays=<file>` to make them.

## Results

| run | result |
|---|---|
| 6.8.0 against `lu_md680.json`, `--threads=4` (reference made at 2) | PASS, 31 of 31 bit-identical, exit 0 |
| 6.8.0, branch head 6ead98ad, `--skip=jacobian_o,newton_o` | PASS, 23 of 23 bit-identical, exit 0 |
| control `--mutate=norefine`, M 32 | FAIL, 16 of 20 differ (the input, the plan and the two pivot vectors are equal), exit 1: the quad-double and the octo-double outputs both fire |
| 6.4.0 against 6.8.0 (`hash_diff_680_vs_640.txt`) | 9 of 31 hashes equal (inputs, plans, pivots, `newton_q_F` and `newton_o_F` at M 32), 22 differ, including `residual_q` and `residual_o` |

Sizes of the 6.8.0 minus 6.4.0 differences and of each build's quad-double output against its own octo-double output: `lu_size_680_vs_640.txt` (units in `lu_size.py`'s docstring; every max is an exact maximum over entries). The first table gives the differences in u s, 2^-212 (quad-double) or 2^-424 (octo-double) times the largest entry of the same output. The column u S, the same unit at the state's largest entry, was added after the first table was read, because a converged residual and a Newton step are far smaller than the terms they cancel.

The reference is for a 6.8.0 build only: main (6.4.0) differs from it in 22 of 31 hashes until #1173 moves hp to 6.8.0. To run it on another machine: `cd hp && python highm_check.py lu --inputs=<raw>/I1169-dh170/jets_md680/jets_md680.json --compare=<raw>/I1169-dh170/lu/lu_md680.json`, and its control with `--mutate=norefine --Ms=32` (must exit 1). `--skip=jacobian_o,newton_o` leaves out the octo-double Jacobian and step (this machine at 2 threads, beside other jobs: 38 min for the full save, 8 min for the compare with `--skip`).
