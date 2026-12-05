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

## 10. t5's word after the pilot (hc, option 1 only plus the cause, no chains yet) and what is run, written 09:13 UTC 5 Dec before any of it

P4 controls, run before this (no solve, rv2_planted at --window=67.767091, p4/): Z (--plant_e=const:0) centre +3.415472e-09 = N1's, difference
0.0 (bar 1e-12); K (const:3e-15) +5.428155e-11 = N3's, difference 0.0; K with --mutate=e_sign +1.542741e-09, misses N3 by 1.5e-09 (must exceed
1e-10): the controls hold and the mutation fires.

(a) Plants 1e-17 and 1e-15 at C (run_kf.sh pl13_1e-17_D67, pl13_1e-15_D67; 2 threads each). Recovered iff B0 and
|Delta(planted) - Delta(k13_D67)| <= 1e-24 (B3, unchanged). Prediction, a statement the runs can contradict: at C the stalls follow D 40's mechanism,
where the lam 1 trial's max-norm ratio decides; a prediction needs a preview, so none is made: both outcomes are reported as found.
(b) The cause of the 1e-18 and 5e-15 stalls, b3_diag3.py (replays newton_qd's ls "dz" from the planted start, 1 thread each, plant 1e-18 and
5e-15), and the weak singular directions of the kf 13 Jacobian at the unplanted state of C and at D 40.0201 (--weak-only, the same code, the
polished kf 13 state of #1192, ../I1192-dh170/states_kf/k13_D40), sigma and |Delta component| of the 8 weakest by Rayleigh-Ritz.
Controls and rules fixed now:
- Replay control: the replay's lam sequence and F_new match the stored records (rec_pl13_1e-18_D67, rec_pl13_5e-15_D67: lam 0.5 x5, stall; lam 1, 1,
  0.5, 0.25, stall) to 1e-6 relative in F_new, or the diagnostic is void.
- "The same line-search artifact as D 40" needs all three at the stalled step of each plant: (i) every refused trial has max|dz| ratio >= 1 while its
  max |F| is below the iterate's (D 40: 8.8e-32 at ratio 1.0014); (ii) at least 90% of the correction's max norm lies in weak directions with |Delta
  component| < 1e-2 (free_share_max >= 0.9, newton_qd's own delta_max); (iii) the smallest sigma is within a factor 10 of D 40's, measured here by the
  same code, not the 1.6e-14 of PLAN4.md. If (i) holds and the Armijo test (ls "F") or the junk-removed ratio is accepted at some trial, that rule would
  have accepted the step; this is read, not run.
- "Something else": any of (i)-(iii) fails at 5e-15. Reported as found with the numbers.
- Also read: the first full step's dDelta of the 1e-18 plant is -1.60e-15 in the stored record; linear response gives dDelta(unplanted) - S = -1.94e-17 -
  1e-18. A Delta-carrying weak direction (|Delta component| >= 1e-2 with a small sigma) would make Delta itself poorly determined and not only the
  step's acceptance; if the diagnostic shows one at C, that is reported first.
No threshold of B0 or B3 changes. Threads: plants 4, diagnostics 2 (1 each), then the --weak-only runs.

### 10a. Added 09:26 UTC 5 Dec, written before the D 40 replays; the C replays and plants are done, read below

Done at 09:13-09:26: plants 1e-17 and 1e-15 at C did NOT converge (|F| 6.4e-16 after 3 steps, 8.9e-11 after 3); both replays reproduce the stored
polish (diag/check_replay.py exit 0, mutated control exit 1); at every refused trial |dz|/|dz0| > 1 with |F| below the iterate's; free share
1.000. The criterion (iii) as written in section 10 compared sigma with D 40's but not at the same kind of point (converged state of C against the
1.6e-14 of PLAN4, which is at the planted iterate of D 40). Same-code, same-kind measurement added: b3_diag3.py at D 40.0201 (I1192 inputs/
up7_D40.0201.npz, kf 13) with plants 1e-18 and 5e-15, 3 steps each, 3 threads each.
Controls and predictions, fixed now:
- Control: D 40's 1e-18 replay reproduces diag_pl13_1e-18_D40.json step 1 (I1192 raw): lam 1 trial |F| 8.8e-32 within 1% and |dz|/|dz0| 1.0014
  within 0.002, and the polish record's lam sequence (diag/check_replay.py against I1192-dh170/rec_pl13_1e-18_D40.jsonl); else the replay's sigma are
  not comparable and are not quoted.
- Prediction (a statement that can fail): at the iterates of the 1e-18 plant, D 40's weakest sigma (Ritz estimate, W 8) is within a factor 10 of
  1.6e-14, and C's are 100x or more below D 40's at the same iterate index. If C's are within 10x of D 40's, the weak spectrum does not explain
  why 1e-17 stalls at C and recovers at D 40, and that is reported as open.

### 10b. Added 09:32 UTC 5 Dec: my protocol departure found, and the root-planted runs (written before them)

Two errors of mine, found by comparing the D 40 replay with the stored record (the control of 10a fired: the replay's first correction at D 40 was
7.8e-15, the record's 5.5e-18):
1. The D 40 replays I started at 09:26 planted the INPUT state (I1192 inputs/up7_D40.0201.npz). #1192's B3 plants start from the POLISHED kf 13 root
   (rec source states_kf/k13_D40/up7_D40.0201_full.npz; extras.sh p13: "the plants on it"; PLAN.md there: recovered iff B0 and |Delta(planted polish)
   - Delta(polished state)| <= 1e-24). The replays are void and were stopped (their json/log are kept, named d_*_D40.* and not quoted).
2. The same departure is in my pilot and in the plants of section 10(a): they plant the stored input of C (up70_D67.7422.npz, which is 2.5e-10 from
   the root in the weak directions, F 2.9e-22), not the polished root. PLAN.md section 4 said "#1192 B4's plants"; I did not check what state they
   started from. So the stalls of section 9 and of 10(a) are stalls of a different start than D 40's, and their comparison with D 40 is not
   like with like until the root-planted runs exist. The replays of the 5e-15 and 1e-18 stalls at C stay valid as what they are (a replay of that start).
Run now, as #1192 did: run_kf.sh with the polished root ../states_kf/k13_D67/up70_D67.7422_full.npz, plants 1e-18, 1e-17, 1e-15, then 5e-15 (tags
plr13_<S>_D67; 3 jobs of 2 threads, the 4th when one ends). Recovered iff B0 and |Delta(planted) - Delta(k13_D67)| <= 1e-24 (B3, unchanged).
Predictions that can fail, written now: (1) from the root, 1e-15 and 5e-15 recover at C as at D 40 (their start is a plant on a root, and at the
input start the dz rule stalled for reasons of the 2.5e-10 junk offset as well); (2) 1e-18 stalls as at D 40, by the same mechanism. If all four
stall from the root, the weak spectrum at C (7.6e-24 against D 40's 6.8e-19 at the root, same code) is the cause and the artifact is the same, stronger;
reported as found. Afterwards the D 40 replay from the root (b3_diag3.py, 1e-18, 3 steps) as the control that b3_diag3 reproduces PLAN4's
numbers (lam 1 trial |F| 8.8e-32 within 1%, dz ratio 1.0014 within 0.002; lam sequence and F_new of rec_pl13_1e-18_D40.jsonl via check_replay.py),
then the replays of the root-planted stalls at C that remain.

## 10c. Results of option 1 (written 09:51 UTC 5 Dec; the last run ended 09:48; nothing runs)

Controls. (1) b3_diag3 replays of C reproduce the stored polishes (check_replay.py exit 0 for 1e-18 and 5e-15; the mutated control exits 1). (2) The D 40
root replay (d_plr13_1e-18_D40.json, 1e-18, 2 steps) matches I1192's record (check_replay.py exit 0: it 0 lam 0.5, F_new 9.364852e-17 both; it 1 stall
both) and PLAN4's trials: lam 1 |F| 1.873e-16 x 4.70e-16 = 8.80e-32 (PLAN4 8.796e-32), dz ratio 1.0014 (1.0014); it 1 lam 1 1.0130 (1.013), |F| 2.20e-32
(2.199e-32). The control holds. (3) Root against input start at C: records of the root-planted and the input-planted plants agree in |F| to 8e-11
(1e-18), 2e-7 (1e-17), 4e-10 (1e-15), 9e-10 (5e-15) and in max|dz| to 1.4e-5, 1.8e-4, 1.7e-9, 7.2e-9; same lam sequences. My departure (planting the
input state) changed nothing; the replays of the input start describe the root-planted stalls.

