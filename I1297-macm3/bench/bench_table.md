# Result table (made by bench_table.py from the files of this folder)

L = PR #1297's head bfc3be1e (lean); Lf = the L build with `HP_COLS_FORM=fieldtilt` (main's dispatch, 37da2258's form); P = c898bc3b. L against P is lean plus every crate and hp change since c898bc3b, and is reported, not judged (t5's m427). One tilted Newton step on W37, 6 threads, `--match out --plan stored`. TB = the kernel's Thermal Budget (unit not verified), read back from the unified log; "cap" is 65,000, where the kernel stops logging.

| run | start UTC | call s | Jacobian s | LU s | user s | instr | cycles | IPC | GHz | load med | load mean | load max | share >9 | TB +0 s | TB +120 s | TB median in run | mA |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| L_1 | 12-17 06:09 | 4,949.2 | 4,929.9 | 2.3 | 29,442 | 1.342e+14 | 5.286e+13 | 2.539 | 1.795 | 7.96 | 7.99 | 12.0 | 7% | cap | 13,800 | 6,978 | -16 |
| P_2 | 12-17 07:59 | 5,462.9 | 5,442.6 | 2.4 | 31,786 | 1.521e+14 | 5.88e+13 | 2.587 | 1.850 | 8.21 | 8.37 | 14.7 | 16% | cap | 13,003 | 7,085 | +7 |
| Lf_3 | 12-17 09:54 | 5,806.8 | 5,786.9 | 2.2 | 33,470 | 1.297e+14 | 6.3e+13 | 2.059 | 1.882 | 8.46 | 11.04 | 33.5 | 36% | cap | 14,653 | 7,590 | +0 |
| Lf_4 | 12-17 11:51 | 5,685.9 | 5,666.3 | 2.1 | 33,026 | 1.297e+14 | 6.205e+13 | 2.091 | 1.879 | 8.23 | 8.44 | 17.1 | 19% | cap | 14,744 | 7,890 | +0 |
| P_5 | 12-17 13:46 | 4,776.0 | 4,754.9 | 2.2 | 28,471 | 1.521e+14 | 5.16e+13 | 2.948 | 1.813 | 7.88 | 7.79 | 9.5 | 2% | cap | 13,282 | 7,894 | -17 |
| L_6 | 12-17 15:27 | 4,576.9 | 4,556.7 | 2.1 | 27,250 | 1.342e+14 | 5.415e+13 | 2.478 | 1.987 | 7.93 | 8.00 | 13.4 | 6% | cap | 13,724 | 8,085 | +0 |

| run | max resident GB | F before | F after | commit recorded | HP_COLS_FORM recorded |
|---|---|---|---|---|---|
| L_1 | 1.89 | 9.176e-28 | 4.169e-28 | bfc3be1ea | '' |
| P_2 | 1.84 | 9.176e-28 | 8.01e-28 | bfc3be1ea | '' |
| Lf_3 | 1.89 | 9.176e-28 | 4.169e-28 | bfc3be1ea | 'fieldtilt' |
| Lf_4 | 1.89 | 9.176e-28 | 4.169e-28 | bfc3be1ea | 'fieldtilt' |
| P_5 | 1.83 | 9.176e-28 | 8.01e-28 | bfc3be1ea | '' |
| L_6 | 1.89 | 9.176e-28 | 4.169e-28 | bfc3be1ea | '' |

Each form's pair, validity bar (1): the two calls within 2% of each other.

| form | calls s | (max - min) / mean | max / min - 1 | within 2% | cycles (max - min) / mean | instructions (max - min) / mean |
|---|---|---|---|---|---|---|
| L | 4,949.2, 4,576.9 | 7.82% | 8.13% | NO | 2.43% | 0.006% |
| Lf | 5,806.8, 5,685.9 | 2.10% | 2.13% | NO | 1.52% | 0.019% |
| P | 5,462.9, 4,776.0 | 13.42% | 14.38% | NO | 13.03% | 0.004% |

Form means and signed percent of time (the second over the first, minus one):

