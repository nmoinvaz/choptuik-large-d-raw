# #1331 (a) report: where solution 2's growing rates meet, and the rates at D 20.043653

Branch `wip/i1331-s2-rates`, worktree `/home/nathan/Source/choptuik-1331rates`, out `/home/nathan/Source/out-1331rates`,
raw `I1331-rates-dh610` (1a8566c0a). Machine dh610-fedora, at most 4 threads.

## 1. Verdict

The meeting D is **not found**, and the three-mode premise fails at D 20.043653. At M 64 and 48 the zeros of det M there
are a real rate (2.567642), a pair 2.0679 +- 0.7149i and a pair 1.5543 +- 0.3234i: five zeros found, count not closed;
the constraint of the two pairs stops falling after M 48, against three at D 8, 12 and 50. The upper two real rates do
follow the forecast to D 16.2684 (g = ((l3-l2)/2)^2 = 0.232, 0.145, 0.059 at D 8, 12, 16.2684, zero near D 19, centre
2.40), but nothing sits near 2.40 at D 20.043653. Neither pairing gives one smooth curve of g
(largest leave-one-out miss 1.48 and 1.49, bar 0.05). The box did not close. Acceptance is not met except the control
and the script's mutation.

## 2. Commits

| hash | title |
|---|---|
| 4b126e955 | rt: add rt_pair_split.py for solution 2's upper rates (first version, superseded) |
| 6219cf9fe | rtshoot: add solution 2's modes at D 20.043653, M 32, 48 and 64 |
| 7b66501e9 | rt: add rt_pair_split.py for solution 2's growing rates and their pair (rewrite; its title should say "rewrite") |
| 878de75cb | rt: report solution 2's rates at D 20.043653 and the failed pair fit (NEAR_SECOND.md section 1, 25 lines added; SOFTWARE.md folder list by make_doc_index) |
| (last) | REPORT_1331rates.md |

`solver/rt/series_to_rt.py` is **not** committed: it exists only on `origin/wip/i1326-lowd-speed`; I used an untracked
copy.

## 3. Commands, exit codes, decisive lines

| step | exit | decisive line |
|---|---|---|
| build (`build.sh`, quick profile) | 0 | 12.5 min |
| control D 12 M 32 (`ctl_d12.sh`, `cmp_ctl.py`) | 0 | 1.3643211435, 2.0489209411, 2.8108949948 bit-identical to rt_modes.csv |
| series solve D 20.043653 (`ladder_newton_n` walk, M 25 J 160, 9 steps, 328 s) | 0 | Delta 2.313280324552 = `hp/delta_nodes.py 2 20.043653` to 1e-10 |
| `series_to_rt.py` M 24, 32, 48, 64 at D 20.043653; M 32 at D 16.2684 and 18.058 | 0 | resid max abs F 5e-10, constraint 1e-12; Delta 2.5100366019 and 2.4057324630 match hp |
| ellipses at M 32 (`e20_32.sh`), lift and refine at M 48 and 64 | 0 | table below |
| `rt_shoot_modes.py check` | **1** | pair 0.3807: M 64 minus M 48 is +2.1e-4 (bar 1e-6), constraint ratio 0.94 (bar 0.5); real 0.4727: +1.7e-9 |
| `rt_pair_split.py --without=1.5543` | **1** | largest miss of g 1.47554 (lower), 1.49070 (`--pair=upper`); g changes sign between D 12 and 20.0437 |
| `rt_pair_split.py --planted` | 0 | the curve finds g = 0 at D 22.0000, largest miss 0.00000 |
| `rt_pair_split.py --planted --mutate=pair` | 1 | largest miss 0.918 |
| wrap_prose --since origin/main, proof_status_lint, check_links, check_la_sites, check_csv_makers | 0 | each |
| make_doc_index.py check | 1, then 0 after `write` | pass |

Rates at D 20.043653 (rt_modes.csv; `rate` column, lambda = rate 4 pi / Delta):

| zero | M 32 | M 48 | M 64 | lambda at largest M | constraint M 32, 48, 64 |
|---|---|---|---|---|---|
| real | 0.4726654 | 0.4726643 | 0.4726643 | 2.567642 | 2.0e-2, 1.7e-3, 2.7e-4 |
| pair | 0.38085+0.13151i | 0.38080+0.13177i | 0.38067+0.13160i | 2.0679 +- 0.7149i | 9.7e-3, 8.7e-4, 8.2e-4 |
| pair | 0.28611+0.05994i | 0.28612+0.05954i | not run | 1.5543 +- 0.3234i | 1.5e-2, 4.8e-4 |

