# I1187-dh170: planted-check runs of the l = 1 stack on x86 OpenBLAS, one thread (#1187)

Machine: dh170, Linux x86-64, Intel i7-7700, numpy 2.5.4, scipy 1.18.1 (OpenBLAS), `OPENBLAS_NUM_THREADS=1`, venv `choptuik-1169-bump-venv`. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1187

Code: branch `wip/i1187` of the code repository, from main b546a084; head 01a8fa09 (67173a26 twovar, 038f8898 ell_overlap, 01a8fa09 ell_eigs). The `ell_eigs_before/` runs are on b546a084's code, `ell_overlap/` and `twovar/` on 038f8898 and 67173a26, `ell_eigs_after/` on 01a8fa09. Kernels are forced with `OPENBLAS_CORETYPE`; the i7-7700's own is Haswell (`default`), so Haswell and default are one kernel. SkylakeX does not run here.

| folder | what it holds |
|---|---|
| `twovar/` | `i1103_twovar.py` main (exit 0) and `--mutate=zeroB` (exit 1), `exit_codes.txt` |
| `ell_overlap/` | `ell_overlap.py planted` plain and the controls `border`, `trans`, `vec` on six kernel runs, `exit_codes.txt`; `junk_scan.txt` (junk size against kernel verdict); `lam1_deviation.txt` (lambda_1 error of each case) |
| `ell_eig/` | `ell_eig.py planted_ill` (the lifted P2) plain and `--mutate=nolift` on six kernel runs |
| `ell_eigs_before/` | `ell_eigs.py planted_ill` plain and `--lift` on main's code, six kernel runs |
| `ell_eigs_after/` | the same on 01a8fa09 (the `converged` flag a plain bool), and `--lift --mutate=nolift`; `exit_codes_*.txt` per variant |
| `checks/` | `check_numbers.py` (2461 of 2461 on the b546a084 base) and `--selftest` (all exit 0) on wip/i1187 |

The Mac's runs of `ell_eigs.py planted_ill` are in `I1187-mac/`.
