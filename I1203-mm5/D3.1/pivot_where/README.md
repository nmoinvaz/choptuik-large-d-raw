# I1203-mm5/D3.1/pivot_where: where the extreme pivots of D_out's and D_m's mode matrices sit at D 3.1, M′ 96, λ 4.9608

Machine: mm5. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1203. Asked by t5 (2026-12-05 about 20:20 UTC): at D 3.1 the smallest and largest pivots of D_out and D_m are
bit-identical at all three scan A points, while ln|det| differs by about 1990 and the extremes differed at D 3.3 and 3.2. Which rows and columns are they in, and is D_out's
read from D_m's factorization or a shared buffer?
Script `../../followon/pivot_where.py` (`pivot_where_as_run.py` here is the file as it ran; the followon one adds the selftest mutations and two helper functions, the
real-data path is the same). Run 20:21:37 to 20:45 UTC, 3 threads, `pivot_where.log`, `pivot_where.json`. Code: origin/main 0ba3e99b, `~/venv-i1157`.

## Answer

The two extremes sit in columns the two matrices share bit for bit. D_out's pivots are not read from D_m's factorization. Check 5 stands.

| | D_out | D_m |
|---|---|---|
| matrix | 7680 × 7680 (M 96, K 19, match node 6 at x 0.02) | same size and layout |
| smallest \|u_kk\| | 1.8428e-04 at column k 0 (original row 0) | the same |
| largest \|u_kk\| | 3073.55 at k 2112 (original row 2313) | the same |
| next largest | 1274.1 (k 2113), then 723.6 (k 6426, own) | 1274.1 (k 2113), 281.5 (k 2114), 146.4 (k 2115) |
| k < P = 2496 (shared): min, max, sum ln | 1.8428e-04, 3073.55, −152.549 | identical |
| k ≥ P (own, 5184 columns): min, max, ratio | 0.4552, 723.55, 6.29e-04 | 0.9080, 14.686, 6.18e-02 |
| k ≥ P: sum of ln\|u_kk\| | 2880.996 | 893.051 |
| ln\|det\| (kernel, double-double LU) | 2728.446854 | 740.502240 |

ln|D_out| − ln|D_m| = 1987.9446: 0 from the 2496 shared pivots, 1987.9446 from the own pivots (float64 LU and the kernel agree to the printed digits).

- The first column in which the two matrices differ (hi or lo part, any row) is P = 2496. Columns 0 to 2495 are bit-identical; the differing columns are 2496 to 7487 (4992) and the differing rows 2688 to 7295 (4608).
- Partial pivoting runs over whole columns, so pivot k depends on columns 0 to k only. The 2496 pivots of the shared columns are bit-identical (largest difference 0.0), and both extremes lie among them.
  The own pivots of D_out (0.455 to 723.6) lie inside the shared extremes, so the global range is the shared range in both matrices.
- P = 2496 = 6.5 × 4M with M 96 and match node 6, that is (m + 0.5) · 4M. I did not derive that layout; the D 3.2 run (`../../D3.2/pivot_where/`, m 5) tests it: it predicts P = 2112.
- The kernel (`mode_det` in `hp/src/python.rs`) builds its own mode matrix and its own `DDLu` for each solver and reads `pivot_range()` of that LU. D_out and D_m are two solver objects (the matched one has `match_node`).
  A rerun of both in this process reproduces the stored scan A rows bit for bit, and the two matrices differ in 4992 columns. Nothing is shared; the equal extremes are the equal columns.

## What it changes for the gate

At D 3.1 the gate ratio of both matrices (6.0e-08 at λ 4.9608) is the shared block's, so it says nothing about D_out's own columns. The own-column ratios are D_out 6.3e-04 and D_m 6.2e-02.
At D 3.3 (5e-06) and D 3.2 (2e-07) D_out's extremes differed from D_m's (scan A), so at least one of them lay outside the shared columns there; at D 3.1 both lie inside.
D_m's gate figure is not monotone in D: D 3.2 9.9e-06 to 2.6e-05, D 3.1 6.0e-08, D 3.075 5.5e-06 (scan A). Hypothesis, unverified: the large pivots 3073.6 and 1274.1 at k 2112 and 2113 (5.5 · 4M)
fall in the shared prefix at match node 6 (D 3.1, x 0.02) but in the own columns at match node 5 (D 3.075 and D 3.2). The D 3.2 run named above tests it with three predictions written before it:
P = 2112, the smallest pivot at k 0 inside the prefix, D_out's largest pivot outside it.

## Checks (each can fail) and controls

- `kernel`: the rerun of D_out's and D_m's `mode_det` reproduces the stored scan A rows bit for bit (pmin, ln|det|): pass.
- `lu64`: the float64 LU's pmin, pmax and sum ln|u_kk| agree with the kernel's (1e-6 and 1e-9 relative): pass for both.
- `prefix`: pivots k < P bit-identical in the two matrices: pass. `extremes`: the same columns in both, inside the prefix: pass.
- What this does not show: the kernel has no pivot-position output, so the positions are those of the float64 LU, whose extremes and ln|det| it matches. One λ and one M′.
- Controls on synthetic matrices that share their first 40 columns, with planted pivots at columns 10 and 20 (`selftest*.txt`, rc 1, a FAIL line and no traceback each): `--mutate=plant`
  (claimed position moved by one), `prefix` (column P − 1 scaled by 1 + 1e-9), `lu` (column 0 halved), `stored` (ln|det| of the stored row off by 1e-9). The unmutated selftest passes.
  The real-data run has no mutation flags; I did not rerun it with a mutated matrix.
