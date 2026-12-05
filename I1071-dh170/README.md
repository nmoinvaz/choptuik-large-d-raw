# I1071-dh170: the checks of the l = 1 stack branch wip/i1071-ell1 (quoted-number scanner, selftest and planted-check logs)

Machine: dh170 (Linux, Intel i7-7700 4 cores / 8 threads, AVX2), python 3.14.10, numpy 2.5.4, scipy 1.18.1 (OpenBLAS).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1071
Branch: `wip/i1071-ell1`, head d8e49c06 (12 commits on main ad45dc7c). Date: 5 Dec 2026 (UTC).

| file | what |
|---|---|
| `quoted_numbers.py` | scans the numbers the stack's notes quote against main's files, the stack's own non-note files and the raw folders of the cited issues; `--selftest` plants hits and misses |
| `quoted_numbers_out.json`, `quoted_numbers_report.txt` | its output (run 2, widened raw folder list); 1 decidable token not found, traced by hand (see below) |
| `run2.py`, `run2_single_thread.txt` | the selftests, planted checks and their mutation controls, one BLAS thread per job, 6 jobs at a time |
| `run_selftests.py`, `selftests_run1_oversubscribed.txt`, `planted_run1_oversubscribed.txt` | the first run, with every job on all BLAS threads (load average 40): the `ell_fastm` selftests timed out at 1200 s and `ell_b12rs` failed for want of the `ellrs` module; superseded by the single-thread run and `ell_b12rs_*` |
| `ell_b12rs_runs.txt`, `ell_b12rs_check_kc31.txt` | `ell_b12rs.py selftest` and its controls; `check` of the k_c 31 record against `I1102-mac/in/` (15010 of 15010 entries bit for bit on the avx2 `ellrs` build, both controls fail) |
| `ell_overlap_planted_default_kernels.txt`, `ell_overlap_planted_sandybridge_kernels.txt` | `ell_overlap.py planted` on this machine: P1 passes, P2 stops on an exactly zero LU pivot (`Diagonal number 120 is exactly zero`, then NaN in `lu_solve`) with the default kernels; with `OPENBLAS_CORETYPE=Sandybridge` it finishes, P1 passes, P2 fails (lambda_1 1.6e-4 from the planted 0.8, bar 1e-4) and P1b's checks are BAD; the Mac record in `I1085-*` has all three passing |
| `ell_eig_planted_hyb.txt` | `ell_eig.py planted_hyb`: P3a BAD (2.6e-5 from the exact eigenvalue), P3b OK, as `ELL_EIG.md` section 3 records |
| `check_numbers*.txt`, `check_la_sites.txt`, `err_classes_*.txt` | the repository checks on the branch head |
| `steps.tsv`, `build.sh`, `msgs/` | how the 12 commits were built (3-way merge per topic) and their messages |

The token not found by value, `matter/ELL_COLL.md` 2.2449473414, is the mean of four values of its own table
(`2.244947355895`, `2.244947329871`, `2.244947356268`, `2.244947323694`), each in `I1116-macm3/kc55d/kc55d.jsonl`
(`lam_re` 2.2449473558951647, 2.244947329871444, 2.244947356267678, 2.244947323693693); their mean is 2.244947341432
and their spread 3.26e-8.

`run2_single_thread.txt` has 32 rows: 26 as wanted, 6 `BAD` (the runner's wanted exit code against the one seen):

| row | wanted, got | reading |
|---|---|---|
| `ell_eig.py planted_ill --mutate=sizelift` | 1, 0 | the runner's expectation was wrong: `ell_eig.py` requires `sizelift` to miss P3b (`planted_hyb`), and `nolift` to fail `planted_ill` (it does) |
| `ell_eig.py planted_hyb` | 0, 1 | P3a is a recorded failure (`ELL_EIG.md` section 3); P3b passes (1.3e-10 from T0's, the table says 2.7e-11, both within the 1e-8 bar) |
| `ell_eig.py planted_hyb --mutate=nolift` | 1, 0 | not a control the note requires of `planted_hyb`; with no lift P3a is met, with the lambda-independent lift it is not |
| `ell_eigs.py planted_ill` | 0, 1 | crash: NaN, `DLASCL parameter number 4`; the same signature as the `ell_overlap` crash, whose cause (an exactly zero LU pivot) was found, but not separately traced here |
| `ell_overlap.py planted` | 0, 1 | crash, as above (default kernels) |
| `i1103_twovar.py --mutate=zeroB` | 1, 0 | the control reads from a printed line, not the exit code: main run `k_c-only geo biased ... True`, `zeroB` run `False` (`i1103_twovar_main.txt`, `i1103_twovar_zeroB.txt`, run apart because both wrote `OUT/twovar.json` in `run2`); the exit code (two-variable fit within 2 spreads) is 0 in both, so that pass criterion has no control that fails |

The quad-double horizon assessment of #1071 (its last stack) is in `qdh_assessment/`; its own README lists the files.