Zero-finder only at M 32 (no vectors, no constraint, not in the CSV): D 16.2684 real 2.159180, real 2.643498, pair
1.179740 +- 0.518872i; D 20.043653 a further 2.189481 -0.690101i. At D 16.2684 start 0.60 did not converge (30 steps).

## 4. Not done

- The box at D 20.043653 (rate 0.2 to 0.55, Im -0.2 to 0.25, M 32): stopped after 49 min, no result. M 24 is not
  compiled. The count of five is therefore not confirmed as complete.
- The meeting D to 0.1: not bracketed. Complex rates first appear between D 12 and 16.2684.
- Acceptance: the pair's rate is not at 1e-6 between M, the smooth curve does not exist, and the box did not close.
- M 64 of the 1.554 pair; constraint checks at D 16.2684; the 2.189 -0.690i zero.

## 5. Wrong or missing in the task text and notes

- t5's pairing of the upper two is right only up to D 16.2684. At D 20.043653 five zeros, not three, are found.
- hp D 50 to 80 lists three growing modes; five at D 20.043653 is not explained (a pair that leaves, or hp's count is
  short).
- The RT solve of solution 2 above D 12 stalls (walk, staged newton: max abs F 1e-2 to 5e-2). The series route replaced
  it.
- `ladder_newton_n` converged only after a cubic guess in 1/(D-2) walked at M 25 J 160 (direct jumps of 0.17 in n
  diverged). `ladder_low.D_of` rounds D to 6 digits, so D 20.043653 needs `.8g`.
- The forecast's time for an ellipse (1 to 2 min) was off by 5 to 10.

## 6. Proposed findings row

numerical evidence: solution 2's upper two real rates close linearly in g to D 16.27 (g 0.232, 0.145, 0.059), but at D
20.043653 rtshoot finds five zeros (count not closed) (real 2.5676, pairs 2.068 +- 0.715i and 1.554 +- 0.323i), not
three; no smooth g curve through D 8, 12, 20, 50; meeting D not found.

## 7. Proposed issue comment

#1331 (a): not resolved. Upper two reals approach as forecast to D 16.27 (g 0.059, zero near D 19), but at D 20.043653 the rtshoot zeros are a real 2.5676 and two pairs, 2.068 +- 0.715i and 1.554 +- 0.323i (M 48 to 64; the box did not close, so the list may be incomplete). No smooth g curve joins D 8, 12, 20 and 50. Next: close a box at D 20.043653 and 16.2684, and compute D 17 to 19.

## 8. Follow-up (t5's second message, 18:05 to 21:30 UTC 26 Dec)

Raw output: folder `I1331-rates-dh610/followup`, raw commit c2ae5b775.

Verdict: the pair at D 50 is not decided. The D 50 state was not made, no zero was timed there, and the D 35.4278 node
does not map. Only the table at D 20.043653 and a few zero-finder runs at M 32 were done.

D 20.043653 (Δ 2.31328032455), from `solver/rt/data/rt_modes.csv` by `out-1331rates/table5.py` (raw folder
`I1331-rates-dh610`). lambda at M 48 and M 64, the step M 64 minus M 48, and the constraint with its ratio to the real
mode's at the same M:

| zero | lambda M 48 | lambda M 64 | step, abs | constraint 48 / 64 | ratio to real 48 / 64 |
|---|---|---|---|---|---|
| real | 2.567642 | 2.567642 | 9e-9 | 1.7e-3 / 2.7e-4 | 1 / 1 |
| pair b | 2.068620 + 0.715794i | 2.067924 + 0.714860i | 1.2e-3 | 8.7e-4 / 8.2e-4 | 0.51 / 3.0 |
| pair c | 1.554281 + 0.323423i | 1.555642 + 0.321652i | 2.2e-3 | 4.8e-4 / 1.0e-3 | 0.28 / 3.7 |

- The constraint of b and c does not fall from M 48 to 64 (c rises), so it does not separate them. The steps are in
  lambda; the earlier 2e-4 for b was in rate units (lambda = rate x 4 pi / Delta).
- M 64 for c is done (`m64.sh 48 64 c48 c64`, rows in the CSV).
- The D 35.4278 node: `series_to_rt.py` at grid 128 prints "matching of our nodes 6.1e+02 ... Delta by RT's formula
  minus ours -1.9e+00; FAIL". D 23.8003 and 28.5071 map (4e-12, ok). Not looked into further.
