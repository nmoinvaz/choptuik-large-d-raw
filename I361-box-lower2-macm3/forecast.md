# Forecasts, task "second box program toward D 200" (#361), macm3

Started 2026-12-24 23:02 UTC. Cap 6 h: stop by 2026-12-25 05:02. Times UTC.

## F0, before any run

From stored records only (`diag/model.py`, `diag/model.log`):

- Z at column (J+1, 1) is about K (1 + (2J+1) e)/(2J+1), with K 80 to 85.
- Lemma 1's contraction is q = 88 d e_r, d = 1/(1 - e1 (2J+4)), e_r = the midpoint plus the disc radius. The program
  gives up between 0.90 and 0.95.

| target | J | disc | rho | nu1 | expected |
|---|---|---|---|---|---|
| just above 9/2500 | 66 | 1/2000 | 5/128 | 91 | closes, Z 0.90 to 0.92, q 0.82 |
| e = 1/250 (D 252) | 66 | 1/2000 | 5/128 | 91 | Lemma 1 fails (q 1.02) |
| e = 1/250 (D 252) | 66 | 1/4000 | 5/128 | 91 | closes with little room: q 0.89, Z 0.95 to 0.98 |
| e = 1/198 (D 200) | any | any | 5/128 | 91 | does not close: at J 66 q is at least 1.55 and Z 1.01 to 1.07 |

- The second program has no parameter called M2. Its counterpart is nu1 = 91, and the far-harmonics bound (0.13) is
  far from 1, so it stays.
- rho stays 5/128. A smaller rho lowers q but raises the block part of Z, which goes as 1/rho. A larger one does the
  reverse. So I expect no rho to close D 200.
- D 200 therefore needs a program change, not a setting. Expected lowest D: 250 to 265.
- Interval: n = 3485, about 10 GB, 7 to 9 min on 1 thread. No new center is needed up to 1/250: `centre_r3` of the
  last task covers [21/6250, 1/250].
- On (1 - Z)^2 > 2 Z2 Y0 at Z2 2.3e10: Y0 1e-14 allows Z up to 0.978.

The intervals are run with the program of b1e7dc032 (sha256 7c2be774), the one behind the 32 stored records, since
`cover` wants one program. The branch's program differs from it only in accepting an interval of zero width.

## F1, the first two intervals (written before them)

Both on `centre_r3` of the last task (range [21/6250, 1/250]) cut in 16, width 4e-5. Intervals 6 to 15 are
[9/2500, 1/250], so no new center is needed if the top one closes.

| run | range | disc, pd | expected | time |
|---|---|---|---|---|
| p6, t5's step 2 | [9/2500, 0.00364] | 1/2000, 9 | closes: q 0.82, Z 0.90 | 8 min |
| p15, hardest end | [0.00396, 1/250] | 1/4000, 11 | closes with little room: q 0.89, Z 0.93 to 0.98 | 9 min |

At 1/4000 the disc is 12.5 half widths, so degree 9 would put about 0.09 into Z. Degree 11 puts under 0.001.

Score p6 (23:24): closes, Z 0.9013 at (67, 1) (forecast 0.90), r in [1.0e-13, 5.2e-12]. Time 19 min against 8: the
machine also runs another job's solver on 3 threads and two more Python runs.

Score p15 (23:40): closes, Z 0.9429 at (67, 1) (forecast 0.93 to 0.98), Delta(1/250) = 1.68463267045. So e = 1/250
closes, as forecast for the disc 1/4000. Time 15 min.

## F2, the queue and the stop (23:41)

- `queue.sh`: intervals 7 to 14 of the same cut, disc 1/2000 up to e = 0.00376 and 1/4000 above. All close, Z from
  0.90 to 0.94. 8 runs of 13 to 16 min: about 01:45.
- Above 1/250: a center on [1/250, 41/10000] (degree 9, J_c 80). At J 66 on the disc 1/4000, Lemma 1's q is 0.91 at
  e = 0.00403 and 0.93 at 0.0041, so it fails somewhere in [0.0040, 0.0041]. Z is not near 1 there (0.95). Center:
  about 20 min.

## F3, above 1/250 (00:26)

Disc step only (`diag/disc_only.py`) on `centre_r4` [1/250, 41/10000] cut in 2, J 66, disc 1/4000, degree 11.
Forecast q of Lemma 1: 0.90 on the lower half (closes), 0.93 on the upper half (may fail).

Score F3 (00:26 to 00:32): Lemma 1 closes on both halves; my 0.93 was too high for a fail. Where it stops, on the
upper half (midpoint 0.004075), in e_r = midpoint + disc radius (`diag/scan_lemma.sh`, logs/scan_J*.log):

| J | closes at | fails at |
|---|---|---|
| 60 | e_r 0.004551 | 0.004601 |
| 66 | e_r 0.004338 | 0.004361 |
| 72 | none below | 0.004200 |

## F4, after the queue (00:33)

- [1/250, 0.00405] and [0.00405, 41/10000], J 66, disc 1/4000, degree 11: both close, Z 0.96 and 0.965 (interpolation
  part 0.012 at r = 10). `--probe=12` on the upper one: all 36 norms below their bounds. 2 runs of about 22 min.
- Controls on the upper one, each exit 1: e0centre at Lemma 1, drope Y0 of order 1e2, ainv Z of order 1e4, noinverse
  some probe columns above. About 70 min.
- e = 1/198 is not reachable with this program at any J: Lemma 1 needs e below about 0.0046 at J 60 and less at larger
  J, and Z below 1 at 0.00505 needs J of 70 or more.

Score F2 (01:35): intervals 6 to 15 all close. Largest Z 0.9429 at (67, 1), as forecast.

## F5, above 41/10000 (01:36)

The queue ran faster than forecast (6.5 min an interval at lower load), so one more range fits before the cap.
[41/10000, 21/5000]: new center `centre_r5` (degree 9, J_c 80), then 5 intervals, J 66, disc 1/8000, degree 11.
The top disc reaches e_r 0.00432, inside the 0.004338 at which Lemma 1 closes. Z at (67, 1) 0.96, at e = 21/5000
(1 - Z)^2 about 0.0016 against 2 Z2 Y0 about 6e-4: all five close. Center 20 min, intervals 35 min.

## Final score (03:42)

| forecast | made | found |
|---|---|---|
| F0: J 66 closes just above 9/2500 | yes | yes, Z 0.901 |
| F0: e = 1/250 needs disc 1/4000, little room | Z 0.94 | yes, Z 0.943 |
| F0: e = 1/198 does not close at any J, disc or rho | program change | not run; Lemma 1 scans agree |
| F0: lowest D 250 to 265 | | 240.1: past 1/250 more than I expected, Lemma 1's q had room |
| F0: interval 7 to 9 min, 10 GB | | 6.5 to 23 min by load, 9.4 to 10.5 GB |
| F4: the two above 1/250 close, Z 0.96, 0.965 | | 0.960, 0.967; probe 0 of 12 above |
| F4: controls exit 1 | | all four |
| F5: [41/10000, 21/5000] closes, Z 0.96, (1 - Z)^2 0.0016 | | closes, Z 0.966, 0.0011 |
