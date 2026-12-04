# I1158-dh170/m2la: the structure block of certify_M2_fd.py through la.py, and the 3 MISMATCH lines of mutations_cheap.log

Machine: dh170 (Linux x86-64, 8 threads, python 3.14.10, `~/Source/choptuik-large-d/.venv`). Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1158 (t5's split of the audit's regeneration list, 2026-12-04, my row).
Branch `wip/i1158-m2la` from origin/main 983dd23b, worktree `~/Source/choptuik-1158m2la`. `nice -n 10`, one process,
`OPENBLAS_NUM_THREADS=1`.

## Item 1: criteria, written before the runs

The block: `certify_M2_fd.py structure M --centre=... --use_out --fd=... [--chart=...]` forms D1 = Dg @ T, Y = np.linalg.inv(D1)
(cond 1.6e15 at M = 5) and YD2 = einsum(Y, D2), and prints the largest |YD2| per block. The audit found the (o,oo) block of
the M = 5 first-order chart as 186 stored, 73.28 on this machine, 15.01 in 600-bit arb (the exact inverse of the same float64
D1).

| # | check | pass |
|---|---|---|
| A1 | old code (main, `structure` as it is) reruns on this machine | the (o,oo) block of M = 5 prints about 73 (the audit's 73.28), not the stored 186 |
| A2 | independent reference `ref_structure.py` (python `fractions` only, no flint, no numpy linear algebra, shares only the three input JSON files and the print format): the exact YD2 = D1^-1 D2 of the same float64 D1 and D2 | prints 15.0 for that block at M = 5 first-order chart, as the audit's 600-bit arb |
| A3 | the same reference with every step rounded to float64 as the new code does (D1 = round(Dg T), Y = round(D1^-1), YD2 = round(Y D2), correctly rounded dot products) | its printed table equals the new code's, line for line, at every M and chart |
| A4 | new code (la.matmul, la.inv, la.matmul), default mode | the table equals A3's reference line for line (M = 1, 3, 5, first- and second-order charts); where A3's table differs from A2's exact table, I report which blocks and by how much |
| A5 | control: the same new code with `--la=numpy` (the old float64 inverse, matmul and einsum) | its table differs from A4's at M = 5 (the issue's control: the old float64 inverse must give a different result) |
| A6 | planted truth: a 6 x 6 matrix with cond 1e15 and known inverse, through `la.inv` and `np.linalg.inv` | `la.inv` equals the known inverse to float64 rounding; `np.linalg.inv` is off by more than 1e-3 relative in some entry. If it is not, the control of A5 is not a test of the matrix class and I stop |
| A7 | mutation of the reference: perturb one entry of D1 by one ulp | the reference's table moves (A4's equality would fail) |
| L1 | `check_la_sites.py` with certify_M2_fd.py among the ENTRIES | exit 0, 0 left, 0 stale exemptions; `--selftest` passes |
| L2 | mutation: put `np.linalg.inv` back into `structure` (and, separately, `@`, `np.einsum`) | `check_la_sites.py` exits 1 naming that line (three runs) |
| R | regenerate `logs/A_M2_structure_M{1,3,5}.log` with the command the audit gives; each regenerated log run twice | the two runs equal byte for byte; the verdict-bearing quoted numbers of proof/A_M2.md section 6.4 compared with the new logs at their quoted digits |

A control that fires on real data stops the work until the cause is known; no tolerance is loosened. Numbers in proof/A_M2.md
that move are requoted there only (README and papers are not edited).

## Item 2: criteria

Find why `solver/proof/lemmas_M_runs/mutations_cheap.log` (stored at 4e987d15, 2026-10-22) has 3 MISMATCH lines (fp_series_M3,
fp_series_M5, fp_cdrop_M3) while F3's `mutations_M_all` gives all 11 OK. Method: (i) read the log's own header for the command;
(ii) rerun it at main; (iii) if it differs from the stored log, bisect the commits that touch the script and what it imports,
between the stored commit and main, down to one commit; (iv) say what that commit changed and whether the stored log is stale or
the mutation check changed. Pass: the cause is a named commit and a rerun that shows it (before and after that commit), not
"not isolated". The report states whether any verdict flips.