- The walk to D 50 (M 25 J 160 at D 30, 38, 42) did not converge, with the 384-bit build (exit 3, overflow) and with 512
  and 768 bits (exit 1 after 19 steps, about 900 to 1500 s each). No D 50 state exists. hp's D 50 state through
  `gg_to_rt.py profile` ran 15 min with a timeout and again without one, and produced no file; the second run was gone
  from the process list after about 30 min with an empty log, cause not found.
- One zero-finder run at D 28.5071 (start 0.2559) took 14.5 min and found nothing (30 steps). One Beyn ellipse there
  (24 points, 4 columns, 12.5 min contour) found no zero. Timing of a zero: 7 to 15 min at M 32 on a loaded machine.
- Following in D with the zero-finder, M 32 states, lambda at the end of each run, not judged by constraint:

| state | start | landed on |
|---|---|---|
| D 18.058 | b (D 20.04) | 1.6667 + 0.3402i |
| D 18.058 | c (D 20.04) | 1.6667 + 0.3402i |
| D 18.058 | 1.88 + 0.60i | 1.6617 + 0.6790i |
| D 18.058 | D 16.2684's 1.1797 + 0.5189i | 1.1278 + 0.6789i |
| D 16.2684 | 1.6667 + 0.3402i | 1.6588 + 0.6553i |
| D 16.2684 | c extrapolated, 1.77 + 0.36i | 1.6588 + 0.6553i |

  Three complex zeros at D 18.058 and two at D 16.2684 (with the earlier 1.1797 + 0.5189i) are more than a two-pair
  count allows, so some are false or the count is higher. Neither pair was followed to the real axis: the test of t5's
  second message is not done. The forecast said b splits (45%); it is not tested.
- Not done: M 48 at D 18 or 16, constraints of these zeros, D 14, D 50.

Proposed findings row (status word: numerical evidence): solution 2 at D 20.043653: pairs 2.068 and 1.554 both keep a
constraint near 1e-3 from M 48 to 64, so it does not separate them; the zero-finder jumps between zeros going down in D
(lands on 1.667 + 0.340i, 1.662 + 0.679i, 1.128 + 0.679i at D 18.058); D 35.4278 series node does not map; no D 50
state.

## 9. Polished states (t5's third message, 01:50 to 04:00 UTC 27 Dec)

The earlier lists in section 8 and the scan work of this stretch (D 12 rate 0.2468, 0.125 and 0.077; the D 13.9241 and
16.2684 zeros and scans) came from the series-converted states, whose max|F| is 1e-9 to 1e-10. Those lists are
withdrawn. Their rows are in `withdrawn_unpolished_rows.csv` and their logs stay in the raw folder, marked as unpolished
in its README.

### 9.1 Polished states (`polish.csv`)

Each state is a Newton solve (`solve.sh`, staged cuts down to 1e-36, quad-double) from the converted or regridded state.

| D | M | residual before | residual after |
|---|---|---|---|
| 12.6413 | 32 | 7.38e-10 | 1.15e-30 |
| 12 | 32 | 1.81e-9 | 1.65e-27 |
| 13.1786 | 32 | 8.10e-10 | 7.90e-31 |
| 13.9241 | 32 | 3.66e-10 | 9.35e-31 |
| 12 | 64 | 1.18e-14 | 3.37e-29 |
| 12.6413 | 48 | 3.40e-10 | 5.79e-30 |
| 14.9287 | 32 | 1.53e-10 | 9.08e-31 |
| 16.2684 | 32 | 1.47e-10 | 4.50e-31 |
| 18.058 | 32 | 1.59e-10 | 1.16e-30 |
| 14.9287 | 48 | 2.83e-9 | 2.74e-22 |

The M 48 state at D 14.9287 stopped at the 1e-30 cut with "NOT SOLVED" (max|F| 2.7e-22, below the 1e-20 rule). The first
solve stalled at 1.5e-19 at the cut 1e-10 (72 weak directions); the second, from that state with `--cut=1e-11,...` and
`--weak=110`, took 3.4 h on 3 threads. Its Delta 2.60619107932249201 differs from the M 32 state's by 9e-16.

### 9.2 D 12, polished (checks of item 2)

M 48 modes: lambda 1.3643211, 2.0489209, 2.8108950, constraints 5e-14, 7e-14, 2e-14. The Muller search from 0.2468 does
not converge, and the polished M 32 scan 0.03 to 0.27 has no dip there: 0.2468 is gone. Rates 0.125 and 0.077 are not
found as such. The polished state has the gauge zero (0.12565) and a zero at rate 0.13385 (lambda 0.5795), which is the
same at M 32 and M 48 to 12 digits but has constraint 1.0e-2 at both M and does not fall: kind violates. The older 0.125
and 0.077 values are "not converged in M".

