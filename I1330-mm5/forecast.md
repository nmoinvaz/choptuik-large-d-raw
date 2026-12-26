# Forecasts (#1330)

## Controls, solutions 1 to 5 (written 2026-12-26 09:19)
Time: 45 min for the five, most of it solution 5 at (90, 31).
Result: every list has the known rates within 1e-3; winding = list from 48 and 96 pieces, with 9, 11, 13, 15, 17 eigenvalues in the rectangle
(the copies at Im +-omega counted twice); spherical counts 3, 5, 7, 9, 11.

Score (09:35): done at 09:34:48, 15 min against 45. Winding = list = 9, 11, 13, 15, 17 from 48 and 96 pieces, as forecast.
The blocks smaller than the walked one were too small to hold the test-only copies to 1e-3 (solutions 2 to 5), which the forecast did not foresee.

## Second blocks for the controls, then solution 6 (written 09:36)
Time: 15 min for blocks (50,25), (60,29), (70,29), (80,29); solution 6 at (90,31), about 8 min.
Result: the known rates move by less than 1e-6 between blocks; solution 6 lists 19 eigenvalues in the rectangle, 13 spherical rates, fastest 4.33.

Score (09:42): the second blocks took 3.5 min and the pilot 2.5 min. Spherical rates as forecast (13, fastest 4.3319), but the rectangle holds 21, not 19:
the pair at L = 4.33 has Im 5.32, close to omega = 5.37, and its copy at Im 5.42 is inside |Im| <= 1.05 omega too.

## Solution 6 at (110, 35), walks from 48 and 96 (written 09:42)
Time: 25 min. Result: 21 entries, winding 21 from both; spherical rates move by less than 1e-6 from (90, 31); 11 growing.

## Solution 7, (100,33) and (110,37), walks on the larger (2026-12-26 09:43 UTC, before the run)
Time: 40 min at 2 processes. Result: 15 spherical rates at both sizes (13 growing), fastest near 4.85, two pairs above 4
(so two l = 2 waves grow); winding 0 minus list = 0 from 48 and from 96; growing rates move < 1e-4 between sizes.

## Second program on solution 6 (before the run)
paper_review_phys_limits.py --to=6 (its own field, one thread, 1 to 2 h), then paper_review_phys_modes.py --sol=6 near
(115,21). Result: winding 13, 11 growing, rates within 1e-3 of mode_field.py's plus 2.

Score of solution 6 (110,35): 11 min (forecast 25), 21 entries, winding 21 from 48 and 96, rates 0, 1, 2 within 1.5e-8. As forecast.

Score of solution 7 at top 1.05 (10:15): 23 min (forecast 40). 23 entries, winding 23 from 48 and 96, but both
spectra FAIL: the copy of the L = 4.298 pair lies 0.025 below the top side (rule: 0.02 omega = 0.112). Rates as forecast
(fastest 4.8439). Rerun at --top=1.08: forecast 25 min, 23 entries, all PASS.

Score of solution 7 at top 1.08: 21 min (forecast 25), 23 entries, winding 23 from 48 and 96, both spectra PASS. As forecast.

## Final controls and mutations (10:37, before the run)
Time: 25 min at 2 processes. Every unmutated command exits 0, every mutated one exits 1; numbers of solutions 1 to 5 as in the
earlier run.

Second program (10:56): the run without --near has printed nothing after 40 min. Cause: its search uses five
shifts of 12 eigenvalues each. A run with --near (the form the repository used for solution 5) is started beside it: forecast
45 min, winding 13, 13 eigenvalues.
Ended the run without --near at 11:17 after 61 min with no output (my own process). The run with --near gave the
13 eigenvalues after 766 s; its winding number is still running.
11:17: the run without --near did print its list (6 of the 13, FAIL: the shift 0 missed, after 3525 s) just
before I ended it; its winding was redundant with the other run's. Scored: forecast of 11 growing missed for its list.

## Solutions 8, 9 and 10 (written 2026-12-26 11:43 UTC, before any run)
Fastest spherical rate: 5.35, 5.86, 6.36 (steps 0.508, 0.505, 0.502 after 0.517, 0.512). Growing modes: 15, 17, 19.
Tensor waves right of 0: l = 2 on 3, 4, 5 complex pairs; l = 3 on 1, 2, 3 pairs.
t5: fastest 5.35 and 5.86, with 15 and 17 growing modes.
Blocks: s8 (100,35) and (110,39); s9 (110,39) and (120,43); s10 (120,43) and (130,47). Time: 35, 55 and 80 min at 2 processes
on the loaded machine; memory at most 9 GB.

## Second program on solution 7, search from a grid (before the run)
Grid: Re 0,1,2,3,4,5,6,8,11,15,19 by Im omega k/5, k = 0..5 (66 points, from omega and the rectangle only). (J, M) = (130, 25).
Time: 10 min for the field (--from=7), 75 min for the modes. Result: winding 15, 13 growing, all 15 listed, within 1e-3 of mode_field.py's plus 2.

Score, solutions 8 to 10 (14:50): fastest 5.3518, 5.8561, 6.3576 and 15, 17, 19 growing, as forecast (t5's too). l = 2 on 3, 4, 5 pairs and
l = 3 on 1, 2, 3 pairs, as forecast. Blocks of 9 and 10 were changed before their runs, to (110,37), (120,41) and (130,45), so that a second state
could hold them. Time: 28, 43 and 106 min (forecast 35, 55, 80: missed for 10). Largest memory 8.4 GB, as forecast.

## 2026-12-26 15:44 second program on 7, winding only (--near=0,1,2)
Forecast: winding number 15, so 13 growing modes; done by 17:00 UTC (machine load 37 on 18 cores).
The list of this run will hold few eigenvalues, so its list-equals-winding line will FAIL by construction.

## 2026-12-26 16:48 rerun of the second program field of solution 7 (--again=7)
Forecast: exit 0 or a floor near 8e-22; period 1.11925190; done by 17:30 UTC.

## 2026-12-26 16:50 second program on 7: the 66-point grid stopped after 5 h with no output; 6-point batches at Re 3 and Re 5
Forecast: each batch prints by 17:25 UTC; with them or the 24-point grid most of the 13 growing modes are listed.

## 2026-12-26 17:30 scores, second program on 7
- Winding only: forecast 15, 13 growing, done by 17:00: held (15, done 16:48).
- Field rerun: forecast exit 0, done by 17:30: held (exit 0 in 76 s, step 2e-33 at M 41).
- Grid searches (75 min, then 6-point batches by 17:25): missed. None printed; all stopped at 17:30 (66 points after 5 h, 24 points after 2 h 43, the two batches after 40 min).