Plants at C = up70_D67.7422, kf 13 (the input and the root start give the same rows). Recovered iff B0 and |Delta(planted) - Delta(k13_D67)| <= 1e-24.

| plant | recovered at C | final |F| | steps | D 40 (I1192, root start) |
|---|---|---|---|---|
| 1e-18 | no | 2.74e-14 | 6, no trial accepted at the 6th | no (|F| 9.4e-17) |
| 1e-17 | no | 6.39e-16 | 3 | yes |
| 1e-15 | no | 8.94e-11 | 3 | yes |
| 5e-15 | no | 4.29e-10 | 5, no trial accepted at the 5th | yes |

The 10b prediction (1) (1e-15 and 5e-15 recover from the root) is falsified; (2) (1e-18 stalls) holds. B3 is not evaluated for a plant that fails B0.

Per-lam acceptance at the stalled iterates (b3_diag3 replays; ratio = max|dz| of the trial over the iterate's, the dz rule accepts below 1; |F| ratio = max|F|
of the trial over the iterate's; Armijo = the 2-norm test of ls "F"):

| plant, iterate | lam | |F| ratio | dz ratio | Armijo | trial's own dDelta (iterate's) |
|---|---|---|---|---|---|
| 1e-18, it 0 | 1 | 1.7e-7 | 3.2 | holds | +1.74e-15 (-1.60e-15) |
| 1e-18, it 1..5 | 1 | 9.3e-8 .. 6.5e-8 | 3.7, 5.6, 8.5, 12.3, 13.2 | holds | +1.5e-16 .. -4.0e-16 (+6.6e-16 .. +1.4e-16) |
| 1e-18, it 5 | 1/2 .. 1/256 | 0.5 .. 1 | all > 1 | holds | |
| 5e-15, it 2 | 1 | 3.0e-3 | 7.6 | holds | +1.89e-10 (-6.6e-12) |
| 5e-15, it 3 | 1, 1/2 | 3.2e-3, 0.50 | 19.6, 1.043 | holds | +1.92e-10 (-3.8e-12) |
| 5e-15, it 4 | 1, 1/2, 1/4 ... 1/256 | 4.6e-3, 0.50, 0.75 ... 0.996 | 17.3, 1.32, 1.052 ... 1.0000 | holds | +2.17e-10 (-6.1e-12) |
| D 40, 1e-18, it 0 | 1 | 4.7e-16 | 1.0014 | holds | +2.9e-24 (-1.0e-18) |
| D 40, 1e-18, it 1 | 1 | 2.4e-16 | 1.0130 | holds | +7.2e-25 (-5.0e-19) |

At 5e-15 it 1 the dz rule accepted lam 1 although it raised the 2-norm of F by 1.29 (Armijo fails): the dz rule is not a descent test.
Every refused trial of both plants has dz ratio >= 1 with |F| below the iterate's, and the ratio tends to 1 from above as lam -> 0 (so no lam passes).

Spectrum, same code (Rayleigh-Ritz, W 8, weak_subspace_q; the 4 lowest of 8, degenerate in pairs; |Delta component| of those directions 1e-9 to 1e-4,
all below delta_max 1e-2):

| state | sigma |
|---|---|
| C, converged kf 13 | 7.6e-24, 1.4e-21, 4.7e-19, 3.4e-16 |
| D 40, converged kf 13 | 6.8e-19, 1.8e-17, 7.0e-16, 5.9e-14 |
| C, 1e-18 planted start (it 0) | 8.3e-17, 8.4e-16, 7.9e-15, 2.6e-14 |
| D 40, 1e-18 planted start (it 0, 1) | 6.8e-19, 1.8e-17, 7.0e-16, 5.9e-14 (unchanged) |
| C, 5e-15 planted start | 1.8e-13, 5.3e-12, 2.6e-11, 1.6e-10 |
| C, 5e-15 stalled iterate | 1.0e-14, 7.9e-14, 9.8e-13, 4.0e-12 |

The 1.6e-14 of PLAN4 / PROPOSAL (D 40) has no stored measurement; the same-code spectrum of D 40 contains it (between 7.0e-16 and 5.9e-14).

Verdict on the section-10 criteria, as written then:

| criterion | 1e-18 | 5e-15 |
|---|---|---|
| (i) refused trials: dz ratio >= 1, |F| below the iterate's | holds (6 iterates) | holds (it 2-4) |
| (ii) >= 90% of the correction in weak directions with |Delta comp| < 1e-2 | holds (1.000) | holds (1.000) |
| (iii) smallest sigma within 10x of D 40's, same code | fails: converged 9e4x below D 40; planted start 120x above | fails: planted start 3e5x above D 40's, stalled iterate 1.5e4x above |

By the rule written before the runs, "something else" applies (any of (i)-(iii) fails): the refusal mechanism (i)+(ii) is D 40's, the regime is not. The
10a prediction (C's sigma at the planted iterates 100x or more below D 40's) is falsified: they are above. Reported open: the sigma does not explain why
C stalls where D 40 recovers. What differs, measured at the planted starts:

| at the plant 1e-18 (unless stated) | C | D 40 |
|---|---|---|
| F response, |F0| per unit plant | 8.76e5 | 187 |
| max|dz| of the first correction per unit plant | 2.3e8 | 5.5 |
| first correction's dDelta over the plant | -1600 | -1.000 (linear) |
| the lam 1 landing's own dDelta | +1.7e-15 | +2.9e-24 |
| 5e-15: first dDelta over the plant | -1.4e4 | (recovered) |

