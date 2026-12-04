# I1158-dh170/notrepro verdict: the audit's 11 "not reproducible" files

Branch `wip/i1158-notrepro` = 17a28da4, two commits on origin/main 640c3ee6 (main has moved to 1be4f911 since; the branch merges
clean, `git merge-tree`). Worktree `~/Source/choptuik-1158nr`. Run on dh170 (Linux x86-64, python 3.14.10, numpy 2.5.4,
python-flint 0.9.0), 4 Dec 2026, `nice -n 10`, `OPENBLAS_NUM_THREADS=1`, one process per job, at most 4 at once.
Criteria are in `README.md`, written before the refine reruns. Report = #1158's newest comment.

## Verdict

By the README's rule a command is *found* only if its rerun passes. Six of the 11 files pass, so their commands are found. Three
(the two M3_b files and the M5 plan log) have a candidate command whose rerun differs; they keep their rows, which say why. The
two b3 logs have no command and are recomputed from stored data.

| file | command found in | rerun at main | row in |
|---|---|---|---|
| `logs/A_M_refine_M3_c.log` | JSON `history[0].p_in`, `iters`, `modes` (and step5_inventory.py's `refine_test`) | **equal** (log, stdout) | A_M.md §8 |
| `logs/A_M_refine_M5_a.log` | same | **equal** | A_M.md §8 |
| `logs/A_M_refine_M5_b.log` | same | **equal** | A_M.md §8 |
| `logs/A_M_refine_M5_c.log` | same, and A_M.md §8 (`--mixed`) | **equal** | A_M.md §8 |
| `logs/A_M_refine_M5_d.log` | same | **equal** | A_M.md §8 |
| `logs/A_M_plan_M3.log` | the centre `A_M_refine_M3_c.json` (the other two M3 centres give different text) | **equal byte for byte** | A_M.md §8 |
| `logs/A_M_plan_M5_it0.log` | candidate: the centre `A_M_refine_M5_a.json` (8 of 10 lines equal; the other three M5 centres differ in 4) | **differs in 2 lines**: S 1.621, 0.123 (stored 5.454, 0.248), condition lines | A_M.md §8 |
| `logs/A_M_refine_M3_b.log`, `_b_stdout.log` | candidate: same recipe | **differs**: \|g\| 8.364e-11 and 4.4e-21 (stored 1.474e-10, 1.384e-10) | A_M.md §8 |
| `b3_ball_radii.log` | none recorded | not rerun; **recomputed** from the stored `b3_outer_*.json`: all 3 lines equal | B3_borel.md §5.3 |
| `b3_roottest_M3_x1.log` | none recorded | not rerun; **recomputed**: all 3 lines equal | B3_borel.md §5.3 |

The `_stdout.log` files of M3_c and M5_a–d (not among the 11) are equal too.

## Findings that are not "equal"

**1. `A_M_plan_M5_it0.log`'s Schur complement is float64 noise.** `plan` forms S from a float64 inverse of a block of condition
1e15. The same stored `Dg` gives four answers under four OpenBLAS kernels (`plan/coretype_M5_a_S.txt`):

| kernel | S singular values |
|---|---|
| stored log | 5.454, 0.248 |
| default and Haswell (this machine) | 1.621, 0.123 |
| Prescott | 4.99, 0.15 |
| Nehalem | 2.916, 0.171 |
| exact, arb at 300 bits, from the float64 `Dg` | 0.38255, 0.20364 (ball radius 1.4e-66) |

The exact path was checked on a planted matrix (`plan_exact_planted.txt`): the outer block of the real M = 5 `Dg` replaced so
that S is [0.41513878, 0.23486122]; the exact path returns [0.41513599, 0.23486205] (3e-6 off) and the float64 path
[1.6435, 0.1562]. S formed from the stored 20-digit strings has a ball radius of 2.5e4 (the strings are rounded and S cancels 1e15),
so only the S of the float64 matrix, the one `plan` reads, is a sharp number; the two midpoints agree to the fifth digit
(0.38254, 0.38255). For M = 3 all three paths agree (0.4433106, 0.23763844). `A_M.md` quotes the stored value in two places (the table in §2 and the Structure paragraph of §6.3).
**I did not requote it** (the order: no certificate output may change); the §8 row says so. The stored 5.454 is 14 times the
exact 0.3825. It is a printed structure number in the note; I did not check whether anything else uses 5.45.
Proposed fix, same as the m2la one: `la.matmul` and `la.inv` (arb) in `plan` and requote 5.45, 0.248 as 0.383, 0.204.

**2. `A_M_refine_M3_b.log` is a record of an earlier stepper.** Same start as M3_c (`p_in` equal in the two JSON), same `steps` [109, 63, 21],
but \|g\| at the start is 1.474e-10 in the stored log and 8.364e-11 at main; the stored second iteration is 1.384e-10 (no
convergence) against 4.4e-21. `A_M.md` §2 documents the cause: the second version of the stepper accumulated t in double
precision, leaving a noise floor of 1.4e-10 in J₃ and stalling the outer steps at 3–4e-13 (stored outer step 4.08e-13). Main's
stepper puts t on the exact grid 2⁻⁴⁰ℤ. dh370's step-5 run F3 (`I1159-dh370/step5-F3`, commit 2ab9d5f4, not an ancestor of main;
`certify_M.py` and `certify_M_lohner.py` are identical at the two commits) gives the same text as my rerun
(`refine/compare_f3.txt`, 6 of 6 equal). I did not reproduce the second version of the stepper: git has `certify_M.py` from one
squashed commit on (550b8a4f), so the cause is the note's, not shown here.

