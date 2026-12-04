# I1158-dh170/m2la verdict: the structure block through la.py, and why mutations_cheap.log has 3 MISMATCH lines

Branch `wip/i1158-m2la` = 954b9670, four commits on origin/main 983dd23b, worktree `~/Source/choptuik-1158m2la`. Run on dh170
(Linux x86-64, python-flint 0.9.0), 2026-12-04 02:20 to 02:50 UTC, `nice -n 10`, one process. The criteria are in `README.md`,
written before the runs. Report = #1158's newest comment.

## Verdict

**Item 1.** The structure block of `solver/proof/certify_M2_fd.py` (the code is there; `certify_M2.py` has no structure mode) now
forms D1 = Dg T, Y = D1^-1 and Y D2 through `la.matmul` and `la.inv` (arb). Its output equals an independent exact-rational
reference bit for bit at M = 1, 3, 5, both charts, and is the same on every platform. `check_la_sites.py` scans the file. The
old float64 inverse gives a different result (control fires at M = 5). Three logs regenerated, two of them move, one line of
`proof/A_M2.md` section 6.4 requoted.

**Item 2.** The 3 MISMATCH lines are a stale log, not a changed check and not a platform effect. `mutations_cheap.log` is the
output of the first run of `mutations_M.py`, made before commit cfccdf83 (branch `wip/layer-a-lemmas-m`, 2026-10-22 00:57
-0700) gave `fixed_point_M.py` its structural vanishing-order check (`struct_ok`) and its `ValueError` handler. That commit
added the log and the fix together; the log was never refreshed. At cfccdf83's parent the three entries fail exactly as the log
says; at cfccdf83, at 4e987d15 (where it reached main) and at main all 13 cheap entries pass. No verdict flips between the fix
and main.

## Item 1 checks

| # | check | result |
|---|---|---|
| A1 | old code reruns here | (o,oo) of M = 5 first order prints 73.3 (`old/M5_first.txt`), stored 186, exact 15.0: the float64 inverse of this matrix is platform-dependent |
| A2 | `ref_structure.py` (Fractions only), exact YD2 of the float64 D1 | 15.0 for that block (`ref/`). Both charts give 15.0, not only the first-order one as the criterion said |
| A3, A4 | new code against the reference with Y rounded to float64 | printed text equal to the rounded and the exact table, and 0 of 8, 64, 64, 216, 216 entries differ in bits (`new/A4_flint.txt`) |
| A5 | `--la=numpy` (old path) | differs at M = 5: DIFFER on text, 216 of 216 entries in bits (`new/A5_numpy.txt`). `DETLA_LA_OFF=inv` and `=matmul` each also fail the comparison |
| A6 | planted Hilbert-type matrices, cond 1.6e13, 5.2e14, 1.7e16, exact Cauchy inverse | `la.inv` bit-exact on all 365 entries; `np.linalg.inv` off by 3.6e-5, 1.6e-3, 1.2e-1 relative (`new/A6_planted_inv.txt`; the numpy mode run is a control with no criterion) |
| A7 | reference with one D1 entry moved one ulp | 88 of 216 entries (D1[0,0]) and 216 of 216 (D1[2,3], D1[5,5]) change in bits; the printed table does not move. The bitwise comparison is what discriminates, not the 3-digit table |
| L1 | `check_la_sites.py` with `certify_M2_fd.py` in ENTRIES | 29 files, 112 sites, 112 exempt, 0 left, 0 stale; `--selftest` PASS |
| L2 | `np.linalg.inv`, `@`, `np.einsum` put back into `structure` | three runs, rc 1 each, each names its line (`new/L2_mutations.txt`) |
| R | regenerate the three logs with the audit's commands, twice | run 1 equals run 2 byte for byte; equal to the reference's table; M1 equals the stored log |
| S | `check_numbers.py --selftest`, `check_links.py` | 2400 of 2400 pass and reject a one-unit shift (2396 at cad12fd7, +4 new items); 1289 links, 0 broken (`checks/`) |
| Sc | control for the new pin: the stored pre-regeneration log under the new quotes | fails: 3.61e-10 against 6.2e-10 and 3.05e-11 against 4.6e-11 (`checks/check_numbers_with_old_log_CONTROL.txt`) |

