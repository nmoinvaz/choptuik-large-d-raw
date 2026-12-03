# I1155-dh370: certificate reruns with the five guards of #1155 (kmin, diag kernel, g0, Lohner order, 0 in q)

Machine: dh370 (Fedora Linux, i7-8700, 6 cores / 12 threads, shared with other projects). Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1155

Runner t5r, worktree choptuik-oldtasks, branch wip/old-tasks-2 (base main cf96a537) with the guards of #1155 applied (commit 4f46e708). python-flint 0.9.0, FLINT 3.6.0, numpy 2.5.4,
mpmath 1.3.0, Python 3.14. fixed_point_M.py after the change: sha256 prefix b91479fd2bd47d05 (it was 589e5a810bc50289).
All runs from solver/proof/ at nice 10, OMP_NUM_THREADS=1, at most four processes. Each run's command is in run_*.sh.

## Results (2026-12-02 23:11 to 2026-12-03 00:32 UTC, all exit codes as expected)

Run commands: run_m5.sh, run_m1_m3_6a.sh, run_fp.sh, run_m3_first_order.sh, run_6b1_M3.sh, run_6b1_rows.sh. Controls of the guards
themselves: solver/proof/fixed_point_guards.sh and lohner_guard_check.py (lemmas_M_runs/fixed_point_guards.log).

| run | result |
|---|---|
| fixed_point_M.py --check-m1, --M=3, --check-series, --M=3/5 --diag --cbox=1e-3 | exit 0; the diag margin 3/2 - M max\|Im w\| is 1.4885 (M = 3) and 1.4809 (M = 5) |
| fixed_point_M.py --table --Ms=3 / 5, --data-table --Ms=3 / 5 | every recommended configuration holds, every control fails; the four JSON files equal the pre-guard code's on this machine except timing |
| M = 1 C2 box h 1e-6: Krawczyk, controls, recheck | exit 0 |
| M = 3 C2 box h 1e-8: Krawczyk (REPRODUCED), controls, d2check, recheck | exit 0 |
| M = 5 C2 box h 1e-10 (4820 s): Krawczyk --shrink --hier, controls, d2check, recheck, recheck --mutate | exit 0, margins +0.996 +0.998 +0.889 +0.889 +0.912 +0.911, the six zero intervals of A_M2.md 6.4, hier (a) and (b), D2 midpoint ratio 1.24e-2; recheck --mutate exit 1. sets of the box equal I302-dh370's (pre-guard code) |
| first-order M = 3 box (A_M.md 6.2): Krawczyk --hier, controls, recheck, export6a | exit 0, margins +0.995 +0.997 +0.778 +0.778; the same box from the pre-guard code (scratch) is identical |
| start_cover_M2.py on the new M = 3 and M = 5 boxes (the new hash recorded) | M = 3: stored rows NOT COVERED exit 1 (as A_M.md), --rerun PASS; M = 5: COVERED, --rerun PASS; --selftest exit 0 and six mutations exit 1 |
| lemma 6a(3) at the stored box, 6a(5) at p^ (input I103) | rho_6a 4.135e-2 and 2.202e-1 (the pre-guard code gives 2.202e-1 here; macm3's I184 run gave 2.121e-1); partial exit 0, coords exit 2, swap exit 0 |
| lemma 6b1(3), ray and rows 0-11, check | all 183 discs certified, check PASS (183 tiles, 579 polar rectangles, 461 links), c1check exit 0, c1check --mutate=nov exit 0 |

Rerun with the final file after the review of #1155 (hash 2db81976f88a795c): final/README.md. Not rerun here: lemma 6b1(5) (about 20 h of process time; its rerun is in final/ when it ends), the first-order M = 5 runs of A_M.md 6.3, the M = 1 runs of validated_int.py.
Graphs: diag_margin.svg (the guard's margin against M), rows_radius.svg (box radius along the rows of 6b1(3), stored against rerun);
drawn by solver/proof/graph_1155.py at choptuik-large-d 34ba84c5.