**3. JSON of the non-mixed centres.** M3_c, M5_a and M5_b reruns equal the stored JSON in every shared leaf and add 27, 13 and 13
leaves (`mixed`, `g_mixed`, `full_step_xi1` in each `history` entry). By the criterion as written ("zero differing leaves") these
three JSON files do not pass; the cause is the added keys alone. The JSON are not on the audit's list. M5_c and M5_d (mixed)
JSON are equal. M3_b JSON differs in 76 shared leaves (finding 2).

## Criteria against results

| criterion | result |
|---|---|
| (a) stored log against itself equal | equal (`refine/selftest.txt`) |
| (b) one `p_out` digit changed differs | differs |
| (c) one `Dg` digit changed in the JSON differs | differs |
| (d) wrong start (`--p` with 1e-12 added to p[0]) in a short M = 3 run reproduces neither log nor JSON | \|g\| 1.486e-6 against 1.474e-10 (M3_b) and 8.364e-11 (M3_c); `g[0]` differs (`refine/control_d.txt`) |
| plan: a different centre gives different text | the five other centres differ from the stored logs in 2 to 4 lines (`plan/compare.txt` counts both sides of each diff, 4 to 8) |
| plan: exact path returns a planted S | passes (above) |
| b3: a changed input changes the recomputation | three visible mutations all differ (`b3/control.txt`) |
| `check_numbers.py --selftest` | 2413 of 2413 before and after; 2 of 2 input mutations rejected |
| `check_links.py` | 1289 links, 0 broken, before and after |
| `wrap_prose.py` | 32 over-long lines before and after, none in the two edited notes |

## Mistakes, no criterion changed

- Plan reruns and the b3 recomputation were made before this folder's README existed (listed in it under "Done before this file").
- The first b3 control did not fire: it mutated a digit the printed 5 digits hide (`b3/control_first_version_did_not_fire.txt`,
  "equal: True (must be False)"). `b3_control.py` uses visible mutations.
- `compare_rerun.py`'s stdout pairing used a wrong rerun file name, so the first full comparison showed stdout files as "no
  output" and counted them as differing although they are equal. I fixed the name (`run_refine.sh`'s) and reran the selftest and
  the comparison: 6 differing files remain (M3_b JSON, log and stdout; M3_c, M5_a and M5_b JSON).
- `cmp_f3.py` first failed on an import path (not a result).
- `plan_exact.py`'s first version (`plan/plan_exact_first_version.py`) had no planted control; the exact-S check was made after
  M5 differed, and the README lists it as an explanation, not a criterion.

## What this does not show

- The cause of M3_b is the note's. I did not rebuild the second stepper.
- The refine reruns are x86-64 Linux, one machine, plus F3's second machine at commit 2ab9d5f4 (same text). ARM and Windows were
  not run. M5_c took 424 s here. The logs print \|g\| and the steps to 4 digits; the JSON comparison covers every leaf as text.
- The exact S is of the stored float64 `Dg`, not of the exact derivative.
- No file under `solver/proof/data` or `logs` changed: the branch edits `proof/A_M.md` and `proof/B3_borel.md` only.

## Files

```
I1158-dh170/notrepro/
├── README.md VERDICT.md                           criteria (written first), this file
├── commands.tsv mk_commands.py                    the six refine commands, rebuilt from the stored JSON
├── run_refine.sh run_all.sh control_d.sh          one rerun (private tree, new tag), the four-wide driver, control (d)
├── compare_rerun.py cmp_f3.py                     comparison with the audit's rules; F3 against my reruns
├── plan_exact.py plan_exact.txt plan_exact_planted.txt   exact S, planted control
├── plan/                                          plan reruns on all 7 centres, compare.txt, OpenBLAS kernels
├── refine/                                        rerun logs and JSON, compare.txt, control_d.txt, selftest.txt, compare_f3.txt
├── b3/ b3_derive.py b3_control.py                 recomputation, its three controls
└── checks/                                        check_numbers and check_links before and after
```
