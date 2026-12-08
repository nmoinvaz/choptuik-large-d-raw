# I1222-dh170/S_K_result.md: the longer joint solve S and its control K against Amendment 2 (graded 2026-12-08 19:36 UTC)

Machine dh170, issue https://github.com/nmoinvaz/choptuik-large-d/issues/1222. Code `wip/i1222` a0a2bfeb (unmerged). Criteria:
`criteria.md` Amendment 2 (7144759b4), 2a (de67dbbbd), Note 2b (015ef02ac). Check: `check_1222b.py`, output `check_1222b.out`,
mutations `check_1222b_mutations.out`. Every number below is from `S_settled/`, `K_h13pc/`, `A_joint/`, `C_left15/` or the
sequential record `I1098-dh170/ladder/D10000/tail_a/nk.jsonl`.

## Grade

| row | result |
|---|---|
| R0 S: 20 products logged, the last equals the record's dDelta, solve record 20 | PASS |
| R0 K: 5 products logged, the last equals the record's dDelta, solve record 5 | PASS |
| R1 S's product 5 equals A's solve (dDelta, \|r\|/\|b\|, update), bit for bit | PASS |
| R3 K fires (A's sign, within 3x of A's, not S's settled value) | **FAIL** |

`check_1222b.py` exits 1. K, the control that had to fire, did not. S's own rows pass, so S stands as registered.

## S (A's preconditioner, 60 products or 5400 s, stall 15)

Started 2026-12-06 00:50:59 UTC, ended 01:57:15 UTC (3976 s wall, rc 0). Stop: the stall test, at product 20 (GCR 3782 s,
190 s a product). Settled: **yes, at product 6** (window = products 2 to 6 with product 1's value before it; range 3.2e-30
< 1e-29). Final (product 20) is in the window: the pending dDelta never left it.

| product | pending dDelta | \|r\|/\|b\| | update |
|---|---|---|---|
| 1 | -4.955465662338149e-27 | 1.5e-4 | 1.0 |
| 2 | -4.9586589096827675e-27 | 1.5e-7 | 1.5e-2 |
| 3 | -4.958699974978169e-27 | 2.7e-18 | 2.4e-4 |
| 4 | -4.958699869359794e-27 | 4.4e-26 | 9.0e-7 |
| 5 | -4.958699869359814e-27 | 2.8713633582754983e-32 | 7.4e-15 |
| 6 to 20 | -4.958699869359814e-27 (every product) | 2.871363038268655e-32 from product 6 | 7.2e-21, 2.1e-29, 3.4e-40, then between 2e-42 and 1e-44 |

| settled value | minus A's | minus the sequential h23's (-2.2358705327455252e-26) |
|---|---|---|
| -4.958699869359814e-27 | 0 (bit for bit) | +1.740e-26 |

Class at 1e-28: the 5-product class. The settle rule is weak here (product 1 is already within 3.2e-30 of the end); the
stronger statement is that products 5 to 20 are bit-identical in dDelta, and the update falls from 7e-15 to 1e-44 with
|r|/|b| flat at 2.87e-32. Fifteen more products from A's preconditioner move nothing, so with that preconditioner the gap to
the sequential h23 (1.74e-26) is not GCR truncation. No blow-up as at D 300 (smoke_d300_long): the stall test ended S first.

## K (the h13 preconditioner, 5 products): the control FAILED

Started 01:57:15 UTC, ended 02:16:08 UTC (1133 s, rc 0). Pending dDelta by product: 7.6e-53, -9.2e-49, 2.0e-44, -1.5e-40,
**-2.7395944254963905e-40**; |r|/|b| 1.0, 1.0, 1.0, 0.99999986, 0.99999986; update 1, 1.0001, 1.0000, 1.0001, 0.49. K made no
progress, so its product-5 dDelta is an unconverged iterate (ratio to A's 5.5e-14), not a value of the 5-product class. The
rule written before the run was the third clause (not S's settled value) and the first two (A's sign, within 3x of A's); K
fails the first two.

Cause (from the files): the control's premise was wrong. A's value comes from a preconditioner formed at kfreeze 23
(`A_joint/nk.jsonl`: pc_formed "first use", 6867 s), not from the h13 one, so "A's class at 5 products from the h13
preconditioner" was never established, and my prediction in Amendment 2 (K about A's class) was mistaken. Run C used the h13
preconditioner on a kfreeze-15 target (20 products, converged); K used it on a kfreeze-23 target.

## What the solves show, by preconditioner (not a claim about which value is right)

| solve | preconditioner | target kfreeze | products | \|r\|/\|b\| | pending dDelta |
|---|---|---|---|---|---|
| sequential h15 | h13's (kfreeze 13) | 15 | 20 | 1.2e-32 | -2.135348e-26 |
| C (left-out 15) | h13's | 15 | 20 | 7.6e-33 | -2.131864e-26 |
| sequential h17 | formed at h17 (kfreeze 17, 6324 s) | 17 | 3 | 3.1e-33 | -2.235877e-26 |
| sequential h19, h21, h23 | the h17 one | 19, 21, 23 | 8, 13, 18 | 1.2e-32, 9.2e-33, 1.1e-32 | -2.235882e-26, -2.235885e-26, -2.235871e-26 |
| A, and S's products 5 to 20 | formed at kfreeze 23 (6867 s) | 23 (joint) | 5 (20 in S) | 2.9e-32 | -4.958700e-27 |
| K | h13's | 23 (joint) | 5 | 1.0 | -2.7e-40 (unconverged) |

Every converged solve ends at |r|/|b| of 3e-33 to 3e-32, and its pending dDelta tracks the preconditioner it used, in
three groups (-2.13e-26, -2.236e-26, -4.96e-27). Whether the preconditioner causes this was not tested.

## Not shown, not done

- The K control did not fire, so the discrimination it was to give (does a different preconditioner at 5 products give A's
  value) is not established; the sentence "not GCR truncation" holds for A's preconditioner only.
- The sequential's preconditioner (formed at h17) is not stored (pc files are not pushed), so S could not be run from it.
- `--mutate=blow` on this data is a no-op (S has 20 products, the mutation starts at product 21); `nan` prints "out of the
  window by 0.00e+00" because the maximum over NaN is 0, the first-out product (12) is right. Selftest: 9 cases as planned.
- Mutations on the real data (`check_1222b_mutations.out`): `last` fails R0 S, `a5` fails R1, `ctlsame` (K planted equal to S's
  settled value) and `ctlsign` fail R3; R3 already fails with no mutation, so the other cases only show the S rows.
