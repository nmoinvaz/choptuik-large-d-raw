# forecast.md (written 2026-12-24 20:56 UTC, before any run; the maths below was done from reading the diff)

Which change is most likely wrong: none of the three bounds is wrong in principle; I expect
1. gamma(): sound. Convexity holds per path, for real p >= 1, so differing p per entry is fine. The first term
   (12 g4(len(o)+N1+2)) has a factor 10 of slack over the 2-3 matmul levels after propagate; the second term covers the
   m-deep accumulation (len(v)+2m+3 <= 4(len(v)+N1+10)/sqrt2). Expected ratio true error / bound per column: 1e-4..1e-2
   (the table says 4.1e-4 against 80 bit). What a wrong gamma would show: ratio > 1 in a column at large p, found only by
   a check that rounds b, a, rf exactly (rounding_check starts from the same float64 b, a, rf).
2. omega column: sound if the column's chain is the same; I expect it to hold.
3. cut_exponential: Ee left out of the weighted norm is sound (c-tilde for E_mid; delta c bounded by the last term, once).
Most likely defect is in wording or wiring, not in the inequality:
 - `"chain" in kw` is true for --chain=0, so --chain=0 turns the option ON (step 7 will show it: first solution with
   --chain=0 should then differ from the old file). 
 - rounding_check does not test the wiring (gam_drop, wt_one only act in bounds()); it will exit 0 under both.
 - rho = 1/36 and w enter as float64; their rounding is covered by 1e-13 terms, not by gamma: to test.
Times: closing M=5 ~2-3 min (text says ~3), rounding_check ~1 min, M=7 old/new ~ 3 min each. Verdict forecast: claim stands at
M = 3, 5, 7, with wording findings and one flag-parsing gap.

## Scoring (written 2026-12-24 after the runs; times from the logs in ~/out361chainrev/run/)

| forecast | result |
|---|---|
| none of the three bounds is wrong in principle | right: no ratio above 1; largest error / bound 1.5e-4 (M = 5), 1.4e-4 (M = 3), 1.3e-4 (M = 7) |
| ratio 1e-4 to 1e-2 (4.1e-4 in the table) | right at the low end: 1.5e-4 against the exact-b, a 256-bit reference; rounding_check gives 3.9e-4, not 4.1e-4 |
| gamma has room (a factor 10 in the first term, 2.8 in the step) | right: my own counts give 15 times less than gamma() at the worst p |
| `"chain" in kw` makes --chain=0 turn the option on | right: first solution M = 7, --chain=0 and --chain=1 print the same lines, unlike no flag |
| rounding_check does not catch gam_drop and wt_one | right: PASS, exit 0, for both |
| the closing takes 2-3 minutes | wrong: 61 s (M = 5), 56 s (M = 3), 90 s (M = 7) plus about 10 s of conv.py |
| M = 7 old and new about 3 minutes each | wrong: 47 s each; lines identical |
| rho and w enter as float64 and their rounding is covered by 1e-13 terms | partly: the effect of the exact rho is below the bound's slack (1.2e-4 of it); the 1e-13 is, in all runs, 72-92% of the printed "errors" and nothing derives it |
| not forecast: change 1 and change 3 are each needed (without: Z = 9.78, errors 9.4; radius 3.2e-11 and no close); change 2 is not (w column 0.46 against Z 0.7739) |
