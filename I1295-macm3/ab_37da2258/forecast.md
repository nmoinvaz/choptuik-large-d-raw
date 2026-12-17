# Forecast, written before the first run (2026-12-16 UTC, builds running)

Hypothesis (t5's): 37da2258 raised the tilted step's scratch series from 15 to 22 orders; on this machine the step then stalls in the tilted Taylor work.
Basis: my W40 run on main's kernel (multishoot 10.1.1) had Newton steps 1.39 and 1.44 times W5's (kernel multishoot 7.2.0) with 0.86 times the instructions retired and 0.86 GB more max resident (3.866 against 3.006 GB), and a factor 1.023 times W5's.
On mm5's M5 (4 threads), W37's tilted step took 3,234 to 3,488 s (`I1295-mac/kernel_ab/run6.log`, three kernels within 8%); that machine did not show it.
The change between pre and post is one commit in `hp/src/field.rs` and `model.rs`; other differences between W5's and W40's kernels (multishoot 8.1 to 10.1.1, multisolver 0.8 to 0.9.1, multidouble 9, 10) are not in this test.

| quantity | forecast | range | basis |
|---|---|---|---|
| pre build, wall (hp/build.sh) | 9 min | 6 to 20 | the 12-08 build (multishoot 7.2.0) took 7.9 min, the 12-15 build (10.1.1) 25.3 min |
| post build, wall | 9 min, within 15% of pre's (P 0.8) | 6 to 20 | same crates, two files differ |
| peak memory of a build (process tree RSS, sampled) | 6 GB | 3 to 9 | the 12-15 build peaked at 8.83 GB (tree), 9.09 GB (largest process) |
| a run's call seconds, pre | 4,300 | 3,400 to 5,500 | W5's Newton steps 4,184 and 4,386 s on this machine; the M5 3,234 to 3,488 s |
| a run's call seconds, post | 5,800 | 4,000 to 7,800 | W40's 1.39 to 1.44 times W5's |
| Jacobian seconds (call less LU and the residual), pre / post | 4,290 / 5,790 | the call's range | M5: the Jacobian is 99.5% of the call |
| LU seconds (either kernel) | 3 | 1 to 12 | M5 1.4 to 2.0 s at 4 threads |
| user CPU of a run, pre / post | 24,000 s / 33,000 s | 19,000 to 31,000 / 22,000 to 44,000 | 5.6 to 5.9 cores times the wall |
| max resident set, pre / post | 2.0 GB / 2.5 GB | 1.6 to 2.8 / 1.7 to 3.6 | M5 1.7 to 1.9 GB; W40's whole run was 0.86 GB above W5's |
| load average during a run (mean of the 60 s samples) | 6.6 | 5.5 to 9.0 | W40's factor, 6 threads: 6.5 to 8.3 |
| the two runs of one kernel, difference of the calls | 3% of the mean | 0.2 to 10% | M5: 0.5% (main), 7.8% (old) |
| post minus pre, mean of the two calls each, signed percent of pre | +35% | -5% to +60% | P(at least +20%) 0.6, P(at most +5%) 0.2, P(post faster than pre by 5% or more) 0.05 |
| max abs F after the step, pre / post | 4e-28 for both | 1e-28 to 2e-27; P(equal to 4 digits) 0.35 | F before 9.176e-28; the M5 kernels gave 8.010e-28 and 4.169e-28 |
| compare pre_1 with pre_4, post_2 with post_3 | both pass (P 0.97 each) | | the step is deterministic at fixed threads (rii.py runs repeated before) |
| compare pre_1 with post_2 | the bits differ (P 0.85); 26,000 of 29,441 dh entries | 1,000 to 29,441 | the recurrence sums in a different order; the step is J^-1 F, so one bit of J moves most entries |
| the control of compare (one ulp) | fires | | by construction |
| exit codes of the builds and the runs | 0 (P 0.9) | | risk: the old kernel refuses the state after oldshim (P 0.1) |
| whole schedule | 5.9 h of runs, 25 min of builds | 4.8 to 8.5 h | 2 x 4,300 + 2 x 5,800 s plus 35 s of setup each |

Reading rule, fixed now: post confirmed slower if both post calls exceed both pre calls by at least 20% and the two same-kernel runs agree within 10%; refuted if the means differ by 5% or less;
anything between is reported as inconclusive. One run pair per kernel, so no interval is quoted: the spread within a kernel is the only noise estimate.

## Scoring (written after the last run, from result_table.md)

| quantity | forecast | range | measured | in the range |
|---|---|---|---|---|
| pre build wall, min | 9 | 6 to 20 | 8.3 | 1 of 1 in range |
| post build wall, min | 9 | 6 to 20 | 8.4 | 1 of 1 in range |
| build peak sampled tree RSS, GB (pre, post) | 6 | 3 to 9 | 8.24 / 8.39 | 2 of 2 in range |
| call s, pre (pre_1, pre_4, pre_5) | 4,300 | 3,400 to 5,500 | 5,304.8 / 5,654.3 / 5,675.1 | 1 of 3 in range |
| call s, post (post_2, post_3) | 5,800 | 4,000 to 7,800 | 5,852.7 / 6,235.8 | 2 of 2 in range |
| Jacobian s, pre | 4,290 | 3,400 to 5,500 | 5,281.8 / 5,633.2 / 5,652.0 | 1 of 3 in range |
| Jacobian s, post | 5,790 | 4,000 to 7,800 | 5,830.3 / 6,216.4 | 2 of 2 in range |
| LU s, all five | 3 | 1 to 12 | 2.8 / 2.2 / 2.3 / 2.3 / 2.4 | 5 of 5 in range |
| user CPU s, pre | 24,000 | 19,000 to 31,000 | 30,837 / 32,941 / 32,524 | 1 of 3 in range |
| user CPU s, post | 33,000 | 22,000 to 44,000 | 33,605 / 34,496 | 2 of 2 in range |
| max resident GB, pre | 2.0 | 1.6 to 2.8 | 1.84 / 1.87 / 1.83 | 3 of 3 in range |
| max resident GB, post | 2.5 | 1.7 to 3.6 | 1.88 / 1.87 | 2 of 2 in range |
| load mean over a run, all five | 6.6 | 5.5 to 9.0 | 9.25 / 11.36 / 15.55 / 8.55 / 16.22 | 1 of 5 in range |
| two runs of one kernel, spread of calls as % of mean (pre of three, post of two) | 3 | 0.2 to 10 | 6.7 / 6.3 | 2 of 2 in range |
| post minus pre, % of pre (all three pre; pre_4 and pre_5) | +35 | -5 to 60 | +9.0 / +6.7 | 2 of 2 in range |

- max abs F after: forecast 4e-28 for both (1e-28 to 2e-27; P(equal to 4 digits) 0.35). Measured pre 8.01e-28 (all three runs), post 1.563e-27 (both): in range, not equal.
- compare pre_1 with pre_4, post_2 with post_3: forecast both pass (P 0.97 each). Measured both pass; pre_5 also passes against pre_1 and pre_4.
- compare pre_1 with post_2: forecast bits differ (P 0.85), 26,000 of 29,441 dh entries (1,000 to 29,441). Measured: all 29,441 dh entries differ (the top of the range) and all 29,441 dl entries.
- control of compare fires: 4 of 4 compare runs print the control line as passing.
- exit codes (from the .exit files): build_pre 0, build_post 0, pre_1 0, post_2 0, post_3 0, pre_4 0, pre_5 0; the stopped warm pre_5 is not counted (attempt1_pre5_warm/).
- whole schedule: forecast 5.9 h of runs for four runs (4.8 to 8.5 h). Measured: the four runs' real time 6.46 h; with pre_5 8.05 h; builds 16.7 min against 25.
- reading rule: inconclusive with all three pre runs and with pre_1 set aside (result_table.md).

What missed most: the point forecast of the post-minus-pre difference (+35%) against +9.0% (all three pre) and +6.7% (pre_4 and pre_5); the pre calls (4,300) against 5,305 to 5,675; the load (6.6) against means of 8.6 to 16.2; and post's resident set (2.5 GB), which was not larger than pre's.
