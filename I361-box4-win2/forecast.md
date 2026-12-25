# Forecasts (written before the runs they name)

## F1, 2026-12-24 19:23 UTC: the bounds against e, before any certificate

Source: `forecast.py` -> `forecast_table.txt` (norms of I361-modes/single_D at D = inf and 200, linear in e). Nothing
here is a bound.

Reading of the stored D = 200 run (J 72, M 33, M2 151, d1 24): the near column next to the block, 0.886, is the
high-power value 0.72 plus a cut of 0.14, and the cut is the power cut. So d1 = 36 in place of 24 should remove it.

| D | J | M | M2 | block | next to block | high powers | high harm. (land) | omega | R | C | closes |
|---|---|---|----|------|------|------|------|------|------|------|------|
| 200 | 66 | 31 | 101 | 0.155 +- 0.03 | 0.79 +- 0.04 | 0.747 +- 0.005 | 0.6 +- 0.25 | 0.004 | 1e-14 (x100) | 6e9 (x3) | yes, Z 0.79 |
| 150 | 72 | 31 | 101 | 0.18 +- 0.05 | 0.85 +- 0.04 | 0.805 +- 0.01 | 0.7 +- 0.3 | 0.008 | 1e-14 (x1000) | 2e10 (x3) | yes, Z 0.85 |
| 120 | 90 | 31 | 101 | 0.2 +- 0.08 | 0.86 +- 0.05 | 0.814 +- 0.02 | ? | 0.02 | | 5e10 (x5) | yes, Z 0.86 |
| 100 | 90 | 31 | 101 | 0.25 | 0.95 +- 0.06 | 0.91 +- 0.02 | ? | | | 1.4e11 | marginal |
| 80 | 120 | 31 | 101 | 0.3 | 1.01 +- 0.08 | 0.96 +- 0.03 | ? | | | 7e11 | no |

Where the program stops: the high-power bound tends to e |c|^2/rho = 55 e as J grows, so no J closes below D of
about 60, and J <= 120 does not close below D of about 85 to 95.

Ranges (on the box = at the nodes + interpolation, taken as +0.05 to +0.06 with K = 12):
- [200, 299.6], J 66: Z on the box 0.85 +- 0.05, closes.
- [150, 200], J 72: 0.91 +- 0.05, closes.
- [120, 150], J 90: 0.92 +- 0.06, closes.
- [100, 120], J 120: 0.93 +- 0.07, marginal in time and Z.

Cost: a D = 200 point here 20 to 60 min on one thread (dh170 took 124 min at J 72, M2 151).
Centres: 5 to 8 min each.

## Score of F1 at D = 200 (logs/f200.log, logs/diag200.log; J 66, M2 101, d1 36)

block 0.138 (forecast 0.155 +- 0.03: in). next to the block 0.927 (0.79 +- 0.04: **out**). high powers 0.757
(0.747 +- 0.005: out by 0.005). high harmonics 1.22 (0.6 +- 0.25: **out**). omega 0.0096 (0.004: out). |X'A| 4.52e5 (4.5e5).
Why: the "cuts 0.14" of the old log is a maximum over columns at large mu, not of the column j = J+1, whose power cut is
0.027 at d1 24 and 0.0007 at 36. So that column is itself 1.2 x the high-power bound. High harmonics is gain 0.40 +
slope 0.10 + e-part 0.65 + moved 0.06 at M2 101, and the e-part is (2J+3) e Op/x: M2 must grow with J. `land` adds
2e-4 at D = 200.

## F2, 2026-12-24 20:25 UTC: the point D = 200 with J 76, M 31, M2 141, d1 28

block 0.14 +- 0.02, next to the block 0.845 +- 0.03, high powers 0.685 +- 0.01, high harmonics 0.85 +- 0.04, omega
0.01 +- 0.01, R 6e-15 (x/ 3), C 6e9 (x/ 2), Z 0.85: closes. 40 +- 20 min on one thread, under 4 GB.

