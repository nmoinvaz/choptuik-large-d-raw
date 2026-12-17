# Result table (made by result_table.py from the files of this folder)

Kernel pre = c898bc3b, post = 37da2258. One tilted Newton step on W37, 6 threads, `--match out --plan stored`. TB = the kernel's Thermal Budget (unit not verified), read back from the unified log (`thermal_unified_log.txt.gz`); GHz = cycles elapsed over user CPU seconds (the mean clock of the cores that ran the threads); `cap` = the kernel logged none in the 5 s before, i.e. at its 65,000 cap.

| run | start UTC | call s | Jacobian s | LU s | user s | instr | cycles | IPC | GHz | load med | load mean | load max | share >9 | TB +0 s | TB +120 s | TB median in run | mA | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pre_1 | 12-16 17:54 | 5,304.8 | 5,281.8 | 2.8 | 30,837 | 1.521e+14 | 5.677e+13 | 2.680 | 1.841 | 7.12 | 9.25 | 38.2 | 27% | cap | 7,144 | 7,209 | +14 | loaded from 19:08 |
| post_2 | 12-16 19:33 | 5,852.7 | 5,830.3 | 2.2 | 33,605 | 1.283e+14 | 6.321e+13 | 2.030 | 1.881 | 7.50 | 11.36 | 28.4 | 39% | 2,556 | 8,461 | 7,388 | -13 | budget 2.5k at start |
| post_3 | 12-16 21:20 | 6,235.8 | 6,216.4 | 2.3 | 34,496 | 1.284e+14 | 6.59e+13 | 1.948 | 1.910 | 11.71 | 15.55 | 77.6 | 64% | cap | 13,958 | 6,969 | -33 |  |
| pre_4 | 12-16 23:08 | 5,654.3 | 5,633.2 | 2.3 | 32,941 | 1.522e+14 | 6.033e+13 | 2.522 | 1.831 | 7.37 | 8.55 | 24.6 | 21% | cap | 9,032 | 6,712 | +3 |  |
| pre_5 | 12-17 00:57 | 5,675.1 | 5,652.0 | 2.4 | 32,524 | 1.522e+14 | 6.086e+13 | 2.500 | 1.871 | 7.99 | 16.22 | 81.2 | 47% | cap | 10,652 | 6,742 | -6 | cool start after a stopped warm try |

| run | max resident GB | F before | F after |
|---|---|---|---|
| pre_1 | 1.84 | 9.176e-28 | 8.01e-28 |
| post_2 | 1.88 | 9.176e-28 | 1.563e-27 |
| post_3 | 1.87 | 9.176e-28 | 1.563e-27 |
| pre_4 | 1.87 | 9.176e-28 | 8.01e-28 |
| pre_5 | 1.83 | 9.176e-28 | 8.01e-28 |

Kernel means, post minus pre as a signed percent of pre (mean of each kernel's runs):

| pre set | pre call s | post call s | call | instructions | cycles | IPC |
|---|---|---|---|---|---|---|
| pre, all three runs (pre_1, pre_4, pre_5) | 5,544.7 | 6,044.2 | +9.0% | -15.6% | +8.8% | -22.5% |
| pre, pre_1 set aside (pre_4, pre_5) | 5,664.7 | 6,044.2 | +6.7% | -15.7% | +6.5% | -20.8% |

Reading rule from forecast.md (fixed before the first run): confirmed if both post calls exceed both pre calls by at least 20% and the same-kernel runs agree within 10%; refuted if the means differ by 5% or less; otherwise inconclusive.

| pre set | smallest post call over largest pre call | spread of pre calls (max-min over mean) | spread of post calls | means differ by | verdict |
|---|---|---|---|---|---|
| pre, all three runs (pre_1, pre_4, pre_5) | +3.1% | 6.7% | 6.3% | +9.0% | inconclusive |
| pre, pre_1 set aside (pre_4, pre_5) | +3.1% | 0.4% | 6.3% | +6.7% | inconclusive |

Calls in order, fastest first: pre_1 5,304.8, pre_4 5,654.3, pre_5 5,675.1, post_2 5,852.7, post_3 6,235.8.

Compares (`bench_step.py compare`, each with its one-ulp control):

- `compare_pre.log`: OK   pre_4: the same bits as pre_1; OK   control: one ulp on dh[38] compares unequal; rc 0
- `compare_post.log`: OK   post_3: the same bits as post_2; OK   control: one ulp on dh[38] compares unequal; rc 0
- `compare_pre_post.log`: FAIL post_2: 29441 entries of dh differ from pre_1; OK   control: one ulp on dh[38] compares unequal; rc 1
- `compare_pre145.log`: OK   pre_4: the same bits as pre_1; OK   pre_5: the same bits as pre_1; OK   control: one ulp on dh[38] compares unequal; rc 0

Builds: pre 8.3 min, peak sampled tree RSS 8.24 GB; post 8.4 min, peak sampled tree RSS 8.39 GB.