## What moved (stored log, now)

| line | stored | now |
|---|---|---|
| M = 5 first order, (o, oo) | 1.86e+02 | 1.50e+01 |
| M = 5 outer bound h < 1/\|Y D^2\|_(o,oo) | 5.37e-03 | 6.66e-02 |
| M = 5 second order, z3 row, oo | 3.61e-10 | 6.18e-10 |
| M = 5 second order, z5 row, oo | 3.05e-11 | 4.58e-11 |
| M = 3 second order, z3 row, oo | 1.01e-16 | 2.36e-17 |
| M = 1, and every other line of M3 and M5 | | unchanged |

Requoted: `proof/A_M2.md` section 6.4, "3.6e-10 and 3.1e-11" to "6.2e-10 and 4.6e-11", plus a clause saying Y is the arb inverse
rounded once. The h bound and the 186 are quoted nowhere else (searched README, PROOF.md, proof/, notes/). The certificate's
outer half-width is 1e-10, inside both bounds, so no conclusion of section 6.4 changes. The commit adds a pin in
`check_numbers.py` for the four quoted values (first-order 0.66 and 0.13; second-order 6.2e-10 and 4.6e-11).

## Item 2

| step | result |
|---|---|
| stored log | 11 lines, format of `mutations_M.py`; the audit row has no command. Same blob (d62be4ed37) at cfccdf83 and 4e987d15 |
| stored `mutations_M.json` at cfccdf83 | the same three entries MISMATCH with the same seconds (4.5, 27.3, 3.7 s): the log and that JSON are one run |
| stored `mutations_M.json` at 4e987d15 | the same entries OK (exit 0; 4.7, 28.5, 4.6 s): the rerun after the fix. The log was not refreshed |
| rerun at 1613f54c (parent of cfccdf83) | `fp_series_M3` exit 3, `fp_series_M5` exit 3, `fp_cdrop_M3` exit 1, MISMATCH; exit codes and tail text equal the stored log's (`cmp_stored_vs_at_1613f54c.txt`: 0 of 3 differ) |
| rerun at cfccdf83, at 4e987d15 | all three exit 0, OK |
| `fixed_point_M.py` of cfccdf83 into the 1613f54c tree | all three OK (`mut/swap_old_tree_new_file.txt`); the reverse swap gives all three MISMATCH again (`swap_new_tree_old_file.txt`): that file alone decides |
| `mutations_M.py` (13 cheap entries) at main 983dd23b | rc 0, 13 of 13 OK, `ALL VERDICTS AS EXPECTED: True` (`mut/main_cheap.log`) |
| stored log against that rerun, 11 common entries | 8 equal, 3 differ (the three); no other verdict differs (`mut/cmp_stored_vs_main_cheap.txt`) |

What cfccdf83 changed in `fixed_point_M.py`: `struct_ok = min(kmins) >= N - 1`, added to `ok`. Before it, the harness lowered the
weight exponent to fit a mutated polynomial and proved a weaker true statement about it ("the lemma holds: True"). A
`try/except ValueError` turns a refusal ("integrand t^-1 not admissible for weight 0") into "lemma not established", which the
mutation entry counts as caught; before it the entry died with the traceback (exit 1).

The seconds differ by a factor of 11 to 14 (4.5, 27.3, 3.7 s stored against 0.4, 2.0, 0.3 s here at the same tree). The three
ratios are close, so I read it as a slower machine; I did not identify it.

**Documentation discrepancy.** `proof/A_lemmas_M.md` section 10 says every verdict matches and cites `mutations_cheap.log` among
the records. It also says (note 1) that `fp_series_M3` was first seen not to fire and was fixed. The log is the record of that
first run. The note names `fp_series_M3` only; `fp_series_M5` and `fp_cdrop_M3` changed in the same commit. Proposed text, not
applied:

```diff
-Every verdict matches (`python3 mutations_M.py --all`; the entries ran in four batches, recorded in
-`lemmas_M_runs/mutations_cheap.log`, `mutations_jump.log` and `mutations_cover.log`). Notes:
+Every verdict matches (`python3 mutations_M.py --all`; the verdicts are in `lemmas_M_runs/mutations_M.json`).
+`lemmas_M_runs/mutations_cheap.log` is the output of the first run of the 11 cheap entries, made before the structural
+check of the first note: it shows `fp_series_M3`, `fp_series_M5` and `fp_cdrop_M3` as MISMATCH. Notes:
```

Regenerating the log (`python3 mutations_M.py > lemmas_M_runs/mutations_cheap.log` from `solver/proof`) would give 13 lines and
overwrite `mutations_M.json`'s entries (seconds of this machine). `mut/main_cheap.log` is that output at main. Not done: the
task asked for the cause.

## Differences from the task and the criteria

| # | item | stated | found |
|---|---|---|---|
| D1 | the file | `certify_M2`'s structure block | `certify_M2_fd.py structure`; `certify_M2.py` has no structure mode |
| D2 | A2 | the exact 15.0 holds for the first-order chart | both charts give 15.0 |
| D3 | what the printed table shows | | one ulp of D1 does not move it; only bits discriminate (A7) |
| D4 | `step5_inventory.py` | NOT_REGEN note for `data/A_M2_fd_M*.json` said "outside the 10 scripts" | the note no longer says it (the script is now scanned); no entry or count changed |
| D5 | the second-order harmonic rows | | 6.18e-10 and 4.58e-11 are cancellation residues of 0.66 and 0.13 at the float64 noise floor. Now deterministic, not the true values, and not rigorous (A_M2 section 3 calls this numerics) |
| D6 | the exact quantity | | defined from the float64 D1 (the product rounded once), as in the code |

My mistakes, no criterion changed: `planted_inv.py` printed PASS in numpy mode (now "no criterion"; the first output is kept as
`new/A6_planted_inv_numpy_first_script_version.txt`); the first run of `mutations_M.py` at main used an archive without
`solver/inner_stokes`, so `usys_label` and `usys_clean` died on `ModuleNotFoundError: inner_np` (kept as
`mut/main_cheap_archive_missing_inner_stokes.log`, not a finding; the rerun from a complete archive is `mut/main_cheap.log`); a
scratch script ran `rm -rf "$D"` on a directory that did not yet exist.

## What this does not show

- One machine and one python-flint (0.9.0). The new logs are claimed platform-independent because arb is; I did not run them elsewhere.
- Not checked: how far 15.0 moves if D1 is the unrounded exact product (the quantity is defined from the float64 D1).
- Bisect for item 2 ran between cfccdf83 and its parent, which is the whole answer; I did not run every commit between 4e987d15
  and main. All three ends (cfccdf83, 4e987d15, main) pass.
- Step 5 is not rerun; the task leaves it for after all three branches merge.

## Files

```
I1158-dh170/m2la/
├── README.md VERDICT.md       criteria (written first), this file
├── ref_structure.py compare_new.py planted_inv.py regen.sh       reference, comparers, planted control, the audit's commands
├── old/ ref/ new/ regen/ checks/          A1, reference tables and bits, A4-A7 and L2, the regenerated logs (run1, run2), final checks
└── mut/
    ├── run_at.sh cmp_mut.py               the three entries at any commit; the stored-log comparer
    ├── at_1613f54c.txt at_cfccdf83.txt at_4e987d15.txt   reruns at the three commits
    ├── swap_old_tree_new_file.txt swap_new_tree_old_file.txt   fixed_point_M.py alone, both directions
    ├── main_cheap.log main_cheap.rc main_start.txt main_end.txt   mutations_M.py at 983dd23b
    └── cmp_stored_vs_*.txt                stored log against each rerun
```
