# Forecasts and pass criteria: the third zero of S1 (#1326, task "s1zeros")

All times UTC (`date -u`), 2026-12-23. Each block is written before the run it forecasts, and scored under it.

## What was read before this file

- The stored nodes 1.06 to 1.14 (I82-win2, T153-macm3, T155-win2): used in step 2 below.
- From the new runs (I1326-win2-s1z), while looking at the JSON format at about 14:52: sigma_0..sigma_2 at 1.18, 1.19
  and 1.20 and the head of the 1.19 partial file (sigma_0..sigma_6). No zero was computed from them. Those files are
  not opened again until step 4.
- From the README of I1326-win2-s1z: the solves' limit missed the 7-harmonic zero by Delta 1.26e-3 and A 6.05e-3.
  `I1326-mm5/third/forecast.md` itself has not been read.

## Step 2: the spread at w = 1.19 (written 15:05)

Plain estimator (lapl.py's approximants and admission), from `step2/spread.log`: log-linear fits of the half-ranges at
1.09, 1.10, 1.11 with 17 to 23 coefficients. The third zero's half-range in Im x1 hardly falls with more coefficients.

| w = 1.19 | half-range Im x1 | half-range Re x1 | spread in w (Im / 12.5) |
|---|---|---|---|
| 23 coefficients, pooled 21-23 | 0.41 (0.25 to 0.7) | 0.25 (0.12 to 0.5) | 0.033 (0.02 to 0.056) |
| 27 coefficients, pooled 25-27 | 0.34 (0.15 to 0.7) | 0.11 (0.05 to 0.3) | 0.027 (0.012 to 0.056) |

The brackets are my judgement, not a fit's error. Forecast: the plain estimator's spread in w is above 0.01 at 23 and at
27 coefficients, so by itself it decides nothing.

## Step 3: pass criteria (written 15:05, before any planted family was run)

Families: planted.py's Kummer family and arc_family.py's arc family, their parameters extrapolated from the fits at
1.09 to 1.11, shifted in w so that the zero near x = 19 is real at w_p. Nodes 1.18, 1.19, 1.20. Noise 1e-12 relative on
each sigma_n. Ten seeds: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10. Each family at 17, 20, 23 and 27 coefficients.

- **In (w_p = 1.187).** For every seed: the crossing exists, |w* - w_p| <= 0.002, and |sqrt(x*) - A_true| <= 0.003,
  with A_true = sqrt(x1(w_p)) of the family. (0.003 in A is the bar the solves' comparison used.)
- **Outside (w_p = 1.23).** For every seed the median Im x1 has one sign at the three nodes.
- **Spread.** Reported as dw and dx. An estimator whose dw exceeds 0.01 decides nothing, whether or not its medians pass.
- **Coverage.** Also reported, not a pass rule: whether the true w_p lies in the envelope.
- **Mutations, both must fail the In criteria:** the zero planted at w_p + 0.005 while the criteria test w_p; noise
  1e-6.

### Step 3 run, forecast (15:04, after the development seed 99, which is not one of the ten)

Run: `run_step3.sh`, about 2 h 15 min, ending about 17:19. Expected: both families pass inside at 23 and 27 coefficients
(10/10) and fail at 17; 20 is open. Outside passes at 23 and 27. Both mutations fail.

### Step 3, first run: scored 16:25 (run ended 16:23; forecast 17:19)

Start x0 = 18.7+0.2i. Failed: the forecast (both pass at 23 and 27) was wrong. Outputs kept in step3_x0_18.7/.

| family, inside | 17 | 20 | 23 | 27 |
|---|---|---|---|---|
| Kummer | 1/10 | 1/10 | 1/10 | 0/10 |
| arc | 0/10 | 0/10 | 8/10 | 10/10 |

Kummer outside passed 10/10 at every order. All four mutations failed, as they must. Arc outside crashed.

Causes. (1) Kummer: at w 1.20 Newton from 18.7+0.2i overshoots to -37, although the approximant has the true zero
19.3676 to 2e-10 (from 19.0 or 19.4), so rule Z rejects nearly every approximant there. (2) Arc outside: the family's
own crossing was searched from w_p - 0.09, and the secant left the range.

### Step 3, second run: changes and forecast (written 16:25, before it started)

Changes, both chosen on planted families only: x0 = 19+0.1i (for step 4's data too), and the family's own crossing is
searched from a fixed start. lapl.py, the pooling and the pass criteria are unchanged. Step 4 also reports the
approximants that rule Z alone rejects, and the result at x0 = 18.7+0.1i and 19.3+0.1i.

Forecast: run ends about 18:10. Kummer inside passes at 23 and 27, and fails at 17; arc inside 10/10 at 27, 7 to 9 at
23, 0 at 17 and 20; both outside pass; the four mutations fail.

### Read at 16:26, while looking for the sigma logs' line format

One line of w1.19_K53.log came up with sigma_11 at 1.19. Nothing was computed from it; x0 was fixed before.

The second run's first start (16:25) crashed in every case: the fixed crossing search left its range. Restarted 16:28
with the families' own start (x 18.7+0.2i, w 1.177 and 1.197), which gives the first run's crossings and true zeros.
Arc outside has its true zero at w 1.18 at 18.46+0.76i, 0.85 from x0, so rule Z may empty that node. The forecast
otherwise stands, with the end about 18:15.

### Step 3, second run: scored 18:28 (run ended 18:28; forecast 18:15)

| passed of 10 | 17 | 20 | 23 | 27 |
|---|---|---|---|---|
| Kummer inside | 0 | 6 | 10 | 10 |
| arc inside | 0 | 0 | 9 | 10 |
| Kummer outside | 10 | 10 | 10 | 10 |
| arc outside | 10 | 10 | 10 | 10 |

The four mutations pass 0 of 3 at 23 and at 27. Every forecast held. By the criteria written first: the estimator passes
at 27 coefficients in both families. At 23 the arc family fails (one seed, A off by 3.56e-3, bar 3e-3), and its median
dw is 0.012, above the 0.01 at which nothing is decided. At 17 and 20 it is not validated.

## Step 4, K 33 (17 coefficients): forecast (written 18:49, before the files reach K 33)

Run: run_step4.sh 33 17,23 17, about 45 min from its start.

- Refitted families: crossings of the third zero within 0.01 of w 1.19, x between 18.7 and 19.4.
- Planted with them: inside fails at 17 (no crossing or fewer than 10 passes), passes 10/10 at 23 in at least one
  family; outside passes; mutations fail.
- Data at 17 coefficients: medians may or may not cross; if they do, w* in 1.17 to 1.21 and x between 18.3 and 19.8.
  Half-ranges of x1 at 1.19 above 0.3 in Im, so the spread in w is above 0.01 or not defined: it decides nothing.
- The result moves by less than the half-ranges between x0 18.7+0.1i, 19+0.1i and 19.3+0.1i.

### K 33, first run: scored 21:32 (run 21:05 to 21:30; forecast about 45 min)

- Refitted arc: crossing w 1.2069, x 18.906. Refitted Kummer: w 1.2645, x 19.60. Forecast (within 0.01 of 1.19): wrong.
- Arc planted: inside 0/10 at 17, 10/10 at 23; outside 10/10; mutations 0/3. As forecast.
- Kummer planted: crashed in all four (crossing search left its range); in step4/k33_kummer_crash/. Fixed, rerun.
- Data, 17 coefficients: no crossing of the medians at x0 19+0.1i and 19.3+0.1i; Im x1 0.40, 0.32, 0.26, half-ranges
  0.56, 0.54, 0.44. At 18.7+0.1i the medians also do not cross. Decides nothing, as forecast.

## Estimator change: differential approximants (written 22:12, before any criteria run)

Why: the plain estimator's spread on the data is far above 0.01 in w. By then the plain result at K 33 was known
(17 coefficients: no crossing). No data at 1.18 to 1.20 had been read with the new method. Developed on the planted
families at 1.18 to 1.20 (seed 99, which is not one of the ten): see improve/.

Method (--method da): sum_k P_k(t) theta^k F = R(t) in place of the quadratic approximant. Primary: second order,
pooled over the N-2, N-1, N coefficient members; cross-check: first order with R. Degrees as first written (da_members).
Admission: A1, A3, Z; A2 dropped (apparent roots of P_m carry no weight and dominate the growth at n = 220). Nothing
else changes.

Families: Kummer and arc (x0 19+0.1i) and, since those two are D-finite like the approximants, arcq: the arc's F
replaced by 0.95 F / (1 - 0.05 F), which is not D-finite (x0 19.6+0i, its zero being there).

Criteria: step 3's, unchanged (in: |w* - w_p| <= 0.002 and |A err| <= 0.003 on every seed; outside: one sign; seeds 1 to
10; noise 1e-12; 17, 20, 23, 27 coefficients; mutations wshift 0.005 and noise 1e-6, seeds 1 to 3 at 17 and 23, fail).
An order counts for the data only if all three families pass inside and outside at it.

Forecast: Kummer passes at all four orders; arc passes at 23 and 27, 17 and 20 open; arcq passes at 27, 23 open,
fails at 17. Outside passes. Mutations fail. Spreads understate the error on arc and arcq at 17 to 20. About 40 min.

### Differential approximants, planted: scored 22:33 (run 22:13 to 22:33; forecast about 40 min)

| passed of 10, in / out | 17 | 20 | 23 | 27 |
|---|---|---|---|---|
| Kummer | 10 / 10 | 10 / 10 | 10 / 10 | 10 / 10 |
| arc | 8 / 7 | 10 / 10 | 9 / 10 | 10 / 10 |
| arcq | 2 / 10 | 10 / 10 | 10 / 10 | 10 / 10 |

All mutations pass 0 of 3 at 17 and 23. By the rule written first the method counts for the data at 20 and 27
coefficients only. Forecast wrong on: arc at 23 (9/10, one seed with no admitted member at a node) and arc outside at
17. Seeds with dw <= 0.01 at 20: Kummer 6, arc 6, arcq 10 of 10, so "decides nothing" is possible on data whose medians
are right.

### K 33, rerun and the new method: scored 22:34

- Kummer refit planted (x0 19+0.1i): inside 0/10 at 17 and 23, because its zero (19.6 to 19.8) is 0.6 to 0.8 from x0
  and Newton overshoots at w 1.20. From x0 19.6 it passes 10/10 at 23. Outside 10/10, mutations 0/3.
- Data with --method da at 17 coefficients (not an order that counts): 1 to 6 of 15 members admitted per node, medians
  move with x0 (18.54-0.37i to 19.02-0.15i at w 1.19). Decides nothing.

## Step 4, K 39 (20 coefficients): forecast (written 22:34, before the files reach K 39)

Run: run_step4b.sh 39 20 17,18,19,20, about 50 min from its start (expected near 03:00 on the 24th).

- Refitted arc crosses at w 1.200 to 1.210 with x 18.8 to 19.0; refitted Kummer at 1.23 to 1.27 with x 19.4 to 19.8.
- Planted with the refits at 20, --method da: all three families pass inside and outside; mutations fail. Plain: arc
  fails inside.
- Data, plain, 20 coefficients: spread in w above 0.01 or no crossing. Decides nothing.
- Data, da, 20 coefficients: medians of Im x1 cross between w 1.17 and 1.22, x between 18.6 and 19.6; the envelope does
  not close on every shift, or dw above 0.01, so it too decides nothing (odds 3 in 4).

### K 39: scored 03:09 on the 24th (run 02:42 to 03:08; forecast about 50 min, near 03:00)

- Refitted arc crosses at w 1.2057, as forecast. Refitted Kummer at 1.2271, just under the forecast 1.23 to 1.27.
- Planted at 20, da: all three families 10/10 inside and outside, as forecast. wshift fails 0/3 in all three. Noise
  1e-6 fails on arc and arcq but passes 3/3 on the Kummer refit (w err 2.9e-4, A err 1.7e-3, both under the bars):
  forecast wrong, and that mutation does not fire for that family.
- Planted plain: arc fails inside (0/10), Kummer passes. As forecast.
- Data, plain, 20: the pooled medians do not cross; dw not defined. Decides nothing, as forecast.
- Data, da, 20: w* 1.18519, envelope 1.18298 to 1.18740 (dw 0.0022), x* 19.063 (dx 0.033), the same from all four x0,
  14 of 15 members. Medians of x as forecast; "decides nothing" (3 in 4) was wrong.
- Drift of the da crossing with the coefficient count: 1.1803 (17), 1.1842 (18), 1.1846 (19), 1.1852 (20).

## Step 4, K 45 (23 coefficients): forecast (written before the files reach K 41)

Run: run_step4b.sh 45 23 17,18,19,20,21,22,23, about 40 to 60 min, expected to start near 09:30 on the 24th.

- Planted with the refits at 23: da passes inside and outside in all three families; wshift fails; noise fails on arc
  and arcq and may pass on Kummer. Plain: arc passes at least 8/10 inside.
- Data, da, 23: w* 1.1845 to 1.1875, x* 19.04 to 19.15, dw at most 0.003, the four x0 agree; 21 and 22 within 0.002
  of it.
- Data, plain, 23: no crossing or dw above 0.01. Half-range of Im x1 at 1.19 between 0.25 and 0.7 (step 2: 0.41).

Added 03:12, before K 41: which orders count at K 45. The stored families failed one arc seed at 23 (9/10),
so by the 22:12 rule 23 did not count. At K 45 the planted runs with the refitted families decide it: 23 counts if all
three families pass 10/10 inside and outside with them. If 23 fails, the number quoted is K 39's at 20, and the report
says so.

Read at 10:02 on the 24th, while drafting the notes text: HARMONY.md's "A third zero?" passage, which gives
the 7-harmonic zero Z1. The K 45 run had started with its arguments fixed (run_step4b.sh, written on the 23rd). The
solves' limit (I1326-mm5/third/forecast.md) has not been read.

### K 45: scored 10:31 on the 24th (run 10:02 to 10:31; forecast 40 to 60 min from about 09:30)

- Data, da, 23: w* 1.18690, envelope 1.18609 to 1.18768 (dw 0.0008), x* 19.054 (dx 0.018), the four x0 agree; 21 gives
  1.18555 and 22 1.18695. As forecast.
- Data, plain, 23: the medians cross at 1.1835, envelope 1.1827 to 1.1986 with no dw (a shift does not cross); half-range
  of Im x1 at 1.19 0.45. Decides nothing, as forecast.
- Planted at 23, da: Kummer inside 10/10, arc and arcq 10/10 inside and outside. All mutations fail; on Kummer the noise
  one passes 2 of 3 seeds. Plain arc 10/10 inside.
- Kummer refit, outside: 0/10 with both estimators. Forecast wrong. Cause: its zero moved from 19.6 to 18.6 with the fit
  to 23 coefficients (natural crossing 1.1915), so at w 1.18, shifted to w_p 1.23, it is at 17.96+0.53i, 1.7 from the
  start 19.6 that run_step4b.sh fixes for this family. Rule Z (1.5) rejects every approximant there; the approximants
  have the true zero to 3e-5. By the 03:12 rule 23 does not count unless the family passes from a start in reach.

## K 45, the Kummer refit from the data's start (written before the run)

Run: run_step4c.sh, the Kummer in, out and mutations again with x0 19+0.1j (the data's first start), da and plain,
about 12 min. Nothing else changes. Forecast: in and out 10/10 for both; wshift fails; noise fails or passes 2 of 3.

## Step 5 (read 10:32 on the 24th, after e652f0c5 (K 39) and ce7f19e1 (K 45) were committed and pushed)

I1326-mm5/third/forecast.md on origin/main holds no limit in w or A. The limit is in I1326-win2-s1z/README.md, "written
2026-12-23 14:56 UTC": Delta 1.385299, w 1.186670, A 4.365166 (cubic on D 1291, 896, 747 and 519, so not before D 519);
quadratic on the first three D: 1.385301, 1.186669, 4.365172. The later fit in I1326-mm5/README.md: Delta 1.38529862
+- 1.3e-7 (spread over fits), w 1.186671, A 4.3651655.
The rule: the task says "within the larger of the two errors"; that README says "the larger of three times the solves'
own error and the approximants' spread". The solves' error is about 1e-6, so both give the same verdict here.