Note 2026-12-24 20:48 UTC: the machine has 4 GB free (the other sessions' jobs hold 6.5 GB each); the session's wait
shell was stopped for it, the runner (started by WMI) and the job were not.

## Score of F2 (logs/cert200.log, 2026-12-24 21:21 UTC): the point D = 200 closes

block 0.1337 (0.14 +- 0.02: in), next to the block 0.8261 (0.845 +- 0.03: in), high powers 0.6957 (0.685 +- 0.01: out
by 0.001), high harmonics 0.8447 (0.85 +- 0.04: in), omega 0.0096 (in), R 5.54e-15 (in), C 5.57e9 (in), Z 0.8447 (0.85:
in), r 7.1e-14. 54 min (40 +- 20: in), peak commit 4.18 GB. Exit 0.
The old program's D = 200 run (J 72, M 33, M2 151, dh170, 124 min) had Z 0.8856.

## F3, 2026-12-24 21:25 UTC: range 4 = [21/6250, 1/198], J 76, M 31, M2 141, d1 28, K 12, N 41

At the nodes, at D = 200: near 0.83, high 0.70, wide 0.85 +- 0.01. On the box: near 0.92 +- 0.05 (overhead of the three
boxes 0.14, 0.23, 0.12 at N 25, 25, 61), R on the box below 1e-11, C 6e9, r below 3e-11: closes.
A sample 55 min; 41 samples on 8 processes 4.7 h.

## Score of F3's N (logs/box4-bprobe.log, 2026-12-24 23:01 UTC): N = 41 does not close

With the polynomial of the 12 nodes, B is finite on the ellipses 3, 4, 5 only (B 3.5e10 at 5). A near column of 0.83 at
the nodes gives on the box: N 41 1.086, N 49 1.0004, N 55 0.963, N 61 0.938. The forecast 0.92 took the overhead of the
third box, whose ellipses reach further.

## F4, 2026-12-24 23:03 UTC: range 4 with J 76, M 31, M2 131, d1 28, K 12, N 55

M2 131 in place of 141 for cost (the sweep goes as N1^2 Lm^2 J M2: -18%). At the end node (D 200): near 0.83 +- 0.01,
high 0.70, wide 0.935 +- 0.02. On the box: near 0.965 +- 0.015, Z = the larger of near and wide < 1: closes.
A sample 45 +- 10 min, 3.6 GB; 55 samples on 8 processes 5.2 h (7 processes 5.9 h).

## F5, 2026-12-24 23:05 UTC: the points D = 175 and D = 150

high = (1/(2J+3) + e) 59.66 + 0.01; the next column 1.19 high; the e part of the high harmonics goes as e(2J+3)/x.

| D | J | M2 | block | next to block | high powers | high harm. | Z | C | R | closes | time | GB |
|---|---|----|------|------|------|------|------|------|------|------|------|------|
| 175 | 76 | 141 | 0.14 +- 0.02 | 0.875 +- 0.02 | 0.740 +- 0.01 | 0.915 +- 0.02 | 0.915 | 7e9 (x/ 2) | 6e-15 (x/ 10) | yes | 55 +- 15 min | 4.2 |
| 150 | 84 | 171 | 0.15 +- 0.03 | 0.90 +- 0.03 | 0.762 +- 0.01 | 0.82 +- 0.05 | 0.90 | 1e10 (x/ 3) | 6e-15 (x/ 30) | yes | 120 +- 30 min | 6.5 |

Note 2026-12-24 23:36 UTC: memory has not freed (2.7 GiB available, 12 python processes of another session hold about
70 GB). Claude Code stopped the session's memory wait for it; the runner (WMI) and the sample run on. t5 told by hc:
range 4 needs 6 h on 7 to 8 processes and must start by about 01:30 UTC, or about 41 h on one.

## F6, 2026-12-24 23:39 UTC: the order of the run, and the bar of the first hard sample (t5's order)

One process: the middle sample (27), then the end node 0 (D 200, the hardest), then the gate (gate.py), then nodes 1 to
54 from the hardest down, the four control samples, the ten centers of the third box. Eight processes once 40 GB are
free, keeping 8 GB free. D = 175 and 150 are not queued.

Bar (gate.py, on samples 0 and 27): the join's formulas and Lemma 2 close, Z < 1 on the box. If not, nothing else of the
range runs and t5 is told. Forecast for sample 0: own 0.83 +- 0.01, high 0.70 +- 0.01, wide 0.935 +- 0.02, R 6e-15
(x/ 5); Z on the box 0.965 +- 0.015; passes. About 45 to 60 min.

## Score of F6's sample 27, and F7, 2026-12-25 00:06 UTC

Sample 27 at dN 30 (logs/old_dN30/box4-s55-27.log, 2851 s): near 0.7345, high 0.6446, wide 0.8452, R 3.3e-15, and tau
2.55e+01: the join cannot close. Node 0 was stopped after 65 s. tau is the price of freezing H above N = Jc + dN, and
dN 30 is nk_point.py's default; the third range ran with --dN=110, which I did not carry over. tauprobe.py
(logs/tauprobe.log): tau at the middle node 25.5, 0.66, 0.018, 6.4e-4 for dN 30, 50, 70, 90.

F7: all of range 4 with --dN=110 (N = 240), nothing else changed. tau below 1e-3 at both ends; near, high and wide as at
dN 30 to 0.001. A sample 52 +- 10 min, under 4.2 GB. The bar of node 0 as in F6.

## Gate at dN 110: failed, 2026-12-25 03:55 UTC (logs/old_dN110)

Near columns on the box 0.9589 (F6: 0.965 +- 0.015), sample 0: own 0.8261, high 0.6959, wide 0.9488, R 5.54e-15 (F6 in all).
X'F on the box 1.37e-10, so Z + C r = 38: F6's "passes" was wrong. tau_F at the middle node is 5.2e-11 (node 0: 4.1e-15);
I had not put it into F6.

## F8, 2026-12-25 03:56 UTC: the second gate, written before the probe's values and the rerun (t5's bars)

X'F on the box at most 3e-14, near columns on the box below 0.97, and the join's formula with the middle node's tau and
ellipse bounds: Z + C r < 1 (gate.py). dN 170 unless the probe says otherwise. Probe forecast: tau_F at the middle node
falls about 38x per 20 of dN, so 1.4e-12, 3.6e-14, 1e-15 at dN 130, 150, 170; a floor instead means precision, and I stop.
Forecast at dN 170: near 0.959 +- 0.003, X'F on the box 1.1e-14 (x/ 2), Z + C r 0.9596 +- 0.003; passes.
A sample 50 +- 12 min, under 4.3 GB.

Score of F8's probe, 04:09 UTC (logs/tauprobe2.log): tau_F at the middle node 5.18e-11, 1.35e-12, 3.53e-14, 9.20e-16 at
dN 110, 130, 150, 170 (F8: 1.4e-12, 3.6e-14, 1e-15): in. A steady factor 38 per 20, no floor. dN 170. The new gate on
the dN 110 samples exits 1, as it must (logs/box4-gate-bars-dN110.log).

Score of F8, 05:00 UTC (logs/box4b-gate.log): PASS. Near 0.9589 (0.959 +- 0.003: in), X'F on the box 1.43e-14 (1.1e-14
x/ 2: in), Z + C r 0.9628 (0.9596 +- 0.003: out by 0.0002; C r is 0.0039), a sample 48 min and 3.84 GB (in). The spoiled
gate exits 1. F9: 57 jobs on 8 processes from 04:59, 48 to 60 min each: the last ends between 11:00 and 12:30 UTC.

