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
