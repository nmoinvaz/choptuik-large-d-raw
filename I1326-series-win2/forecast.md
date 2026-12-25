# Forecasts, win2 task (solutions 6, 7, 8 by the center series, #1326). Times are UTC from `date -u`.

## F1, written 01:41: reproduce solution 5 from the stored states (conv_v.py go, same M, J, a)
- D = infinity (M 25, J 120) and D 46 (M 25, J 140): 1 to 3 Newton steps each, 5 to 8 min each at 2 threads,
  peak memory 4 to 5 GiB. Delta equal to the stored 1.22821234343685 and 1.90252051902060 within 1e-11.
- Wrong if: a difference above 1e-9, or |R| above 10 times the ulp floor.

## F2, written 01:41: planted test (next_solution.py predicts 5 from 2,3,4 and 4 from 1,2,3 at D 46, M 17, J 80, a 0.04)
- Start error of Delta of the best law: 1e-3 to 1e-2 for 5, somewhat larger for 4 (fewer and lower members).
- The held solve lands on the known solution for at least one law: Delta within 3e-3 of 1.9025 (M 17 is about 3e-3 off
  M 25 at D 46), A 5.01. Wrong if every law ends elsewhere.

## Scored 02:07: F1 and F2
- F1: met. 5.0e-13 and 4e-13 from the stored Delta; 54 s and 126 s, peak 4.97 GiB (faster than forecast: this machine is quicker).
- F2: the start errors were as forecast (law sqrt at a common a = 0.045: -9.9e-4 for 5, -2.1e-3 for 4), but the held
  solve did NOT land on the known solution: with law sqrt, asked for 4 it converged to 3 (1.8609661512, A 4.2229050) and
  asked for 5 it converged to 4 (1.8783346786, A 4.6625472). The forecast "at least one law" was wrong for sqrt.
  Cause seen: the start's higher powers are wrong (|R| 13 to 25) and the held solve drifts to the solution below.

## F3, written 02:09: center-row route (next_solution.py --center, then conv_seed.py), planted on 4 and 5 at D 46
- Row error (largest harmonic over A): 4.0e-4 for 5 from 1,2,3,4 and 1.6e-3 for 4 from 1,2,3 (rowpred.py).
- 5 lands on 1.9054408531 (M 17, J 80); 4 may or may not (its row is 4 times worse). About 3 to 6 min each.
- Wrong if 5 ends on another solution.