## F10, 2026-12-25 05:52 UTC: the spot probe on range 4 (nk_box_probe.py spot, 25 e, after the samples)

No column of the finished run above its bound (exit 0), and with every bound halved it fails (exit 1). Largest ratio at a
node about 1 (the node columns are the same quantity). 20 to 60 min each, under 4 GB.

## F11, 2026-12-25 11:59 UTC: nk_box.py margin on range 4 (t5's order), 55 nodes, --procs=4

The largest rise of E's contraction constant on its ball is 1.001 (between 1.0002 and 1.003; ranges 1 to 3: 1.00003,
1.00008, 1.0004), under the 1.02 allowed: exit 0. With --mutate=tight (cap 1.0): exit 1. 40 +- 20 min each, under 16 GB
in all.

Score of F11, 12:58 UTC: the rise at nodes 0 to 3 is 1.00000104 (1.001, 1.0002 to 1.003: out, far too high).
A node took 55 CPU-min (40 +- 20 for all 55: out by 20 times). t5 stopped the full run at 12:56: the assert in State
carries the claim. assertq: with q / 1.02 in the assert a sample stops with AssertionError, exit 1 (logs/assertq.log).

## Score of F5, 13:58 UTC (logs/pt175.log, logs/pt150.log): both points close

D 175: block 0.1436 (0.14 +- 0.02: in), next to block 0.9076 (0.875: out), high powers 0.7392 (0.740: in), high harm.
0.9476 (0.915: out), Z 0.9476 (out), C 8.97e9 (in), R 8.80e-15 (in), 66 min (in), 4.18 GB.
D 150: block 0.1562 (in), next 0.9575 (0.90 +- 0.03: out), high powers 0.7645 (in), high harm. 0.9089 (0.82 +- 0.05:
out), Z 0.9575 (out), C 1.70e10 (in), R 1.72e-14 (in), 119 min (in), 6.56 GB.
The next column is high powers x 1.23 at D 175 and x 1.25 at D 150, not the 1.19 assumed.

## F12, 13:58 UTC: a box from D 200 down to 175, e in [1/198, 1/173] (not started)

J 76, M 31, M2 141, d1 28, dN 170, K 10. At the nodes, D 175 end: near 0.908, high 0.739, wide 0.949 (M2 141; M2 131
would put wide above 1). The box is 0.43 times as wide as range 4, so the ellipse bounds should reach about R 8 to 12
in place of 5 (not measured). Near on the box under 0.97 needs a factor under 1.057: N = 61 (55 to 67), near 0.965 on
the box, Z + C r about 0.97. A sample 65 +- 10 min, 4.3 GB; 61 samples and 4 controls about 72 core-hours (60 to 90),
centers and inverses about 3: 9 h on 8 processes. With J 84, M2 151 the near column is about 0.87 and N = 45 (43 to 49)
would do, at 1.7 h a sample: about 80 core-hours. Before either, the box's centers, inverses and bprobe (about 1
core-hour) give B on the ellipses and fix N.
