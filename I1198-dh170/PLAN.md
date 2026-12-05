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