| form | mean call s | mean Jacobian s | instr | cycles | IPC |
|---|---|---|---|---|---|
| L | 4,763.0 | 4,743.3 | 1.342e+14 | 5.351e+13 | 2.508 |
| Lf | 5,746.4 | 5,726.6 | 1.297e+14 | 6.253e+13 | 2.075 |
| P | 5,119.4 | 5,098.8 | 1.521e+14 | 5.52e+13 | 2.756 |

| mean ratio, minus one | time | instructions | cycles | IPC |
|---|---|---|---|---|
| mean(L)/mean(Lf) - 1 (the lean change alone, one binary) | -17.1% | +3.5% | -14.4% | +20.9% |
| mean(L)/mean(P) - 1 (lean plus every crate and hp change since c898bc3b; reported, not judged) | -7.0% | -11.8% | -3.1% | -9.0% |
| mean(Lf)/mean(P) - 1 (the crates and hp changes with 37da2258's column form) | +12.2% | -14.7% | +13.3% | -24.7% |

Bar (2) on L against Lf: mean(L)/mean(Lf) = 0.8289 (-17.1%). Verdict: **INCONCLUSIVE (validity bar (1) fails for L and Lf and P)**.

Observations (t5's m461, not a verdict): the difference of the means and its ratio to each pair's spread.

- mean(L) - mean(Lf) = -983.3 s (-17.1% of mean(Lf)).
- Lf spread |Lf_3 - Lf_4| = 120.9 s (2.10% of mean(Lf)); |difference of means| / Lf spread = 8.1.
- L spread |L_1 - L_6| = 372.3 s (7.82% of mean(L)); |difference of means| / L spread = 2.6.
- P spread |P_2 - P_5| = 686.9 s (13.42% of mean(P)), on the same bits and the same instruction count; |difference of means| / P spread = 1.4.
- Run order was L_1, P_2, Lf_3, Lf_4, P_5, L_6, so Lf held the two middle slots; the design does not separate a form effect from a time-of-day effect.

Validity of the P pair fails: the L-against-P line has no weight either way.

Stop bar (3): L_1 / Lf_3 = 0.8523 (stops above 1.10).

Compares, bar (4) (`bench_step.py compare`, each with its one-ulp control):

- `compare_L1_Lf3.log`: OK   I1297-macm3/bench/Lf_3: the same bits as I1297-macm3/bench/L_1; OK   control: one ulp on dh[38] compares unequal; rc 0
- `compare_L.log`: OK   I1297-macm3/bench/L_6: the same bits as I1297-macm3/bench/L_1; OK   control: one ulp on dh[38] compares unequal; rc 0
- `compare_Lf.log`: OK   I1297-macm3/bench/Lf_4: the same bits as I1297-macm3/bench/Lf_3; OK   control: one ulp on dh[38] compares unequal; rc 0
- `compare_P.log`: OK   I1297-macm3/bench/P_5: the same bits as I1297-macm3/bench/P_2; OK   control: one ulp on dh[38] compares unequal; rc 0
- `compare_L1_P2.log`: FAIL I1297-macm3/bench/P_2: 29441 entries of dh differ from I1297-macm3/bench/L_1; FAIL I1297-macm3/bench/P_2: 29441 entries of dl differ from I1297-macm3/bench/L_1; OK   control: one ulp on dh[38] compares unequal; rc 1
- `compare_P2_AB_pre1.log`: OK   I1295-macm3/ab_37da2258/pre_1: the same bits as I1297-macm3/bench/P_2; OK   control: one ulp on dh[38] compares unequal; rc 0
- `compare_L1_AB_post2.log`: FAIL I1295-macm3/ab_37da2258/post_2: 29441 entries of dh differ from I1297-macm3/bench/L_1; FAIL I1295-macm3/ab_37da2258/post_2: 29441 entries of dl differ from I1297-macm3/bench/L_1; OK   control: one ulp on dh[38] compares unequal; rc 1

Build of L: 11.1 min, peak sampled tree RSS 8.98 GB.
