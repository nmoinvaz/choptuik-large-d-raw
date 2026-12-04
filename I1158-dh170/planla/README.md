# I1158-dh170/planla: the plan step's Schur complement through la.py, its two logs regenerated, A_M.md requoted

Machine: dh170 (Fedora, i7-7700, python 3.14.10, numpy 2.5.4, python-flint 0.9.0). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1158
Code under test: branch `wip/i1158-planla` (worktree `~/Source/choptuik-1158pl`) on origin/main 0cc5c73f when the runs were made, rebased to b1b50ec7 for the push (the base moved by one file,
`step5_inventory.py`; the rebased commits are 8728e103, 4b4e2472, 2eb0baa0, d89a9936). Order: t5's hc after
`wip/i1158-notrepro` merged (finding 1 of `I1158-dh170/notrepro/VERDICT.md`).

## Order

Route the plan's S computation through `la.py`; add its call sites to `check_la_sites.py`'s scan (a planted float64 call must fire);
regenerate `A_M_plan_M3.log` and `A_M_plan_M5_it0.log` where they can be rerun; requote A_M.md's 5.45 (section 2 table and 6.3
Structure) to the exact 0.383 and 0.204 with a sentence that the earlier value was float64 noise. Control: the old float64 path
gives a different S. `check_numbers.py --selftest` with a pin that fails on the old 5.45, `check_links.py`.

## Criteria (written before the regeneration; what was done earlier is listed under "Done before this file")

1. **Exact S.** The new `plan` prints S's singular values equal to the arb value of `I1158-dh170/notrepro/plan_exact.txt`
   (0.38254597, 0.20364385 from the float64 `Dg` of `A_M_refine_M5_a.json`) to 4 printed digits (0.383, 0.204). The comparison is
   made by `compare_S.py` from the log's text against `plan_exact.py`'s arb S, not by eye.
2. **Same text on other kernels.** The regenerated M5 log is byte-identical under OPENBLAS_CORETYPE Haswell, Prescott and Nehalem
   (the stored log was not: S 5.454 against 1.621, 4.99 and 2.916 on the same `Dg`). Every line, not only S.
3. **The old float64 path gives a different S.** The old expression (`Doo - (DoH inv(DHH)) DHo` in numpy, restored in a copy of
   `plan`) differs from the new S by more than 100 times the new path's distance from the arb S, at M = 5. At M = 3 all paths agree
   (0.4433106, 0.23763844), so M3's log is byte-identical to the stored one.
4. **Planted S.** Replace the outer block of the real M = 5 `Dg` so that S is [0.41513878, 0.23486122] (the planted-truth matrix of
   `I1158-dh170/notrepro/plan_exact.py --planted`, output `plan_exact_planted.txt`; here built by `mk_planted.py`). The new `plan` path returns it to 1e-5; the old path does not (it returned 1.6435, 0.1562).
5. **The scan.** `check_la_sites.py` reports 0 left and 0 stale exemptions; its selftest passes; each old call of `plan` (`@`,
   `np.linalg.inv`, `np.linalg.solve`, `np.linalg.cond`) put back is reported (a planted float64 call fires).
6. **The pin.** `check_numbers.py` reads S's two singular values from `logs/A_M_plan_M5_it0.log` and compares them with A_M.md's
   quote (0.383, 0.204; the exact value to 3 digits). With A_M.md's old 5.45 put back, or the log's old line put back, the pin fails.
   `--selftest` passes, baseline 2413 of 2413 plus the new pin's rows.
7. **Links and prose.** `check_links.py`: 1289 links, 0 broken. `wrap_prose.py`: the 32 over-long lines of the baseline, none in A_M.md.
8. **No other certificate output changes.** No file under `solver/proof/data` changes, and no log except the two plan logs.

## Done before this file (disclosed)

- A first version of `plan` formed S as `Doo - la.matmul(la.matmul(DoH, la.inv(DHH)), DHo)` and gave S = 1.524, 0.062 (neither
  the old noise nor the exact value). `la.inv` rounds the inverse to float64 and the product with `DoH` (6.5e12) amplifies that
  rounding. The summary I wrote of the order's design said "error 1e-5": that was a forecast I had not run. Replaced by the inverse
  of the outer block of `inv(Dg)`, whose entries are O(1).
- The two condition lines of the stored log (1.61e15, 1.33e15) are float64 noise as well (`cond_kernels.txt`: numpy's cond of Dg is 1.627e15 and
  1.631e15 under two kernel pairs, of the tilted T 1.631e15 and 1.609e15; the exact values are 1.6205e15 and 1.6198e15). The order names S only. I routed the two condition prints through `la.inv` in
  a separate commit, so that the regenerated log is the same on every kernel; it can be reverted alone.
- The two code commits were made before this file: `4ac6a12c` (S, scan) and `5f9b7b85` (condition lines), before the rebase; they are
  8728e103 and 4b4e2472 on the pushed branch. The log, A_M.md and the pin were done after it.
