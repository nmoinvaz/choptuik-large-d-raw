# I1198 plan: the coherent error of the dd rows of D 61.03-67.77 (written 09:01 UTC 5 Dec, before any measurement of this task)

Question (#1198): is the coherent error of the 342 dd rows of D 61.03-67.77 within the 3e-15 that the Delta_inf bar assumes
(notes/DINF_WINDOW.md N3: +3e-15 above D 60.1 stays inside the bar, N4: 3e-14 does not)? Main at d3b90313, checkout choptuik-1198.

## 1. What exists (checked in main and the raw clone)

| item | where | content |
|---|---|---|
| the 342 rows | hp/data/delta_dd.csv | T48-pilotB 23 rows (D 61.040455-61.626251, cloud, kc 154) and T48-up70 319 rows (D 61.658651-67.767091, Mac); err 2e-15 "check" on all: a constant carried from checks at D 7-17, 40 and 40-60, not computed at these D |
| a state per row | hp/data/large_d/up70_D*.npz | 344 files (13 KB, M 32, kt 36, 769 unknowns, the layout of the #1192 nodes); every one of the 319 up70 rows has one to 2e-6 in D; 25 more are the left-out points. Layouts: kc 152 ks 100 (D 61.68-63.05), kc 150 ks 100 (63.10-67.42), kc 146 ks 130 (67.43-67.78, the pin family's kc) |
| no state | | the 23 pilotB rows (D 61.04-61.63): none in main, none found in the raw clone; the nearest state is up70_D61.6587 |
| the continuation's records | hp/data/large_d/up70.jsonl (352), up70.log, up70_attempts.jsonl, pilot_cloud/pilotB.*, t68/jump*.log | per-row records and logs |
| first-order correction | qdh_delta_check3_mac.jsonl | dDelta_exact of the 319 up70 rows (horizon block in quad-double), at most 1.2e-16, median 1.2e-17 |
| checks inside the range | large_d/checks.jsonl, checks_D65.0117.log, mac_checks.jsonl | D 65.011736: M 48 polish minus the stored row -2.0e-18 (stalled at |F| 1.3e-22); kf 15 polish (M 32, |F| 1.6e-19, est +2.0e-16) minus the stored row -1.215e-15. D 61.626251 (pilotB): M 32 kf 13 re-polish minus the row +2.4e-17. Differences taken here from the stored hi+lo, as the log's own "diff" column disagrees with them. None is cited in README, notes or hp/err_rules.py (grep) |
| M 48 states | raw I254-mac/states/up70_D65.0117_M48_kf13.npz, up70_D67.7224_M48_kf13.npz | M 48 kf 13 states at two D |
| qd rows | hp/data/delta_kf21.csv (57 rows, D 67.742203-73.1), delta_qd.csv (53) | kf 21 polishes of the pin family (kc 146), err 3.1e-19; c13 = 1.0425e-15 at D 67.742203 (c13_meas 1.0424972e-15) |
| pinned dd rows | delta_all.csv kind "pinned" (T73/T75) | D 67.767578-67.795044, err 1.1e-15 "pins neighbours + cut" |
| the cut | hp/data/freezing_cut_dd.csv | c13 at nodes D 10-60.3063 (dd family, kc 420; c13 = +1.1845e-15 at D 60.3063); bridge to D 67.7 is an estimate (B6), slope -2.157e-17 per D from the pin family |

Correction of a premise: hp/freezing_cut_dd.py's docstring (mine, #1192) and the issue say no dd state is stored in D 61.03-67.77.
That holds for the raw clone's 53 integer-D states, which stop at D 60.3063. It is false for main: hp/data/large_d holds 344
up70 states. The chain of #1192 can start from them.

## 2. What the bar needs

e(D) = Delta(stored row) - Delta(no-cut solution of the same layout). #1192's columns give it at a node: e = c13 - shift13
(c13 = Delta(kf 13) - Delta(no cut), shift13 = Delta(kf 13 polish) - Delta(stored row), the sum of the applied steps of the first
stage). e is an exact difference of converged polishes (B0: conv and |F| <= 1e-50) at one layout, not a spread. The layout's own
errors (M, kt, kc, ks) are separate: they are the "check" part of the 2e-15 and are not in e.
Bar: |e| <= 3e-15 at every node. Expected size: c13 about 1.1e-15 (section 4) and |shift13| <= 3e-16 (3 times the dDelta_exact maximum).

## 3. Step 0: desk arithmetic on stored rows, no solve (run at once after this file)

The dd row at D 67.74217 and the qd kf 21 row at D 67.742203 sit 3.3e-5 apart, and both are in the kc 146 ks 130 layout.
Method: Delta_dd(67.742203) from a least-squares polynomial in (D - 67.742203), mpmath at 40 digits, on the T48-up70 rows within
a window W of D 67.742203, degree n; the 12 choices n in {3,4,5,6}, W in {0.04, 0.08, 0.16}. Their spread is a spread over fit
choices, not an enclosure. e_A = Delta_dd(67.742203) - Delta_kf21(67.742203) (the four parts summed exactly).
- Prediction (before): e_A in [0.7e-15, 1.5e-15] (c13 1.0425e-15 on the pin family at this D, |shift13| below 3e-16).
- Interpolation control, planted truth through the same code: leave out each row of D 67.70-67.767 in turn and predict it from the
  others with each of the 12 choices; a choice enters the spread only if its largest |predicted - row| is <= 3e-16 (rows' own
  scatter 4.3e-17, ERR_SCATTER P3).
- Mutation control: add +3e-15 to every dd row above D 67.0 (a planted coherent error), rerun: e_A must rise by 3e-15 +- 3e-16.
  It must fire (exit 1 if not).
- Pass: |e_A| + spread <= 3e-15. A prediction miss is reported, it does not change the pass rule. If a control fails, stop.
Reading: one D, one layout. It tests the high end only and does not see D 61-66.

## 4. Step 1: the chain at stored states (proposal, no solve before t5's word)

Method: #1192's chain, unchanged (raw I1192-dh170/chain.sh, run_kf.sh: qd_window.py --mode full, kf 13 -> 17 -> 21 -> no cut, each
stage from the previous polish, B0 per stage), from the stored up70 states of the three layouts:

| node | state | layout | why |
|---|---|---|---|
| A | up70_D62.0098 | kc 152 ks 100 | low end, 1.7 above the D 60.3063 node |
| B | up70_D65.0117 | kc 150 ks 100 | middle; the kf 15 and M 48 checks exist here |
| C | up70_D67.74217 | kc 146 ks 130 | high end; the qd row of the pin family 3.3e-5 away, the hardest u*kappa (168) |

Pilot first (the hardest case, stop condition): at node C only the kf 13 stage, three times: unplanted, plant 1e-18, plant 5e-15
(#1192 B4's plants through qd_window.py --plant). Stop and report if a stage fails B0, or the planted polishes differ from the
unplanted by more than 1e-24 (BAR_PLANT), or |c13| there is outside [0.89e-15, 1.20e-15] without a reason found. 3 jobs x 2 threads, about 8 min.
Then the three chains, 3 x 2 threads. The B3 diagnosis of #1192 (line-search acceptance at the near-null direction) applies at
kc 146 as well: a stage that stalls is reported with its |F| and dDelta, not retried with other settings.

Cost (from #1192's D 60.3063 chain: 457 + 560 + 463 + 351 s = 31 min per chain at 2 threads, nice 10): pilot 8 min wall, chains
about 35-45 min wall at 6 threads; about 4 thread-hours in all; one wave. If t5 allows fewer threads: node B alone, 31 min at 2 threads.

Predictions (before), c13 from the pin family's slope (-2.157e-17 per D, B6, which gave the D 60.3063 value within -1.5%), band +-15%:

| node | D | predicted c13 | band |
|---|---|---|---|
| A | 62.0098 | 1.166e-15 | 0.99e-15 to 1.34e-15 |
| B | 65.011736 | 1.101e-15 | 0.94e-15 to 1.27e-15 |
| C | 67.74217 | 1.0425e-15 | 0.89e-15 to 1.20e-15 |

shift13: |shift13| <= 3e-16 at every node. Outside a band or above 3e-16 is a miss: reported, no retuning.

## 5. Acceptance of step 1 (fixed now)

- P1 (the bar): |e| = |c13 - shift13| <= 3e-15 at A, B, C. If any exceeds it, the headline is reported as affected, with the
  centre shift of P4; no quoted text changes in this task.
- P2 (the plan): every c13 and shift13 inside its band, or the miss named.
- P3 (smooth): e at A, B, C and at the D 60.3063 node (c13 - shift13 from freezing_cut_dd.csv) lie within 3e-16 of a straight
  line in D. A node off it is a different cut and the in-between rows are not covered (the D 40 and 47 nodes failed leave-one-out at 20%).
- P4 (the headline): plant N5 = N1 + e(D) in hp/review/rv2_planted.py (e piecewise linear through the D 60.3063 node and A, B, C,
  constant beyond C; needs a --plant_e option, nothing else changes) and run its verdict at --window=67.767091. S holds iff
  |centre - o - L| <= B = 3.0e-9. For scale: N3 (+3e-15 constant) gave -2.35e-9, 78% of B, so e near 1.1e-15 should move the
  centre by about 0.9e-9. Written as a prediction, not a bar.
- Kind of number: e is an exact difference of two converged polishes; the node values say nothing between nodes (an assumption,
  P3 tests it with three points); the 23 pilotB rows (D 61.04-61.63) have no state and are covered by A through continuity, an assumption.
- Independent check: the kf 15 record at D 65.011736 (-1.215e-15 from the row, est +2.0e-16) is an earlier and unrelated polish
  (M 32, nols corrector); node B's c13 - c15 must agree with it to 3e-16, or the difference is named.

## 6. Recommendation (for t5)

Run Step 0 now (seconds, no solve). Then Step 1 at three nodes with the pilot, 6 threads, about 50 min wall. If step 0 or the
pilot fails a control, nothing else runs.

## 7. Step 0 result and the revision it causes (written 09:01 UTC; sections 1-6 above are unchanged)

s0_interp.py (log s0_interp.log, mutation log s0_interp_mutate_plant.log), run against hp/data of main d3b90313:

| quantity | value | against |
|---|---|---|
| e_A = Delta_dd(67.742203) - Delta_kf21(67.742203) | +1.0378e-15 | predicted [0.7e-15, 1.5e-15]: held |
| spread of e_A over the 6 choices that pass the leave-one-out | 3.1e-17 (half range; a spread over fit choices, not an enclosure) | |
| leave-one-out of the 6 passing choices | largest miss 2.8e-17 to 1.1e-16 | bar 3e-16: passed; the 6 others fail it (n 3, or W 0.04 without enough rows) and are out |
| planted +3e-15 above D 67.0 | recovered, rise 3.0e-15 | 3e-15 +- 3e-16: passed |
| --mutate=plant (planted shift left out) | rise 0.0, "CONTROL FIRES", exit 1 | must fire: it does |
| bar |e_A| + spread | 1.07e-15 | 3e-15: passed, 2.8 times inside |

Reading. At D 67.742 the stored dd row is 1.04e-15 above the no-cut solution of its layout (kc 146, ks 130, M 32, kt 36). The cut
c13 measured on that layout by #1176 is 1.0425e-15, so shift13 = c13 - e_A = +4.7e-18 (+-3e-17): the held harmonics and the dd
rounding of the row add nothing visible; the offset is the freezing cut. This is one D at the high end. It says nothing about D 61-66.

Revision of step 1: the chain at node C repeats what step 0 and #1176 give, so C keeps only the pilot (the kf 13 stage, unplanted
and with plants 1e-18 and 5e-15, as section 4) and the full chains run at A (D 62.0098) and B (D 65.0117). Cost: pilot 8 min on
6 threads, then two chains on 4 threads, about 31-40 min; 45 min wall, about 3 thread-hours. Acceptance P1-P4 as in section 5 with
e at C taken from step 0 (P3: A, B, C and the D 60.3063 node on a line within 3e-16; P4 with the same four points).

## 8. Go from t5 and the run's criteria (written 09:04 UTC 5 Dec, before the pilot has a result and before any chain)

t5 (hc after the post): approved as planned, pilot with plants first, then the chain at A and B on 6 threads, P4 into rv2_planted's
verdict; stop and report if the pilot's plants fail. The pilot started 09:02:59 UTC (three kf 13 jobs at up70_D67.7422, 2 threads each).
Inputs in inputs/ (sha256, first 16): up70_D62.0098 2348a776f0d6bc8f, up70_D65.0117 e96cd68619336c80, up70_D67.7422 6e20af619a5a4a80.
run_kf.sh and chain.sh are #1192's, with the folder and worktree paths changed.

Pilot pass (all three): B0 (converged, |F| <= 1e-50); the two planted polishes return to the unplanted Delta within 1e-24
(BAR_PLANT); c13 of the unplanted run within [0.89e-15, 1.20e-15] once the no-cut polish exists (c13 needs the chain, so at the pilot
only B0, the plant bar, and shift13 <= 3e-16 are read). A failure of the plants stops the work and is reported (t5).

P4 mechanics, fixed now. e(D) is the stored rows' offset from the no-cut value; the planted point is N1 + e(D), the sign of N3's
+3e-15. The option is `--plant_e=SPEC` of hp/review/rv2_planted.py, SPEC either `const:X` or `nodes:D1=e1,D2=e2,...` (piecewise linear, flat
beyond the ends); it adds the plant "N5 N1 + e(D) above 60.1" (the same D > 60.1 mask as N3, so below the first node e is the first node's
value). Nodes: D 60.306291 (c13 - shift13 of the #1192 record), A, B, C. The verdict grades N5 beside N1-N3 when its record is in the
directory: S needs |centre - o - L| <= B = 3.0e-9 for N1, N2, N3 and N5; N5 is not part of the old inside-the-range rule.
Controls, before the real e: Z `--plant_e=const:0` must reproduce N1's centre (+3.42e-9, the stored log) to 1e-12; K `--plant_e=const:3e-15`
must reproduce N3's (+5.43e-11) to 1e-12; `--mutate=e_sign` on K must miss N3's centre by more than 1e-10 (the control that fires).
A control that fails voids the P4 reading; no threshold changes.

## 9. Pilot result at C = up70_D67.7422 (written 09:09 UTC 5 Dec; the three runs ended 09:04:56, 09:08:20 and 09:08:39)

| run | plant | converged | |F| at the end | steps | seconds | first step's dDelta | stop |
|---|---|---|---|---|---|---|---|
| k13_D67 | 0 | yes | 5.35e-54 | 6 (plan 12) | 117 | -1.94e-17 | |F| <= 1e-50 |
| pl13_1e-18_D67 | 1e-18 | NO | 2.74e-14 | 6 (plan 13) | 340 | -1.60e-15 | no trial accepted (lam 0) |
| pl13_5e-15_D67 | 5e-15 | NO | 4.29e-10 | 5 (plan 15) | 321 | -6.84e-11 | no trial accepted (lam 0) |

Unplanted: shift13 = -1.94e-17, inside the bar of section 4 (3e-16); first |F| 2.9e-22, quadratic from step 3. Planted: the first |F| is
8.8e-13 (1e-18) and 4.4e-9 (5e-15) against 2.9e-22, the first correction 2.3e-10 and 3.1e-6 against 2.5e-10 for the unplanted state, the
smallest pivot 6.2e-10 and 6.5e-8 against 1.3e-15; lam halves each step and then every trial is refused. Section 8's rule: a failed
plant stops the work and is reported. The chains at A and B were NOT started.
Known before this run, not stated in section 8: I1192-dh170 B3 (kf 13, D 40.0201) did not recover the 1e-18 plant either (conv False, |F|
9.4e-17, 2 steps), cause a line-search acceptance artifact (newton_qd accepts a trial only when the correction at the trial is smaller in
max norm; the near-null direction carries it), while 1e-17, 1e-15 and 5e-15 recovered there. 5e-15 failing at C is new.