### 9.3 The three modes in D at M 32, polished (`follow_all_results.csv`, `follow_all.py`)

Forecast (straight line in 1/(D-2) through D 12, 12.6413, 13.1786, written before the run, `forecast.md`) against the
value:

| D | lambda_1 | line | lambda_2 | line | lambda_3 | line |
|---|---|---|---|---|---|---|
| 13.9241 | 1.43129 | 1.4274 | 2.09809 | 2.0948 | 2.74502 | 2.7525 |
| 14.9287 | 1.46473 | 1.4530 | 2.12467 | 2.1134 | 2.70476 | 2.7288 |
| 16.2684 | 1.50772 | 1.4815 | 2.16438 | 2.1341 | 2.64351 | 2.7023 |
| 18.058 | 1.56225 | 1.5121 | 2.23776 | 2.1564 | none physical | 2.6738 |

Every point of modes 1 and 2 and of mode 3 through D 16.2684 has |Mv| below 1e-13, constraint from 1.8e-10 to 1.3e-8 and
overlap with the previous vector from 0.9978 to 0.9995. The lines miss by growing amounts: the curves are not straight
in 1/(D-2). The gap lambda_3 - lambda_2 is 0.647, 0.580, 0.479 at D 13.9241, 14.9287, 16.2684.

M 48 at D 14.9287 (polished state, refine 3 from the M 32 vectors):

| mode | lambda M 32 | lambda M 48 | constraint M 32 | constraint M 48 | \|Mv\| M 48 |
|---|---|---|---|---|---|
| 2 | 2.1246714 | 2.1246714 | 2.2e-9 | 1.6e-10 | 6.9e-18 |
| 3 | 2.7047582 | 2.7047582 | 1.8e-9 | 1.8e-10 | 2.4e-17 |

The lambda agree to the ten digits printed. The constraint falls by a factor of 10 to 14.

### 9.4 Stop at D 18.058

Mode 3 fails the overlap test (0.047, constraint 1.2). The gap rule (0.05) did not fire: lambda_3 - lambda_2 was 0.479
at the last good D. By t5's rule for a lost overlap, one ellipse around the mean of the two upper rates (centre 0.46093,
half widths 0.07 and 0.12, 32 points, 4 columns) was run at D 18.058 (`logs/pair_18.058.out`): no complex zero, three
real zeros at rates 0.40843 (converged, constraint 1.2), 0.42840 (mode 2) and 0.48584 (|Mv| 1.6e-9, constraint 1.2). A
real-axis scan at M 32 (0.40 to 0.52, 49 values, `scan/d18.058_pol_m32.log`, the plan flag says NOT SETTLED) has sign
changes at 0.408, 0.428, 0.4713 to 0.4725 and 0.4850 to 0.4875. A tight ellipse at 0.4722 gives a fourth zero at 0.47244
(lambda 2.4678, |Mv| 6e-8, not converged). The two unconverged zeros are not rows of the table
(`dropped_unconverged_rows.csv`).

What this does and does not show: at M 32 and D 18.058 no physical mode 3 is found where the line puts it (rate 0.4934).
It is not shown that the mode has left the real axis or collided. Three non-physical real zeros sit within 0.08 of that
rate, two of them unconverged. The mode may also be under-resolved at M 32 at this D; no M 48 state exists there (a
polish takes about 3 h). The next step is a state between D 16.2684 and 18.058, and M 48 at D 18.058.

### 9.5 Not done

- M 64 at any D above 12 (no polished M 64 state; each takes about an hour on 2 threads at D 12).
- D 12.5, 13, 15 and 18: no stored states; the nearest were used (12.6413, 13.1786, 14.9287, 18.058).
- M 48 at D 18.058 and a state between D 16.2684 and 18.058.
- Mode 1 at M 48 (t5 asked for the two upper modes).

### 9.6 Forecast score

Written 04:10: no stop by the gap rule through D 18.058 (80%): right, the rule did not fire. All points with overlap
above 0.99 and constraint below 1e-8 (70%): wrong at D 18.058 (mode 3), and the constraint of mode 2 at D 16.2684 is
1.3e-8. The gap at 18.058 was forecast at 0.5 +- 0.1: not measurable, mode 3 was lost.
