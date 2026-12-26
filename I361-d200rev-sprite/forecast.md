# Forecast (written 2026-12-26 before the checks; start 05:00 UTC)

1. Most likely error: the grouped near() of nk_box_second_wide.py, where the sums over columns (tail, wblk, lost,
   rounding) are made per group and put back by index `glob`/`loc`.  An index slip, or a part counted in one group
   and missed in another (omega column, far_rows q_of, lost["O"] only for column 0), changes one column's bound
   without changing the max in the log.  Forecast: groups of 1, 5, all agree to rounding (about 1e-12 relative).
2. Second place: Lemma 10 itself holds (I expect my proof to agree), but the wording "J does not enter at all" and
   the claim that the old d stood for nothing else may be too strong: the disc is used only at level J+1 rows,
   so no hidden use above J.  Expect no wrong bound; expect a wording finding about R <= m being checked in exact
   Fractions while the disc uses the float r = R/h.
3. Assembly: records agree with the quoted table.  Expect Z 0.9152, not the quoted 0.9153 (rounding wording).
4. Own numbers (step 6): residuals at interpolated centres far below Y0; the (81,1) column of 1 - A F' below the
   program's bound at 0.85 to 0.99 of it (the bound has interpolation + lebesgue slack).

## Step 6 (written 05:15 UTC before the node benchmark)
- One node of the inverse at J = 80, chunk 5: 6 to 12 minutes, peak memory 1.2 to 1.6 GB (3.5 GB cap).
- 8 nodes x 3 intervals, two processes at a time: 2 to 4 hours in all.
- Result: every column ratio below 1; (81, 1) the largest, 0.93 to 0.99 of its bound (block 0.23, tail the rest).
  Step ||A F|| below Y0 by a factor 3 or more (the program's Y0 is mostly the slaved fields' error, not the residual).
- (05:20 UTC, after one node took 97 s) revised: 8 nodes about 13 min per interval, 3 intervals done by about 06:00 UTC.

## Scores so far (05:25 UTC)
- Groups of 1, 5 and all against the original near(): forecast agree to rounding. Result: tail, interp, node bit-identical; block and
  rounding differ by at most 0.3 percent of the program's own rounding allowance (column 81, value 4e-10); all-at-once identical. Right.
- Assembly: forecast Z 0.9152 against the quoted 0.9153. Result: Z max 0.915162; the text rounds up, the convention of section 12. Right.
- Forecast 1 (grouped near() index slip): not found.
- Z2 again from the centre: agrees to 1.0e-6, the program's own safety factor. Delta rows: all 266 inside, the 52 new within 0.012 of radius+error.

## Final scoring (06:05 UTC)
- Forecast 1, the grouped near(): wrong. Tail, interp, node bit identical; block and rounding differ by 0.3 percent of the rounding allowance; no slip.
- Forecast 2, Lemma 10 holds, wording only: right (proved twice; the float r vs exact R point is harmless, margin 3.4e-4).
- Forecast 3, Z 0.9152 against the quoted 0.9153: right (rounded up on purpose, the convention of section 12).
- Forecast 4, (81,1) at 0.93 to 0.99 of its bound: wrong, 0.85 to 0.877; its block part at t = +1 is 0.99998 of the program's.
  Step ||A F|| below Y0 by 3 or more: right but for a different reason, 1e-9 (Y0 is the slaved-field enclosure, not the residual).
- Not forecast, found: provenance of base_sha256 (CRLF), Markov's inequality applied to the Lebesgue function, cache key without KDEG/PA.
- Time: the forecast of 2 to 4 hours for step 6 was 5 times too long; one node takes 100 s, an interval 13 min.