At D 40 the refused lam 1 trial has already recovered the planted Delta (landing dDelta 2.9e-24: 3.4e5 below the plant, 2.9 times the 1e-24 bar): the refusal is
harmless. At C the lam 1 landing is not recovered: its own correction still moves Delta by 1.7e-15 (1e-18) and 1.9e-10 (5e-15, 29 to 51 times the
iterate's). The cause of the 1600x is not attributed: the 8 Ritz directions carry only +3.9e-16 of the first step's dDelta of -1.60e-15 at 1e-18 (free_delta_part),
the rest sits in directions outside the W 8 subspace, so the Delta part of the step is not the plant's.
So at C the dz rule refuses steps that an F-rule would take, and those steps do not finish the job either.

## 10d. Proposal: how the planted polish accepts steps (a written change; nothing of it is run before t5 decides; written 09:52 UTC 5 Dec)

The chain's polishes (unplanted, kf 13 -> 17 -> 21 -> none) keep ls "dz" in every option; only the planted polish changes. The acceptance bar stays B0 and B3.

Option A, Armijo on the 2-norm of F (newton_qd's existing ls "F"), planted runs only. Diff of the call site (qd_window.py, the polish; `--ls` default dz):

```diff
+    ap.add_argument("--ls", choices=("dz", "F"), default="dz", help="acceptance of the polish's trial steps (F: Armijo on the 2-norm of F)")
-    zq, hist, conv = newton_qd(sq, z, tol=1e-50, it_max=10, verbose=False)
+    zq, hist, conv = newton_qd(sq, z, tol=1e-50, it_max=10, verbose=False, ls=ls)
```

Read, not run (rules_read_C.txt): A takes lam 1 at every iterate of the 1e-18 stall (F ratio 1e-7) and at it 2-4 of the 5e-15 stall (3e-3); it refuses lam 1 at
5e-15 it 1 (the step the dz rule took; the other lam were not evaluated). What the replays cannot show: whether the iteration then converges. The lam 1 landings are not at the root in Delta
(+1.7e-15, +1.9e-10); the next corrections are 3-13x larger in max norm (the junk 2-cycle image), so the F-path can stall at a quadratic-junk floor of |F|
(the landing's |F| 1.5e-19 at 1e-18). Convergence is the whole question and needs a run.

Option B, the Delta-carrying part only: accept iff |dDelta_trial| < |dDelta_iterate| (the trial's own correction's Delta component). Read: at 1e-18 takes
lam 1/2 at it 0, lam 1 at it 1-3, lam 1/2 at it 4-5 (no stall in the 6 iterates seen); at 5e-15 refuses lam 1 at it 0 (ratio 1.11; no other lam was evaluated), takes
lam 1 at it 1 and lam 1/2 at it 2, and finds no accepted trial among those evaluated at it 3 and 4.
It tests the quantity B3 asks for, but a Delta that falls while the junk correction grows is not a converged polish.

Option C, no plant: the start-independence control is the unplanted polish from a second start, the no-cut solution (or kf 21) of the same node, at kf 13.
Same code and rule as the chain, nothing changes; needs B0 and |Delta(second start) - Delta(k13_D67)| <= 1e-24. About 2-4 min per start, 2 threads. It
does not test a Delta offset of a known size, so it does not replace the planted truth of the AGENTS.md protocol; it tests the same invariant.

Option D, state that the planted polish at C fails B3 for the dz rule, keep the D 40 B3 result as the control (4 of 5), and run the chains with that
disclosed. Rejected here: AGENTS.md stops the work when a control fires.

Recommendation: A, with a preview before any chain: b3_diag3 follows the F path from the plant (`--path=F`, a flag to add: the replay then takes
the lam of the Armijo test instead of the dz test), 1e-18 and 5e-15 at C and 1e-18 at D 40, 1 thread each, about 5 min, written pass criterion: the path
reaches |F| <= 1e-50 within 10 steps and |dDelta of the last step| <= 1e-24, at D 40 for the plants that recovered under dz (1e-15, 1e-17, 1e-21, 5e-15)
the F path must also recover (otherwise A is a different test, not a bar). A negative control that must fail: the same F path with the reference Delta
shifted by +1e-12 (B3 must then miss). If the F path stalls at C, the cause is the junk 2-cycle and option C is the next step. No prediction is made for
convergence at C: I have no preview of it, both outcomes are reported as found.

## 11. t5's word after report 2 (hc: C first, A's preview second as a diagnostic, chains held) and what is run, written before any of it

C: a polish from a different start with the standard newton_qd (ls "dz"), no planted shift, compared with the stored polish of C
(states_kf/k13_D67/up70_D67.7422_full.npz, from the stored input, B0: |F| 5.35e-54, 6 steps, shift13 -1.94e-17).

Starts (mk_start.py: a neighbouring up70 state's z, C's meta, so the same D 67.74217 and the same layout; zeroth order in D). The stored qd kf 21 states
at D 67.742203 are not in the raw clone or main (delta_kf21.csv has the rows only), so that start is not available. Same-layout neighbours only (nodes, kt, kc,
ks, M equal to C's; D 67.7405 has kc 152 and is left out):

| start | its D | dD to C | distance from C's root: max abs dz (unknown index 0, the leading Delta-like unknown), Delta offset, 2-norm |
|---|---|---|---|
| S1 up70_D67.7417 | 67.741681 | -4.9e-4 | 1.382e-6, +1.030e-6, 1.22e-5 |
| S3 up70_D67.7485 | 67.748515 | +6.3e-3 | 1.796e-5, -1.337e-5, 1.58e-4 |
| S2 up70_D67.7224 | 67.722443 | -1.97e-2 | 5.584e-5, +4.158e-5, 4.92e-4 |

These distances are measured from the files (exact sums of the four parts), not predicted. For comparison the stored polish started 2.5e-10 away (its first dz) with
|F| 2.9e-22; the plants' first corrections were 2.3e-10 (1e-18) and 3.1e-6 (5e-15) with |F| 8.8e-13 and 4.4e-9. The starts are displaced along the solution
family (z moves with D at first order), not specifically along the weak directions, so they test the basin and the uniqueness of the root, not the weak
directions one by one. They carry |F| about 1e-6 to 1e-4 (not measured before the run), above the unplanted start's 2.9e-22, so they are closer to the plants than to
the stored polish in F.

Pass bar (comparison by cmp_roots.py, exact): B0 on the start's polish (conv and |F| <= 1e-50, within it_max 10) and |Delta(start's polish) - Delta(stored polish)| <= 1e-24.
Why 1e-24: B3's bar; two polishes both at |F| <= 1e-50 with the weakest sigma 7.6e-24 of C (Ritz, W 8) and |Delta component| <= 1e-4 of the weak
directions agree in Delta to about 1e-50/7.6e-24 x 1e-4 = 1e-31 if the root is unique, so 1e-24 is a factor 1e7 above what uniqueness predicts and 1e9 below c13's
1.04e-15. Readings, fixed now:
- PASS (<= 1e-24): the root is reached from a different start by the chain's own rule; Delta at kf 13 near D 67.74 is determined to 1e-24; the planted stalls are then
  the line search or the plant's Delta direction, not a weak determination of Delta.
- Between 1e-24 and 1e-17: both converged and the Delta differs: reported as a measured weak determination of that size. c13 (1.04e-15; its stored-row estimate carries a
  3.1e-17 spread over fit choices) inherits it; a gap above 1e-18 is above 1e-3 of c13 and is stated as such in the post.
- Above 1e-17 (1% of c13), or no B0 within 10 steps, or a stall: that is the finding t5 named (Delta weakly determined, c13 inherits it); the polish's last |F|, step
  count and refused trials are reported, and S1 is replayed with b3_diag3 only on t5's word.
Predictions that can fail (written now): S1 converges to B0 with |gap| <= 1e-24 (the unplanted polish from a 2.5e-10 start did); S2 and S3 reach B0 but may need
more than 10 steps (their first corrections are 1e-5 to 1e-4); I have no preview of whether the dz rule stalls here as it did at the plants, so a stall is a finding,
not a surprise. Control that must fail: `cmp_roots.py REF REF --mutate=shift` exits 1 (done: exit 1 at +1.0e-20; REF against itself exits 0). The pipeline's ability to fail
is also shown by the plants of section 10c.
Runs: run_kf.sh nb13_D67.7417_D67 start_nb67.7417.npz 13, likewise 67.7485 and 67.7224, 2 threads each (6 in all), nice 10, about 2 to 10 min each.

A's preview (after C, diagnostic only): b3_diag3.py gets --path={dz,F}; with F the replay accepts the first lam with Armijo (the 2-norm test of ls "F") and follows
that path; no other change. Plants 1e-18 and 5e-15 at C and 1e-18 at D 40 (root start), up to 10 steps, --weak off. Pass bar as written in 10d: |F| <= 1e-50 within 10 steps and
the last |dDelta| <= 1e-24; at D 40 also 1e-15, 1e-17, 5e-15 if time. Control that must fail: the same path with the reference Delta shifted by +1e-12 must miss B3.

## 11a. Result of the three zeroth-order starts (S1, S3, S2; 09:55 to 10:01 UTC 5 Dec; written 10:03, before the runs of 11b)

| start | max abs dz from root | first \|F\| | first Newton dz | lam | seconds | plan_steps |
|---|---|---|---|---|---|---|
| S1 D 67.7417 | 1.38e-6 | 1.64e17 | 1.27e16 | 0.0 (none of 9 trials accepted) | 368 | 27 |
| S3 D 67.7485 | 1.80e-5 | 5.76e25 | 1.01e25 | 0.0 | 369 | 29 |
| S2 D 67.7224 | 5.58e-5 | 6.76e31 | 1.72e29 | 0.0 | 341 | 29 |

None converged; no state was saved (qd_window saves only a converged polish). By the bar of 11 they fail (no B0). The reading I fixed in 11 for that case ("the finding t5
named: Delta weakly determined, c13 inherits it") does not follow and I withdraw it for these three: the starts have |F| of 1e17 to 1e32, 39 to 54 orders above the
unplanted start's 2.9e-22 and 26 to 41 above the 5e-15 plant's 4.4e-9, and F grows roughly as dz^8 to dz^12 between them (1.4e-6 to 5.6e-5), so these are far outside
Newton's quadratic region, where no line search can work. They say nothing about the uniqueness of the root. My 11 prediction for S2/S3 (B0 with more than 10 steps) is
falsified: no step was accepted at the first iterate. The choice of a zeroth-order move in D was the error: 1e-6 is 5000 times the unplanted start's distance.

## 11b. Closer different starts: the neighbours moved to C's D by a polynomial in D (written 10:03 UTC, before these runs; I3 first launch failed, permission denied; launched 10:05)

mk_interp.py: exact rational Lagrange interpolation in D through the same-layout neighbours of 11, split into four float64 parts, C's meta. The error is of second order
(a line) or third order (a parabola) in the D spacing. Its control: one neighbour reproduces mk_start.py's S1 (1.3820e-6, +1.0304e-6: done, same digits).
Distances from C's root, measured from the files (exact), before the run:

| start | built from | max abs dz | Delta offset | 2-norm |
|---|---|---|---|---|
| I1 line | 67.7417, 67.7485 (weights 0.928, 0.072) | 1.826e-9 | +9.35e-11 | 6.56e-9 |
| I2 line, extrapolated | 67.7224, 67.7417 (weights -0.025, 1.025) | 2.091e-9 | -2.91e-10 | 7.20e-9 |
| I3 parabola | all three (weights -0.006, 0.952, 0.054) | 1.734e-9 | -2.63e-14 | 6.51e-9 |

The unplanted start (C's input) is 2.5e-10 from the root (its first dz) and polished in 6 steps. These starts are 7 to 8 times farther in dz, and 1.5e-14 to 3e-10 in Delta
(the plants are 1e-18 to 5e-15 in Delta only). The starts are real dd states of other D, not plants: the weak directions carry whatever the neighbours' dd solutions hold
(their own cut error is about 1e-15 in Delta). They test the root's uniqueness along the solution family, which is t5's question; the Delta offset of I3 is below c13.
Pass bar, unchanged from 11 and for the same reason: B0 (conv, |F| <= 1e-50, within it_max 10) and |Delta(polish) - Delta(k13_D67)| <= 1e-24 (cmp_roots.py, exact;
uniqueness predicts 1e-31; 1e-24 is 1e9 below c13 = 1.04e-15). Readings fixed now, replacing the withdrawn one:
- B0 and gap <= 1e-24 for at least one start: Delta at kf 13 near D 67.74 is reproduced from a different dd start by the chain's own rule, to the bar. Reported with
  how many of the three did it.
- B0 and 1e-24 < gap <= 1e-17: a measured weak determination of that size; reported with the gap (c13 = 1.04e-15 inherits it; above 1e-18 it is above 1e-3 of c13).
- B0 and gap > 1e-17: Delta is weakly determined at kf 13 here and c13 inherits it: the finding t5 named, supported by a converged polish, not by a stall.
- No B0 (stall or it_max): the start's reach is too short for the dz rule at C. That says the same thing the plants said (the rule cannot polish from a weak-direction
  offset at C) and is not a statement about Delta; I do not read it as weak determination. The last |F| and the lam sequence are reported, and the root's start-independence is
  then not tested by C at all; the plants' F-path preview (11c) and t5's word decide what comes next.
Prediction that can fail: I3 (parabola) converges to B0 and agrees to 1e-24. Basis: it is 1.7e-9 from the root with a Delta offset of 2.6e-14. No basis beyond that;
the 1e-18 plant is 2.3e-10 away in its first correction and stalls, so a miss is likely at least as probable as a hit.
Control that must fail: `cmp_roots.py REF REF --mutate=shift` exits 1 at 1e-20 (done), and the plants of 10c are the existing controls of the polish's ability to fail.
Runs: run_kf.sh nbI3_D67, nbI1_D67, nbI2_D67 (inputs/start_I3.npz etc.), 2 threads each, nice 10; I3 first (the preview's 3 threads run now, so 5 in all),
I1 and I2 when the preview ends.

## 11c. A's preview (replays by b3_diag3.py --path=F --noweak --ref=ROOT --steps=10, one thread each; started 10:03 UTC)
b3_diag3.py gained --path={dz,F}, --noweak (no weak-direction block: no sigma in these runs) and --ref=ROOT (records Delta(iterate) - Delta(ROOT), exact). On the F
path the replay takes the first lam passing newton_qd's ls "F" test (finite trial, 2-norm Armijo, finite Newton step), and follows it. The criteria of 10d stand:
recovered iff |F| <= 1e-50 within 10 steps and |Delta - Delta(ROOT)| <= 1e-24 at the end (B3's bar); the runs are the 1e-18 and 5e-15 plants at C (root start) and the
1e-18 plant at D 40 (root start). The D 40 plants that recovered under dz (1e-15, 1e-17, 1e-21, 5e-15) are run after if time allows. Negative control: the same json
read against a reference Delta shifted by +1e-12 must miss B3 (a post-processing check, summ_F.py). A replay is not newton_qd(ls="F"): newton_qd's F branch is the same
test, but the replay's dz/step table is the replay's, so a convergence there is a preview, not the polish's bit-for-bit path; I run no qd_window with --ls F in this task.

## 11d. Result of I3 and the next start: the neighbours' polished roots, moved to C's D (written 10:10 UTC, before these runs)

I3 (the parabola through the three neighbours' dd states, 1.7e-9 from C's root): conv False, first |F| 1.642e-5, first Newton dz 2.0e-2, no trial accepted (lam 0.0 at it 0),
229 s, plan_steps not read. Under 11b's reading that is "no B0": the reach is too short, not weak determination. I1 and I2 are in the same distance class (1.8e-9 and
2.1e-9 against 1.7e-9) and I3 is the best of the three, so I do not run them (a deviation from 11b, stated; they stay available). The first |F| per unit of start distance is 1e4 here
against 1e-12 at C's own input (2.9e-22 at 2.5e-10): the error of a neighbour's dd state is in directions that F sees, the input's error is not. Interpolating dd states
carries each state's own dd error (about 1e-9 in z, not measured per state), which a polynomial in D does not remove: line, extrapolated line and parabola have the same 1.7e-9 to 2.1e-9.

t5's wording was "the neighbouring up70 state's root moved to this D". The root is the polished qd kf 13 state of that neighbour, not its dd state. Next:
1. polish each neighbour at kf 13 from its own dd state at its own D with the chain's polish (run_kf.sh, copies in inputs/ named nbroot_<D>.npz = the stored up70 state;
   2 threads; 67.7417 and 67.7485 first, 67.7224 when the preview's threads free). Each is the case of C's own unplanted polish (input to root: 6 steps, 2.5e-10), so I expect
   B0 for each (prediction that can fail; the neighbours' dd states are of the same run).
2. interpolate between the polished roots to C's D (mk_interp.py: a line through 67.7417 and 67.7485, then the parabola with 67.7224) and measure the distance from C's root before
   the polish (written then, in 11e). The prediction that can fail: the line is closer than 1e-9 to C's root in max|dz|, since the dd error is gone and what is left is the second-order
   error of the family, 0.5 z'' (dD1)(dD2) with dD1 = 4.9e-4, dD2 = 6.3e-3; the parabola is closer than the line.
3. polish from that start at C with the same rule and the bar of 11b: B0 and |Delta - Delta(k13_D67)| <= 1e-24. A neighbour that does not converge ends this route (a finding about
   the neighbour, reported); its distance is then not claimed.
Readings fixed now are those of 11b. Note on what the route proves: the start descends from other dd states through their own polishes and a polynomial in D, sharing with the
stored root only the code (qd_window, newton_qd) and the equations; that is the independence t5 asked for: start-independence, not code-independence.

## 11e. The neighbours' polished roots, and the moved starts M1 and M2 (written 10:16 UTC, before the runs of M1 and M2; M1 launched 10:16:50)

Neighbour polishes at kf 13 from their own stored dd state (the chain's polish, run_kf.sh nbroot_<D>, no plant, 2 threads), not ones I planned results for:

| neighbour | converged | steps | seconds | first \|F\| | first dz | note |
|---|---|---|---|---|---|---|
| 67.7417 | yes, \|F\| 3.55e-54 | 9 | 244 | 1.17e-21 | 1.71e-9 | lam 0.5 at it 1; state saved |
| 67.7485 | no, stalled at \|F\| 1.53e-19 | 2 | 260 | 3.86e-21 | 2.29e-9 | it 0 took lam 1 (F rose to 1.5e-19, dz fell to 1.15e-10), then no trial accepted at it 1 |
| 67.7224 | running (started 10:15:55) | | | | | |
| C (stored polish) | yes, 5.35e-54 | 6 | | 2.9e-22 | 2.5e-10 | the reference |

So of the unplanted polishes of up70 states at D 67.74 and its neighbours, the dz rule stalls one of three so far, at a first |F| of the same size (1e-21) and a first dz of the same size
(1e-9) as the two that converge. That is about 7485's own start, a measured fact, not a reading about Delta; 7224's result follows.
The first dz of each own-D dd state (1.7e-9, 2.3e-9, 2.5e-10) is as large as the distance of I3 (1.7e-9), while F is 1e-21 against I3's 1.6e-5: a dd state's offset from its own
root lies in directions F barely sees, and interpolating dd states did not cancel the part that F sees.

Moved starts (mk_move.py): z = root(7417) + (z_dd(A) - z_dd(B)) / (D_A - D_B) x (D_C - D_7417), exact. The dd states supply only the slope along the family (their offsets
from roots, 1e-9 and F-invisible, enter at the weight t); the root supplies the point.

| start | slope from | weight t | max abs dz from C's root | Delta offset | 2-norm |
|---|---|---|---|---|---|
| M1 | dd 7485 minus dd 7417 | 0.07155 | 1.471e-10 | +9.353e-11 | 9.56e-10 |
| M2 | dd 7417 minus dd 7224 | 0.02542 | 3.923e-10 | -2.909e-10 | 2.95e-9 |

C's own input is 2.5e-10 from C's root (max abs, first dz) and converged in 6 steps. M1 is closer than that in max norm (1.5e-10, with a Delta offset of 9.4e-11) and 2-norm of the
same order as the plants' scale; M2 is 1.6 times farther in max norm and 3 times in 2-norm. Bar and readings: those of 11b (B0 and |Delta - Delta(k13_D67)| <= 1e-24, cmp_roots.py;
the reading of a stall is the one of 11b: reach too short for the rule, not weak determination). Prediction that can fail: M1 converges to B0 within 10 steps and agrees to 1e-24
(basis: it is in the range where C's own input and 7417's own state converge, 1.7e-9 and 2.5e-10; 7485's own start at 2.3e-9 did not). M2: no prediction (one of three own-D starts
stalled; the weak directions carry another offset). M1 first (the threads are 2 + 2 + 2 of the 6), M2 when the preview's D 40 replays end.

## 11f. 7224's root and the start R2 (written 10:19 UTC, before R2's run; launched 10:19:53)

67.7224 converged: |F| 5.84e-53, 6 steps, 115 s, first |F| 5.96e-22, first dz 4.5e-10, state saved. The unplanted polishes at D 67.74 and its two neighbours: C, 7417, 7224 converge, 7485 stalls.
R2: the line through the polished roots of 7224 and 7417, evaluated at C's D (weights -0.0254 and 1.0254; mk_interp.py): max abs dz from C's root 3.407e-10, Delta offset -2.909e-10, 2-norm
2.94e-9. The same line through the dd states (I2) was 2.09e-9: with the dd offsets removed the max norm is 6 times smaller (the 2-norm is the same), so what is left is the
curvature of the family along the extrapolation. R2 shares nothing with the stored root except the code and the equations (its two ingredients are polished roots of two
other states). Bar and readings: those of 11b. Prediction that can fail: R2 converges to B0 and agrees to 1e-24 (the weakest basis of the three starts: 1.4 times farther than M1 in
max norm, 3 times in 2-norm; I make it as a prediction and a miss is likely).

## 11g. Results of test C and A's preview (written 10:26 UTC 5 Dec; nothing runs; the comment follows)

### C: starts different from the stored input, polished at kf 13 at D 67.74217 (standard newton_qd, ls "dz", no plant). Bar: B0 and |Delta - Delta(k13_D67)| <= 1e-24.

| start | max abs dz from C's root | first \|F\| | first Newton dz | plan_steps | result |
|---|---|---|---|---|---|
| stored input (the reference polish) | 2.5e-10 | 2.9e-22 | 2.5e-10 | 12 | converged, 6 steps (B0) |
| S1 dd 7417, zeroth order | 1.38e-6 | 1.64e17 | 1.27e16 | 27 | no step accepted (lam 0.0 at it 0) |
| S3 dd 7485, zeroth order | 1.80e-5 | 5.76e25 | 1.01e25 | 29 | same |
| S2 dd 7224, zeroth order | 5.58e-5 | 6.76e31 | 1.72e29 | 29 | same |
| I3 parabola through the three dd states | 1.73e-9 | 1.64e-5 | 2.0e-2 | 17 | same |
| M1 root(7417) + dd secant slope (7485, 7417) | 1.47e-10 | 4.00e-2 | 1.02e2 | 21 | same |
| R2 line through the roots of 7224 and 7417 | 3.41e-10 | 1.24e-1 | 2.61e2 | 21 | same |
| (plants of 10c, from the root) 1e-18 / 5e-15 | 0 in z, Delta 1e-18 / 5e-15 | 8.8e-13 / 4.4e-9 | 2.3e-10 / 3.1e-6 | 13 | stall at 2.7e-14 / 4.3e-10 |

Not run: I1, I2 (same distance class as I3). No different start reached B0, so no Delta comparison exists: the bar is not met and not failed; start-independence at C is untested.
Predictions against the result: I3 converges (11b): falsified. M1 converges (11e): falsified. R2 converges (11f): falsified. Each neighbour polishes (11d): 7417 and 7224 yes, 7485 no.

The own-D polishes of the neighbours (the standard polish from a stored dd state at its own D):

| D | converged | steps | first \|F\| | first dz | shift13 = Delta(root) - Delta(stored dd state) |
|---|---|---|---|---|---|
| 67.7224 | yes, 5.8e-53 | 6 | 6.0e-22 | 4.5e-10 | +7.37e-17 |
| 67.7417 | yes, 3.6e-54 | 9 | 1.2e-21 | 1.7e-9 | -1.98e-16 |
| 67.7422 (C) | yes, 5.4e-54 | 6 | 2.9e-22 | 2.5e-10 | -1.94e-17 |
| 67.7485 | no, stalled at 1.5e-19 | 2 | 3.9e-21 | 2.3e-9 | not available |

shift13 at 67.7417 exceeds the chain's B1 (|shift13| <= 1e-16); an exact difference of two converged polishes (B0 holds for each), measured at three D, not an enclosure.

What the table says. A start that reaches the quadratic region has |F| of 1e-21 or lower (the own-D dd states, whose offsets from their roots are 2.5e-10 to 2.3e-9 but lie in directions F barely sees).
Every start made by moving a state in D has |F| of 1e-5 or more, even when it is 1.5e-10 from the root in max norm (M1, F 4.0e-2): the max-norm distance does not decide, the
component along the directions F sees does. The planner's plan_steps rise with that (12, then 17, 21, 27, 29). That is my reading of the mechanism (an error in an F-visible direction is amplified
by the shooting by 1e8 or more); I did not measure the directions. Not a statement about Delta: with these starts the polish cannot start.

### A's preview: b3_diag3.py --path=F --noweak --ref=ROOT, one thread each, 10 steps; B3 = |F| <= 1e-50 and |Delta - Delta(ROOT)| <= 1e-24 (summ_F.py; the +1e-12 shifted reference must miss: it does, exit 1, for every D 40 run)

| D | plant | recovered on the F path | last \|F\| | blocks | Delta - ref | dz path (10c / PLAN4) |
|---|---|---|---|---|---|---|
| 40 | 1e-18 | yes | 2.0e-58 | 4 | -9.9e-28 | stalled |
| 40 | 1e-15 | yes | 2.7e-58 | 5 | +1.8e-27 | recovered |
| 40 | 5e-15 | yes | 2.3e-58 | 6 | +1.8e-27 | recovered |
| 67.74217 (C) | 1e-18 | no | 1.6e-20 after 10 blocks | 10 | wanders, +-1e-16 | stalled |
| 67.74217 (C) | 5e-15 | no, no trial passes Armijo at block 5 | 6.8e-12 | 5 | -1.3e-10 | stalled |

At C on the F path the 1e-18 plant creeps (|F| 1.5e-19, 1.2e-19, 9.2e-20 ... 2.3e-20, 1.6e-20 with dz 1e-9 to 3e-9 and Delta-ref of +-1e-16): not converged at 10 steps. So the dz rule is not the only cause
of the stalls at C; at D 40 it is the cause of the 1e-18 stall (the F path recovers it). 1e-17 and 1e-21 at D 40 were not run. The replay is not newton_qd(ls="F") bit for bit (same acceptance test, the replay's own bookkeeping); no qd_window run with ls "F" was made.
Under 10d's rule A is therefore not a fix for C: the diff stays proposed and unapplied.

## 12. t5's third order (hc received after my turn 3184): desk comparison, the stall's pending step, then the chains at A and B (written 10:30 UTC 5 Dec, before the chains and before the comparison)

t5: (i) dd row minus qd kf 21 row where both exist, with the qd rows' err; at the real stall (D 67.7485, |F| 1.5e-19) the pending
Newton step's dDelta (stop and report if above 3e-15); (ii) the chains at up70_D62.0098 and up70_D65.0117, each polish gated by B0, a
failing node reported as failed and not retried with a changed rule; report each c13 with its kind of number and the limitation
(start-independence passes at D 40, unmet near D 67.7); (iii) options 1 and 2 (cut-back studies) written here as open.

Facts found before any new computation (read from main's hp/data and from the records of section 11):
- D 67.7485 (and D 67.7417) is not one of the 342 rows. delta_dd.csv has rows at 67.74217 and 67.756966 only; the two states come from
  the continuation's test records (up70.jsonl lines 334-344, kc 146 ks 130, `dnp` corrector). The stall is on a stored state of the same
  run and layout, not on a published row. My earlier "1 of 4 unplanted polishes stalls" counts two rows (7224, C) and two non-row states.
- The stalled record (rec_nbroot_67.7485.jsonl): it 0 applied lam 1 with dDelta -3.33e-16 and raised |F| 3.9e-21 -> 1.5e-19; it 1 has the
  pending step dz 1.15e-10, dDelta -1.96e-17, lam 0.0 (no trial accepted).

### 12a. The pending step at the stall

Reading: the pending dDelta is the first-order Delta change the unaccepted Newton step would make. Pre-run bar: |pending dDelta| <= 3e-15
(t5's stop line); it is -1.96e-17, so no stop. Calibration (planted truth: converged polishes where the answer is known): for 7224, 7417
and C, compare the first step's dDelta and the sum of the applied lam*dDelta with the exact shift13 (an exact difference of converged
polishes). Prediction before: the first step's dDelta equals shift13 within 30% at the three (the step is Newton, F is 1e-21). If it
does not, the pending value at 7485 is not a bound and I say so. What the stall can hide: first order only, -1.96e-17 left after
-3.33e-16 applied; beyond first order it is unmeasured (the lam 1 step raised |F| 40-fold). An estimator, not an enclosure.

### 12b. dd row minus qd kf 21 row

No D belongs to both sets: the kf 21 rows (delta_kf21.csv, 56 rows, D 67.742203, 67.8, 67.9, ...) and the 6 dd rows of D 67.70-67.77
(67.709291, 67.722443, 67.74217, 67.756966, 67.761016, 67.767091) differ in D; step 0 (section 7) already did the one near pair
(67.742203 vs 67.74217) by interpolating the dd rows, e_A = +1.0378e-15. New: interpolate the kf 21 rows (err 3.1e-19, "kf21 vs cut",
a spread over cut levels, not an enclosure) to each of the 6 dd rows, Lagrange through the n nearest kf 21 rows (n 5..9, mpmath 60
digits), and subtract. Control (planted truth through the same code): leave each kf 21 row of D <= 68.6 out and predict it from the
others, the same n; a choice enters the spread only if its largest miss is <= 3e-16 (step 0's rule). Mutation: add +3e-15 to the dd
rows, e must rise by 3.0e-15 +- 3e-16, and `--mutate=plant` (shift left out) must exit 1. The pinned dd rows (T73/T75, D 67.767578-67.795044,
not among the 342) go in a separate block.
Predictions (before): e = c13 - shift13 with c13 = 1.043e-15 (pin family, slope -2.157e-17 per D): 67.74217 -> 1.04e-15 to 1.06e-15
(step 0 and the chain), 67.722443 -> 0.97e-15 (shift13 +7.4e-17 measured in 11d), the other four in [0.74e-15, 1.34e-15] (|shift13| <= 3e-16).
Pass: |e| + spread <= 3e-15 at every row. What it shares with the dd rows: the equations (hp model.rs), the layout kc 146 ks 130 M 32 kt 36
and the hp kernel, so it does not test the layout's own errors (the "check" part of 2e-15); it tests the precision, the cut and the polish.

### 12c. The chains (go from t5's (ii))

`chain.sh D62 up70_D62.0098.npz` and `chain.sh D65 up70_D65.0117.npz` (kf 13 -> 17 -> 21 -> no cut; each stage from the previous
polish; B0 = converged and |F| <= 1e-50; a stage that fails B0 stops that chain and the node is reported as failed, no retry with other settings;
standard `dz` rule, nothing changed). 2 jobs x 2 threads, nice 10, about 35-45 min. Predictions as section 4: c13 A 1.166e-15
[0.99e-15, 1.34e-15], B 1.101e-15 [0.94e-15, 1.27e-15], |shift13| <= 3e-16, acceptance P1-P4 of section 5 (P4 and e_nodes.py only after both chains
and only with t5's word; this order names the chains). Kind of number reported with each c13: an exact difference of two converged
polishes at one node (B0), not a spread and not an enclosure. Stated with each: the start-independence control passes at D 40 (4 of 5
plants recover, #1192) and is unmet near D 67.7 (section 11g), so the chain's c13 at A and B inherits that; node A (D 62) and B (D 65) have
no planted control of their own.

### 12d. Open, deferred by t5: the cut-back studies

| option | what it would show | cost | my prediction |
|---|---|---|---|
| 1 kf 13 -> 17 -> 21 at C, then cut back to kf 13 and polish with the standard rule | start-independence at C by a different start on the same family: the offset of the cut-back start is c13 = 1e-15 on the family | 2 chain stages, about 10 min at 2 threads | stalls like the 1e-15 plant at C (can fail) |
| 2 the same cut-back at D 40 from the stored #1192 kf 17 and kf 21 states | whether a cut-back start recovers where the plants do (it must, if the D 40 control is to carry over); no chain, stored inputs | about 5 min | recovers to 1e-24 |

Option 1 would settle whether the stall at C is an offset-size effect or a property of the layout; option 2 only whether the cut-back start is a valid control.

### 12b-rev. The interpolation control failed as written; the revision (written 10:32 UTC, before any e was computed)

As written (leave out each kf 21 row of D <= 68.6, bar 3e-16, same n) the control passes for no n: largest misses n 4 5.2e-12, n 5 3.0e-14,
n 6 5.5e-16, n 7 6.4e-16, n 8 9.7e-16, n 9 6.9e-16 (s12_kf21.log, first run). The cause is one row: leaving out the first kf 21 row
(D 67.742203) is an extrapolation by 0.058 below the next node, which no use needs (the dd rows lie 3e-5 to 0.033 below it, or between
the first two nodes). Every other left-out row misses by <= 2.5e-16 at n 6-9 (67.8: 1.6e-16 to 2.5e-16; D >= 67.9: <= 1.1e-16); n 4 and 5 fail
everywhere. The threshold is not loosened. The revision changes the control's set, not its bar: (a) the pass rule for n is the largest
miss over the kf 21 rows of D 67.8-68.6 (interior interpolation, with the gap to the next node 0.158 when 67.8 is left out, wider than the
0.058 gap the dd rows between the first two nodes use), bar 3e-16; (b) the first row's left-out miss is kept as a conservative
extrapolation check: for a dd row below the first node its miss is scaled by the ratio of the Lagrange node products at that D to the
node product of the left-out case (about 0.16 at D 67.709, 0.07 at 67.722, 1e-3 at 67.74217), an estimate, and added to that row's
bar sum; (c) the as-written failure stays on record and the script prints it. Mutation and plant controls unchanged. A revision made
after seeing the failure, not before it; disclosed in the report.

### 12e. Results of (i) (written 10:32 UTC; the chains run beside it, k13 stages of D62 and D65 converged in 65 and 67 s)

12a. The pending step at the stall of D 67.7485 (not a row; nearest rows 67.74217 and 67.756966):

| polish (own D, stored state) | first dDelta | sum of applied lam*dDelta = shift13 | ratio | end |
|---|---|---|---|---|
| 67.7224 (row) | +7.398e-17 | +7.371e-17 | 1.004 | converged |
| 67.7417 (no row) | -1.988e-16 | -1.983e-16 | 1.003 | converged |
| 67.74217 = C (row) | -1.938e-17 | -1.937e-17 | 1.001 | converged |
| 67.7485 (no row) | -3.330e-16 (applied, lam 1) | -3.330e-16 | 1.000 | stalled, |F| 1.5e-19 |

Calibration held (prediction: within 30%; it is 0.4%): the first Newton step carries the shift13 of the three converged polishes to 0.4%,
and their second dDelta is 3e-3 to 1e-3 of the first. At 7485 the pending step at the stall is dDelta -1.96e-17 (dz 1.15e-10, lam 0.0), 5.9% of the
first, so the iteration is not quadratic there; the lam 1 step raised |F| 40-fold (3.9e-21 -> 1.5e-19). First-order reading: the stored state is
about 3.5e-16 from its own root in Delta (-3.33e-16 applied, -1.96e-17 pending); 8.5 times inside 3e-15, 100 times inside the pending-step stop line.
Not an enclosure: beyond first order the stall's Delta is unmeasured. The stop line (3e-15) is not reached.

12b. dd row minus kf 21 row interpolated to the row's D (s12_kf21.py, s12_kf21.log; planted +3e-15 recovered as 3.0e-15 at every row; the
--mutate=plant control fires, exit 1: s12_kf21_mutate_plant.log). n 6-9 pass the revised control (largest miss 1.7e-16 to 2.5e-16); the
control as written fails (12b-rev). The half range is over n 6-9 plus, for the two rows below the first kf 21 node, the scaled edge term.

| D | e = dd - kf 21 | half range + edge | |e| + spread | prediction |
|---|---|---|---|---|
| 67.709291 | +7.89e-16 | 3.0e-16 | 1.09e-15 | held |
| 67.722443 | +9.47e-16 | 1.2e-16 | 1.07e-15 | held (0.94e-15 to 1.00e-15; c13 - shift13 = 0.97e-15) |
| 67.74217 | +1.0735e-15 | 1.1e-19 | 1.07e-15 | MISSED by 1.3e-17 over the band edge 1.06e-15 |
| 67.756966 | +1.019e-15 | 1.5e-17 | 1.03e-15 | held |
| 67.761016 | +1.046e-15 | 1.6e-17 | 1.06e-15 | held |
| 67.767091 | +1.078e-15 | 1.6e-17 | 1.09e-15 | held |
| pinned 67.767578 to 67.795044 (5 rows, not among the 342) | +1.04e-15 to +1.10e-15 | <= 1.6e-17 | <= 1.12e-15 | none written |

At D 67.74217 three numbers: step 0 (dd rows interpolated to the qd D) +1.0378e-15, chain c13 - shift13 = +1.0619e-15, this one +1.0735e-15; they
span 3.6e-17. Every row is 2.7 times inside 3e-15 or better (largest bar sum 1.09e-15 at D 67.709, 1.12e-15 at the pinned rows). The qd rows' err
is 3.1e-19, a spread over cut levels, not an enclosure. Shared with the dd rows: the equations (hp model.rs), the layout kc 146 ks 130 M 32 kt 36 and the hp
kernel, so this is not an independent check of the layout's own errors. It tests the precision, the cut and the polish, at 67.71 to 67.80 only.

### 12f. Results of (ii), the chains at A (up70_D62.0098) and B (up70_D65.0117) (written 10:36 UTC; started 10:30 UTC, ended about 10:35, 2 threads each)

Every stage of both chains passed B0 (converged, |F| <= 1e-50; |F| 4.6e-55 to 2.2e-54; 4 to 6 steps, 52 to 77 s each). No stage failed and nothing was
retried; the standard `dz` rule throughout. e_nodes.py (log e_nodes.log, exit 0), run after the chains; its node C is the pilot (c13 of #1176
on the pin family less the pilot's kf 13 shift; section 7 dropped the chain at C), a change to e_nodes.py made now.

| node | D | c13 | band written | c17 | c21 (B2 bar 1e-22) | shift13 (bar 3e-16) | e = c13 - shift13 | e / 3e-15 |
|---|---|---|---|---|---|---|---|---|
| D 60.3 (#1192) | 60.306291 | +1.1845e-15 | | | | -3.4e-18 | +1.1879e-15 | 0.40 |
| A | 62.009781 | +1.1575e-15 | 0.99e-15 to 1.34e-15 held | -6.98e-20 | +3.71e-24 | +3.55e-19 | +1.1572e-15 | 0.39 |
| B | 65.011736 | +1.1001e-15 | 0.94e-15 to 1.27e-15 held | -6.89e-20 | +4.05e-24 | -1.30e-17 | +1.1131e-15 | 0.37 |
| C (pilot only) | 67.74217 | +1.0425e-15 | 0.89e-15 to 1.20e-15 held | | | -1.94e-17 | +1.0619e-15 | 0.35 |

Predictions: c13 A 1.166e-15 (measured 1.1575e-15, -0.7%), B 1.101e-15 (measured 1.1001e-15, -0.1%); shift13 within 3e-16 at both: held. P1 (|e| <= 3e-15)
holds at A, B, C and D 60.3: 2.6 times inside or better. P2 held. P3: the four nodes lie on a line, slope -1.665e-17 per D, largest residual 3.8e-18 (bar 3e-16).
Independent check (kf 15 record at D 65.011736, M 32 nols corrector, earlier and unrelated): e_B - 1.215e-15 = -1.02e-16, bar 5e-16: held.
At C the pilot e (1.0619e-15) is +2.4e-17 from step 0 (1.0378e-15, bar 2e-16) and -1.2e-17 from the kf 21 comparison of 12b (1.0735e-15).

A finding about a control. e_nodes.py --mutate=p3 (moves e at B by 5e-16, P3 must then fail) exits 1, but the first runs with three nodes
(D 60, A, B; C was missing) exited 1 because C was missing, not because P3 fired: with three nodes the line absorbs the shift, the largest residual
is 1.2e-16 against the 3e-16 bar, so P3 did not fire (a computation of mine, checked: 3 nodes +5e-16 at B -> 1.2e-16; +5e-16 at A -> 3.2e-16; 4 nodes, B -> 3.6e-16).
With the pilot's C as the fourth node the control fires: 3.5e-16 > 3e-16 (e_nodes_mutate_p3.log, exit 1; the unmutated run exits 0). It fires by a thin
margin: P3 with four nodes resolves a displacement of about 5e-16 at B, not smaller; the real residuals (4e-18) are 80 times below that.

Kinds of numbers. c13, shift13, c17, c21 and e are exact differences of converged polishes (B0) of one layout at one D: neither a spread over fit choices nor
an enclosure. The values between the nodes are an assumption, supported by P3 (four nodes on a line to 4e-18, three of them chains), not measured. e does not
contain the layouts' own errors (M, kt, kc, ks), which are the "check" part of the 2e-15. The 23 pilotB rows (D 61.04 to 61.63) have no state; they lie between
D 60.3 and A (1.19e-15 and 1.16e-15), covered by continuity, an assumption.

Limitation, stated plainly: the start-independence control passes at D 40 (4 of 5 plants recover, #1192) and is unmet near D 67.7: no planted shift is
recovered at C (0 of 4 under the `dz` rule; the Armijo preview recovers none of the two tried either), and no second start reaches the basin. Nodes A and B have no
planted control of their own. So these e values are polishes from the stored state at each node, with its own start-independence not shown below D 67.7 or at D 62 and 65.
At A and B all eight stages converged quadratically in 4 to 6 steps and the unplanted shift13 is small (3.6e-19 and -1.3e-17);
the one non-quadratic stall I saw in the unplanted polishes (D 67.7485) is a state that is not a row.

## 13. P4, the headline (t5's word after the third order, hc to dh170: go with the measured nodes; written 10:38 UTC, before the run)

Run: hp/review/rv2_planted.py at wip/i1198 f6233659 (clean checkout, no change since the controls), `--window=67.767091`, the six plants N1, N2, N3, N4,
C1, N5 each by `--only=NAME --out=p4/real`, N5 with the printed spec of e_nodes.py (section 12f):
`--plant_e=nodes:60.306291=1.187859e-15,62.009781=1.157161e-15,65.011736=1.113135e-15,67.74217=1.061878e-15`
(piecewise linear in D, flat above C and, for 60.1 < D < 60.306291, at the first node's value). Then `--verdict=p4/real`. Cost: no solve, 6 single-process
runs, expected minutes (the controls took about a minute each); well under the hour t5 set. Script p4_run.sh.
Controls (run before the real e, section 10, same code): Z const:0 reproduces N1's centre (difference 0.0, bar 1e-12); K const:3e-15 reproduces N3's
(difference 0.0); K with --mutate=e_sign misses N3 by 1.5e-9 (must exceed 1e-10), so the mutation fires. The verdict's own controls (C1 outside, S against
B/10 fails, S against L + 2B fails) are read in the run; a control that does not fire voids the reading, no threshold changes.
Pass rule, as in section 5 and 8: S holds iff |centre - o - L| <= B = 3.0e-9 for N1, N2, N3 and N5 (o = +2.405e-9); the old rules (N1-N3 inside the
48-fit range, C1 outside) as before. Asked by t5: N5's centre offset from the planted limit L, and whether the corrected value stays within 3.0e-9 of it.
Prediction (written now, from the stored N1 and N3 centres only, not from N5): the plant is N1 plus e(D) above 60.1 with e between 1.06e-15 and 1.19e-15,
so by linear scaling of N3 - N1 = -3.361e-9 per 3e-15, N5's centre is about +2.1e-9 to +2.25e-9 above L, centre - o about -0.15e-9 to -0.32e-9. The 48-fit
selection (two lowest degrees within 2.5x of each group's best residual) is not linear in the plant, so I allow +-0.5e-9: held iff N5's centre - o lies in
[-0.8e-9, +0.2e-9]. The earlier sentence of section 5 ("moves the centre by about 0.9e-9") is a looser scaling of N3's -2.35e-9 and is superseded by this one.
Kind of number: the centre of 48 fits' limits for a planted truth, a spread over fit choices of a synthetic data set whose truth is known. It is neither an
enclosure nor a measurement of the real limit. The shift it gives is the effect of the measured e(D) on the headline centre, if e(D) between the nodes follows
the line P3 tests and the rows below D 60.3 carry no coherent error (the earlier-D rows are N1's residual pattern as is).

### 13a. P4 result (written 10:39 UTC; run 10:38 UTC, 6 single-process runs, 20 s; log p4/real/verdict.log, exit 0; p4_run.sh)

| plant | 48 fits: range about L | centre - L | centre - o - L | inside |
|---|---|---|---|---|
| N1 real residual pattern | -4.32e-10 .. +7.26e-09 | +3.4155e-09 | +1.0105e-09 | yes |
| N2 iid per-band noise | -1.21e-09 .. +8.95e-10 | -1.569e-10 | -2.5619e-09 | yes |
| N3 N1 + 3e-15 above 60.1 | -6.98e-09 .. +7.09e-09 | +5.43e-11 | -2.3507e-09 | yes |
| N5 N1 + e(D), measured nodes | -8.68e-10 .. +7.19e-09 | +3.1624e-09 | +7.574e-10 | yes |
| N4 N1 + 3e-14 (informative) | -4.32e-08 .. +6.60e-09 | -1.8274e-08 | -2.0679e-08 | yes |
| C1 control (non-analytic term) | +1.98e-09 .. +9.04e-09 | +5.5103e-09 | +3.1053e-09 | OUTSIDE (as it must) |

VERDICT: SURVIVES. Old rules hold (N1-N3 inside, C1 outside); S holds, largest |centre - o - L| = 2.56e-09 over N1, N2, N3, N5, B = 3.0e-9; N5's is 7.6e-10,
4.0 times inside B. The verdict's controls fire: C1 outside; S against B/10 fails; S against L + 2B fails. The e_sign mutation on the measured nodes
(p4/real_mut) gives centre +2.4304e-09 against +3.1624e-09, a difference of 7.3e-10 (must exceed 1e-10): it fires.
The measured e(D) moves N5's centre by -2.53e-10 from N1's (8% of B); the sign-flipped e by -9.9e-10 (a centre that is the midpoint of the extreme fits is not
odd in e).

The prediction of section 13 is MISSED: centre - o of N5 lies in [-0.8e-9, +0.2e-9] was the claim, +7.6e-10 is found, 5.6e-10 above the band edge. The earlier
sentence of section 5 (a move of about 0.9e-9) is also missed (found -2.5e-10). Cause, from p4/real/*.json (a reading after the run): the mean per-fit shift
does scale as predicted (N5 -3.19e-10, N3 -8.68e-10, ratio 0.368 against e/3e-15 = 0.367), but the centre is the midpoint of the extreme fits, and the
fits at the extremes (15..65.0, 1/n, 18 is the lowest in N3 and N5) respond to the tilt of e (-1.7e-17 per D) and not only to its mean: the per-fit ratio
(N5-N1)/(N3-N1) runs from -2.1 to +0.82 over the 30 fits. A per-fit linear scaling by 0.37 would have given a centre of +2.9e-9 (not a prediction, computed
after the run); it is closer, but the written prediction was the centre-level scaling, and it failed.
Kind of number: a spread over 48 fit choices of a planted data set with a known truth: an estimator range and its centre, not an enclosure and not a
measurement of the real limit. The planted e follows the four measured nodes and the straight line between them (P3), flat above C; rows below D 60.1 carry
no planted e (they keep N1's residual pattern). The shift is that of the synthetic truth P8/Q2, for the same fit selection as the headline's.