## Scored 03:05: F3
- 4 landed on 4 (1.878335659721, the reference). 5 missed at a = 0.04 (the exact row of 5 misses the same way, so the
  cause is the ladder's a, not the row) and landed at a = 0.045 (1.9030493104, the reference).
## Scored 03:55: solution 6 at D 46
- Deflated Newton from the 3,4,5 blend at M 17, J 80, a 0.037 found it in the first round; lifted to M 21, J 100
  (1.933299682007, A 5.294158) and M 25, J 110 (1.929935344574, A 5.303219). Not forecast.

## F4, written 03:56: ladder of 6 at D 46, a 0.037 (conv_ladder.py, 21:110, 25:110, 25:140)
- About 25 min, peak 5 GiB. Delta at M 25 between 1.929 and 1.933; change by M of -3e-3 to -4e-3 (from M 21),
  change by J below 3e-4. The 1e-5 bar will not be met at D 46 with M 25.
- Wrong if it leaves the solution (A outside 5.29 to 5.31).

## Scored 04:37: F4 (first run, a 0.037)
- Wrong: at a 0.037 J was far from converged (M 21: J 100 to 110 moved Delta by -3.8e-3; change by J forecast below 3e-4).
  The run was stopped. At a 0.045 J 130 to 150 moves Delta by -1e-8 (M 17).

## F5, written 04:47: walk of 6 from D 46 to D = infinity (conv_walk.py, M 17, J 110, a 0.045, stops 50,59,63,71.84197,74,100,250,1291)
- 12 to 18 points, 30 to 50 min. Delta at D 63 within 3e-3 of 1.7192818723 and at D 71.84197 within 3e-3 of 1.6501980562
  (M 17 is about 1e-3 off at D 46). Delta at infinity between 1.18 and 1.23 (5: 1.2282). Wrong if the walk loses the branch.

## Scored 04:57: 6 at D 46, a 0.045, ladder to (29, 140)
- (25,130) 1.931003620168, (29,130) 1.931092940559, (29,140) 1.931092931505: change by M +8.9e-5, by J -9e-9.

## F6, written 04:58: 6 at D 46, ladder 29:110, 33:110, 37:110, 37:118
- About 45 min, peak 7.7 GiB (M 37 J 118). (29,110) within 3e-6 of (29,130). Change by M: 29 to 33 about +1e-5 to +3e-5,
  33 to 37 about 3e-6 to 1e-5; so the bar is met at (33,37) or just missed. Delta stays near 1.93111, not 1.932185.

## F7, written 05:24: walk of 6 from D 74 to infinity at J 80 (M 17, a 0.045; restarted because J 110 was ill-conditioned past D 88)
- 20 to 30 min. |R| below 1e-9 at every point. Delta at D = infinity between 1.20 and 1.23.

## Scored 05:45: F6
- (29,110) 1.931091660034 (1.3e-6 from J 130: met). Change by M: 29 to 33 +3.3e-6 (forecast 1e-5 to 3e-5: smaller),
  33 to 37 -3.8e-7. Change by J at M 37, 110 to 118: +1.7e-6. Delta 1.931096 (forecast 1.93111). The bar is met.
- Peak 8.12 GiB at (37,118), over the forecast 7.7 and over the 8 GB limit. No later run of this size while the limit holds.

## F8, written 05:48: 6 at D 63, a 0.045, ladder 29:110, 33:110, 33:118
- About 30 min, peak 6.2 GiB. Change by M (29 to 33) below 1e-5, by J below 3e-6. Delta at M 33 between 1.71935 and
  1.71960 (walk at M 17: 1.7196440386; the 48-point value is 1.7192818723; at D 46 M 17 to 33 moved -1.9e-4).

## Scored 06:15: F8 (M part)
- 6 at D 63: (29,110) 1.719280232065, (33,110) 1.719281467025. Change by M +1.2e-6 (met). Delta under the forecast range
  (1.71928147, forecast 1.71935 to 1.71960); it is within 4e-7 of the 48-point value 1.7192818723.

## F9, written 06:16: field_start.py, a full solve's fields as the start
- Planted test: 6 at D 46 (6_D46.npz, a 0.045, 17:80) reaches Delta 1.930 to 1.932 and A near 5.303. Under 10 min, 1 GiB.
- Then 7 from 7_D74.npz and 7_D66.npz (a 0.045): an even chance of a root with A 5.5 to 5.7 and Delta within 0.01 of
  1.632 (D 74) or 1.690 (D 66).

## Scored 06:24: F7
- Not met: stopped at D 132.6 at J 80 with |R| 2.3e-7 and shrinking steps (forecast: D infinity, |R| below 1e-9). Cause: conditioning grows with D at a 0.045.

## Scored 06:33: F9 (planted part)
- Met: fs6 ended at |R| 5e-5, plain Newton then converged: (17,100) 1.9311229587, (21,100) 1.9304399981, A 5.303, |R| below 4e-13. It is 6.

## F10, written 06:39: fs on 7_D66 and 7_D74 with --L=2 (the data hold 5 or 6 radial nodes)
- First |R| below 100 (it was 620 with L=4 at D 74). Under 8 min each. An even chance that plain Newton then reaches |R| below 1e-9.

## Scored 06:42: F10
- First |R| below 100 not met (95 and 130); Newton did not converge at D 66 or D 74. Delta stayed within 1e-3 of the full values while the equations were not solved.

## F11, written 06:43: the same with --L=3. First |R| between 100 and 600; an even chance of neither converging.

## Scored 06:52: F11
- Neither converged (met as the losing half): D 66 ended at |R| 1.2e2, D 74 at 2.4e2.

## F12, written 06:52: fsz.py, the data-weighted solve started from a lower solution
- Planted: 6_D46 data from 5's state (c5_17_80_46) reaches 6 (Delta 1.931, A 5.303): an even chance.
- 7_D66 data from 6 at D 63: less than even. Under 8 min each.

## F13, written 07:44: lm.py (field data, omega fixed, Levenberg-Marquardt) from the L=3 fit, 7 at D 66 and D 74
- About 40 min each. |R| below 1e-9 at one of them: less than even. A 5.8, h3/h1 0.167 where they settle.

## F14, written 08:22: 7 at D 66 at a 0.036 and 0.030 (fs.py L=3 at 17:80, then lm.py with the center row)
- About 20 min to the first answer. |R| below 1e-6 at one of them: less than even. If the coefficients at j = 80 are below those at j = 40, the a is in the convergent range.

## Scored 08:33: F12, F13, F14
- F12: planted met (5 to 6); 7 from 6 failed. F13: no root at a 0.045. F14: met: a 0.030 gives a root at (17,110), |R| 7e-14, Delta 1.6953301854, A 5.7840532.

## F15, written 08:33: J and M ladder of 7 at D 66, a 0.030
- J 110 to 130 changes Delta by 1e-4 to 3e-3 (radius 1.014); 130 to 150 by a third of that. M 17 to 21 by about 1e-3.

## F16, written 08:45: 7 at D 66, ladder (21,150), (25,150), (25,170), a 0.030; walk to D 74
- Change by M 21 to 25 below 1e-5, by J below 1e-6. Delta near 1.6978. About 35 min.
- Walk: at D 74 Delta between 1.638 and 1.645 (the full value 1.63248 plus the gap seen at D 66).

## F17, written 08:59: 7 walked from D 66 down to D 46 (M 17, J 130, a 0.030)
- At D 46: A 5.54 to 5.56 (the pattern of 5 and 6), h3/h1 0.19 to 0.20, Delta 1.97 (rows of the blend). 30 min.

## Scored 09:28: F16, F17 (in part)
- F16: change by J +3.7e-9 (met); change by M 21 to 25 +2.05e-4 (not met). Delta 1.698047. Walk: D 74 1.6336617 (under the forecast 1.638 to 1.645).

## F18, written 09:28: blend of 3, 4, 5, 6 at D 60.666667, a 0.030, J 110, then deflated Newton (planted test for 8)
- The four states re-solve at a 0.030. The blend lands on 7 with at least one law: better than even. About 30 min.
- Then 4, 5, 6, 7 to 8: less than even. A near 6.0 at D 60.

## F19, written 09:28: 7 at D 66, (29,130)
- Change by M 25 to 29 below 8e-5. 15 min, 6.3 GiB.

## F20, written 09:52: 7 at D 66, a 0.030, ladder (25,130), (29,130), (33,130), (37,130), (37,140)
- Known: (29,130) 1.697968654282; (25,150) 1.698046951064; J 130 to 150 is -8.7e-6 at M 17.
- (25,130) 1.698056 +- 2e-6. (33,130) 1.697968 +- 3e-5, so 29 to 33 is below 3e-5 and may miss 1e-5. 33 to 37 below 1e-5.
  (37,140) minus (37,130): +/- 1e-5 (J 140 not measured). Delta at M 37: 1.69796 to 1.69799.
- Peak 11.5 GiB at (37,140). About 40 min in two processes of 4 threads.

## Scored 10:11: F20 (in part)
- (25,130) 1.698055880956 (met), (33,130) 1.697953736062 (met; 29 to 33 is -1.5e-5), (37,130) 1.697954074541 (33 to 37 +3.4e-7, met).

## F21, written 10:11: blends at a 0.030
- D 66 from 3 to 6 (second start of 7, J 130): lands on Delta 1.69771749 (the first start, M 17 J 130). Better than even. 30 min.
- D 74 from 3 to 7 (8, J 110): in the series' own gauge A near 6.1, Delta 1.630 to 1.634. A root by some law: even chance. 45 min.

## Scored 10:36: F20 (rest), F21 (in part)
- (37,140) 1.697945249355: change by J -8.8e-6 (met the 1e-5 mark), Delta 1.5e-5 under the forecast range.
- F21, D 66: plain Newton from the sqrt blend went to one of 3 to 6 (not met).

## F22, written 10:36
- lmrow.py for 7 at D 66 from the blend of 3 to 6 (no full-solve data): ends on 1.69771749 (M 17 J 130). Even chance.
- walk of 6 from D 66 to infinity at a 0.030 (M 17 J 130): reaches D infinity; Delta between 1.17 and 1.19. 60 min.

## F23, written 11:05: 6 at D 1291 and D infinity (walk6c running, past D 250)
- From 5 and 7 at D infinity (A 5.439, 6.296; w/winf 1.338, 1.469): 6 has Delta 1.171 to 1.181, A 5.88 to 5.92, w/winf 1.404 to 1.412.
- At D 1291: Delta 1.20 to 1.22.

## Scored 11:18: F23
- D infinity: Delta 1.1695257 (under the range by 1.5e-3), A 5.887 (met), w/winf 1.4056 (met). D 1291: 1.1962311 (under 1.20).

## F24, written 11:19
- 8 at D 74, M ladder J 130: M 21 moves Delta by about 1e-3 from M 17 (tail 2e-2), then falls.
- 6 at D infinity, (25,130), (33,130), (33,140): change from M 17 about 2e-4; 25 to 33 below 2e-5; by J below 1e-5.
- 7 second start polished at (17,130): ends on 1.69771749 (the first start) or stays at 1.698496 (a second root). Even.

## F25, written 11:18: 8 at D 74 after the order of t5 (M 17 J 130 root to the floor, M 21 from it, M 17 from the 1.6197 state; 6 and 7 at the same size)
- The M 17 state reaches |R| below 1e-12 with Delta within 1e-3 of 1.63448: less than even (it stalled at 3.3e-10 under Newton).
- M 21 J 130 from it: a root with Delta 1.630 to 1.635: even chance.
- M 17 from the 1.6197 state: comes back to the Delta of the first M 17 state: even chance.
- 6 and 7 at (17,130): Delta 1.636290 and 1.633662, at the floor.

## F26, written 11:26
- a8 and c8 ended at minima, not roots: |R| 3.3e-10 (Delta 1.634483) and 1.3e-5 (1.615904). F25: both first two items not met.
- (17,150) from the 3.3e-10 state: |R| stays above 1e-11 (the J 130 tail is 3e-4 only): better than even.
- a 0.025 at (17,130): a root (|R| below 1e-12): less than even.
- Blend at (21,130) from 3 to 7: center-held |R| near the M 17 value (3.5e-4); a root after release: less than even.

## F27, written 11:35: fold test at the 3.3e-10 state (M 17 J 130 a 0.03)
- One singular value far under the second (by 100 times or more), |u.R|/|R| above 0.9: better than even.
- The pinned solve reaches |R| below 1e-12 within 0.1 of D = 74: even chance. The script prints the linear forecast of D first.

## F28, written 11:40: ls.py, two weak directions
- Planted: 7's stalled second start (D 66, |R| 1.5e-9, Delta 1.698503) reaches |R| below 1e-12 at Delta 1.69771749: better than even. 15 min.
- 8 (D 74 stalled state): a root with |R| below 1e-12 near Delta 1.634 to 1.637, A 6.10: less than even, unless the planted test passes.

## F29, written 11:41: solution 8 at D 74 (before the grid of g)
- Delta 1.634 to 1.637, series A 6.10 (6.095 to 6.110), h3/A 0.177, omega 3.838 to 3.845, at M 17 and within 1e-3 of that at M 21.
- Controls first: 7 stalled state to 1.697717; 6 at D 74 from two weak steps away back to 1.636290.
- The ls8 run started beside the control was stopped before it printed a step (t5: controls first).

## Scored 11:47: F28 (planted)
- Met: 7 stalled state reached |R| 7.6e-14 at Delta 1.69771752 (first start 1.69771749), in 5.5 min.

## Scored 11:50: F28 (control 2)
- Met: 6 at D 74 from t = (0.2, -0.2) returned to Delta 1.63629035, |R| 7.0e-14.

## F30, written 11:51: lsgrid.py for 8, half-width 1.5, 7 by 7
- Winding +1 or -1 round the edge: better than even, since the linear step at the start is about 0.23. 20 min.

## F31, written 12:12: 8 at D 74, M 25 J 130; M 17 J 150; second start
- M 25: |R| below 5e-14, Delta 1.63557 +- 3e-4 (7 moved +1.9e-4 from M 21 to 25), A 6.1025 to 6.1035. 20 min.
- J 150 at M 17: Delta within 2e-5 of 1.63555820.
- ls.py from the center-held blend of 5,6,7 (lr8s, not from any 8 state) ends on Delta 1.63555820 within 1e-6: even chance.

## Scored 12:26: F31 J 150
- Delta 1.63553832 (|R| 2.6e-14) against 1.63555820 at J 130: -2.0e-5, at the edge of the 2e-5 forecast.

## F32, written the same time: 8 at D 76 then D 78, weak2 --D from the D 74 root (M 17 J 130)
- D 78: Delta 1.608 to 1.610, A 6.12 to 6.13, |R| below 5e-14: better than even. 15 min.

## Scored 12:34: F31 M 25
- |R| 4.0e-14, Delta 1.63541282 (within 1.63557 +- 3e-4: met), A 6.10238 (6.1025 to 6.1035: missed low by 0.0001).

## F33, written 12:34: 8 at D 74 with a 0.025 (tail 4e-3 instead of 2e-2), M 17, 21, 25 J 130
- M 17 -> 21 -> 25 steps below 5e-5, Delta within 2e-4 of 1.6355. Better than even that the steps are under a third of those at a 0.030.

## F34, written 12:35: second start of 8, run further
- lr8s (blend of 5,6,7) held at W 0.01, 0.001, then lmfree, then weak2: ends on Delta 1.63555820 within 1e-6: even chance. 25 min.

## Scored 12:36: F34 / second start of 8
- Not met: ws2 (weak2 from the held blend of 5,6,7) reached a different root, |R| 4.7e-14, Delta 1.65193, A 6.1626, h3/A 0.1809.

## F35, written 12:37: what X (the second root) will be called
(rb, X at M 21, was started at 12:36 and had printed no result when this was written.)
- "artifact of the cut": Delta moves by 1e-3 or more from M 17 to 21 or from J 130 to 150, or no root at the floor is found there.
- "a root of the series system that stays with size, not on the ladder": it moves by under 5e-4 at both (8 moved 1.4e-5 and 2.0e-5) and its h5/h3, h7/h5 fall like those of 6, 7, 8.
- "not decided": it stays but its tail falls clearly slower (h5/h3 or h7/h5 above 1.3 times the others).
- If the independent start of 8 (step 3) lands on X, then X is the eighth on the law and A is the other root.
- Forecast: X moves by 1e-3 or more or vanishes at M 21: even chance. J 150: stays within 1e-3 of 1.65193: better than even.

## F36, written 12:37: 8 from states 3..7 solved at D 76 (M 17 J 110), law 1/(n+1), held LM, minimizer, weak2; then D 74, then J 130
- At D 76: Delta 1.621 to 1.623, A 6.11 to 6.12, h3/A 0.177. Moved to D 74 and J 130: 1.63555820 within 1e-6: even chance. 45 min.

## Scored 12:51: F35
- X is an artifact of the M 17 J 130 cut: lifted to M 21 it converges to Delta 1.6355722002, A 6.1027851 (8 at M 21: 1.63557220, 6.10279); at J 150 it ran off (Delta 1.6595 and rising, stopped).
- So the second start (held blend of 5,6,7, no 8 state) reaches 8 at M 21.

## F37, written 12:56: 6 and 7 at D 74, M 17 J 130, a 0.025 (control for the 1.0e-2 move of 8)
- 6 moves by under 1e-4. 7 moves by under 2e-3. So the move of 8 is larger than either.

## F38, written 13:02: is the a-dependence of 8 a second root or a short J?
- The a 0.025 M 21 root taken back to a 0.030: returns to 1.63557220 (less than even), or another root.
- a 0.025 M 17 at J 160: moves by 2e-3 or more towards 1.636 (if J is short): less than even.

## F39, written 13:03: (c) and (d)
- (c) a .035 at M17 J130: within 1e-3 of 1.6356: better than even; within 1e-4: less than even.
- (d) |R at J+20|/sigma_2: 6 under 1e-3, 7 under 1e-2, 8 at a .025 above 1e-2 (J short explains it): even chance. The linear Delta step at J+20 for 8 at a .025 is above 2e-3 in size: less than even.
