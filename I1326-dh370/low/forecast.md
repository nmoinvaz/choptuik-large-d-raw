# Forecasts for #1326 (low-D count of the second solution), written before each stage

Machine dh370-fedora, started 2026-12-22 23:10 UTC. Each +- below is my judgment range, not a bound.

## F1. Known solution at D 45.05 (counter control), before it is run
- State `hp/data/states/up7_D45.0507.npz`, M 32, kfreeze 13, `modecount_wind.py --lam=2.056739`, 1 thread, nice 19.
- Result: wind(g) 0 in every box; winding of det M [+1 B0, 0 U0, +1 B1a, +1 B1b, 0 B1c, +2 B1, -7 U, -12 full]
  (the stored table, MODE_COUNT.md 3). One physical growing mode, lam_phys 2.0567, gauge 0.8714.
- Cost: 104 determinants in the stored count, 20-60 s each: 40-100 min wall at one thread on a loaded machine.
  Forecast 70 min (range 35-120). This is the unit for the rest: a count of the second solution has about
  the same number of determinants per state, plus a few for its pair.

## F2. Second solution Delta at lower D (written before the first solve below 250)
From the six solved points (250..1291) with Delta0 = 1.49602649 known, polynomial in 1/n through t*(c0+c1 t+c2 t^2)
(degrees 3 and 4 agree, degree 5 does not and is dropped), and from the gap to the known solution
(the gap 0.1428 at 1291 falls to 0.1219 at 250, linear in 1/n it closes near D 45):

| D | forecast Delta | +- | known Delta (delta_all.csv) |
|---|---|---|---|
| 220 | 1.5722 | 0.0003 | |
| 160 | 1.6004 | 0.0010 | 1.70769 |
| 110 | 1.6475 | 0.003 | 1.73603 |
| 61.03 | 1.77 | 0.02 | 1.80720 |

- Walk: follows down to D 61.03 with the held solve plus releases: yes (80%). The gap to the known solution
  falls, so a merger (fold) between the two near D 45-55 is possible. Forecast: the walk reaches 61.03, and
  somewhere between 52 and 37 it stops or turns (60%).
- Rates at D 61.03 (M 32): the D = infinity M = 3 values were real 1.978 and the pair 2.438 +- 1.175i.
  Forecast: three growing modes (one real near 2.0 +- 0.1, one pair with Re 2.4 +- 0.4, |Im| 1.2 +- 0.3)
  besides lam = 0 and lam_g (about 0.90); 50% the pair is gone or moved out of the boxes at M 32 (as M = 1 -> 3 at D inf).
  Total zeros in the boxes: 5 (3 + pair counted as 2: 0, lam_g, real, pair), or 3 if the pair is absent.

## F3 (written 2026-12-23 00:39 UTC, before the D 250 release)
- The D 220 jump failed from two starts (4 states: stalls at |F| 2.7e-11; clean 2 states, degree 1: stalls at 1.1e-9).
  The D 250 jump from its own state converges in 3 steps (|F| 7e-29). Cause guessed: the held harmonics 5-13 of the D 250
  jump state are the walk's extrapolation, not solved values.
- release_ls at D 250 (h5,7,9,11,13, qq Jacobian for 9-13): forecast every harmonic released, Delta moves by < 2e-7 from
  1.563086222209 (t5's second pass on win2 forecast 1.56308622), time 60 min (range 20-180) at one thread.
- Then the jump at D 220 from D 1291, D 896 and the released D 250: forecast converges (70%).

## F4 (written 2026-12-23 01:44 UTC, before the walk from the clean D 250)
- Start from t5's ks 504 state at D 250 (Delta 1.5630862131, all of 5-13 released) by release_ls with harmonic 3 split
  off, no held jump; D 220, then 200, 170, 140. Guess states: D 1291, D 896, D 250.
- D 220: Delta 1.5722 +- 0.0003 (the smooth fit of F2; the 4-state guess gave 1.572156). Forecast: harmonics 3-13 all
  released (65%), about 2 h at one thread nice 19 (range 1-4 h). If harmonic 3 fails, stop and tell t5.
- D 250 count (M 32): 1 thread, 70 s per determinant on the 6-node layout (the known solution's 20 s on 5 nodes):
  about 104 determinants = 2 h. Real rate found by the scan: forecast one root near 2.0 (+-0.1) and the pair not seen
  by a real scan.

## F5 (written 2026-12-23 03:02 UTC, t5's changes of plan)
- Degree test (done before any D 200 solve): predicting the solved D 240 state from the other nine of t5's ten at degrees
  3..7 gives (dDelta, max|dp1|, max|dz|) = deg 3 3.6e-10, 6.8e-11, 6.2e-9; deg 4 -9.0e-12, 1.8e-12, 2.7e-10;
  deg 5 3.9e-13, 4.1e-13, 1.4e-11; deg 6 -2.6e-14, 2.8e-11, 2.8e-11; deg 7 -2.6e-14, 3.0e-10, 3.0e-10 (degtest/run.sh).
  Deg 5 has the least max|dz| and max|dp1|, so the walk uses --deg=5.
- Quad-double determinant at D 250 (pilot, 1 point, 4 parts, 3 threads): 84 s, ln|det| -486 (the dd one was -140: noise).
- Control (known D 250, h31 state, --expect=2.01170106494 --tol=1e-6 --parts=4): expect exit 0 (85%). The mutation
  --mutate=delta (the second solution's Delta in the known state) expect exit 1 (90%).
- Real scan of the second solution at D 250, lam 0.2-6.6, 14 points: 84 s each, 20 min at 3 threads. Forecast sign changes:
  lam 0 (the translation zero, in 0.2? no: below the range), lam_g 0.9496 inside the range, and one real growing rate
  near 2.0 (+-0.2). A real scan sees no complex pair. Delta forecast from the ten states: D 220 1.5721563567 +- 1e-10 (mine
  so far 1.5721563567 at h7), D 200 1.5797027270 +- 5e-10, D 170 1.594321694 +- 4e-9, D 140 1.61514207 +- 4e-8.
- D 200, 170, 140 side by side, 2 threads each, release_ls from the guess: each 2 h (range 1-5 h).
- Scan started 2026-12-23 03:14 UTC as two halves (scanA/scanB, 3 threads each, beside the mutation control).
  Forecast 7 points x 85-130 s = 10-15 min per half plus refine points.

## F6 (scored 2026-12-23 03:26 UTC)
- D 220: forecast 1.5721563567 +- 1e-10 (t5's fit). Solved 1.5721563566648. Hit. Deg-5 prediction from the ten stored
  states 1.5721563566662: dDelta 1.4e-12, max|dp1| 1.3e-12, max|dz| 5.2e-11 (below the 1e-6 line t5 set).
- D 220 harmonic 13: first step 2.41e-9, its dDelta -7.9e-14 (under 1e-9: thirteen harmonics enough here).
- D 200, 170, 140 guesses (deg 5, six nearest states used): 1.579702727012, 1.594321693780, 1.615142058613 vs t5's fit
  1.5797027270, 1.594321694, 1.61514207: agree. Release forecast: harmonic 3 ~50 min, rest ~15 min each at 2 threads
  beside 3 releases (about 2.5-4 h each, range 2-6 h).
- Scan result at D 250 (qd, 4 parts): sign changes in (0.692, 1.185) and (1.677, 2.169), none else in 0.2-6.6. Roots running.

## F7 (2026-12-23 04:30 UTC)
- Start |F| (full system, kfreeze 13) by degree, plain start from eleven states: D 200 5: 1.8e-11, 7: 3.6e-12; D 170
  5: 1.1e-9, 7: 4.5e-10; D 140 5: 2.9e-8, 7: 2.4e-8. Deg 7 chosen at all three (degsel/).
- D 220 test with plain + settle: start |F| 5.2e-12, settle converged in 2 steps, first h3 step 6.4e-14 (forecast <= 1e-9: hit).
- D 200 forecast: settle converges, h3 step <= 1e-9, Delta 1.5797027270 +- 5e-10; D 170: settle converges (60%), Delta
  1.594321694 +- 4e-9; D 140: settle may fail (50%: start |F| 2.4e-8), then D 155 first; Delta 1.61514207 +- 4e-8.
  Each about 1.5-2 h at 2 threads (D 220 took 42 min for 3-13 once started well).

## F8 (2026-12-23 05:15 UTC) D 120 and D 100, from the 14 solved states (ten + 220, 200, 170, 140), plain starts
- Delta by degree (second_walk --plain=1): D 120: deg 5 1.634742698187, 6 ...695343, 7 ...695596, 8 ...695562, 9 ...695547.
  Forecast Delta(120) = 1.63474269555 +- 4e-11 (spread over degrees 7-9: 5e-11 incl. deg 7).
- D 100: deg 5 1.662092161365, 6 ...112349, 7 ...118351, 8 ...117260, 9 ...116625. Forecast Delta(100) = 1.66209211726
  +- 1.1e-9 (deg 7 to 8; deg 8 to 9 is 6.4e-10).
- Gate met by D 140: start |F| 2.4e-8 (< 1e-7), settle 4 steps (<= 5). Start |F| at 120 and 100 below, then the
  settle steps; forecast: settle <= 5 steps at D 120 (65%), at D 100 (35%).
- D 220 test end state 1.572156356664761 vs walk3's released 1.5721563566648: hit (dDelta -1.1e-15).
- Start |F|: D 120 deg 7 7.8e-9 (deg 8 1.1e-8); D 100 deg 7 2.5e-7 (deg 8 4.9e-7). Deg 7 used for both.

## F9 (scored 2026-12-23 05:50 UTC, released h13 Delta)
| D | forecast | released Delta | miss | settle steps | first h3 step | h13 dDelta | last max abs F |
| 220 (test) | 1.5721563567 +- 1e-10 | 1.5721563566648 | 3e-11 | 2 | 6.4e-14 | +1.1e-15 | 2.8e-31 |
| 200 | 1.5797027270 +- 5e-10 | 1.5797027269888 | 1e-11 | 3 | 8.2e-16 | -4.9e-16 | 2.0e-31 |
| 170 | 1.594321694 +- 4e-9 | 1.5943216932256 | 8e-10 | 3 | 8.1e-14 | +4.6e-14 | 5.5e-40 |
| 140 | 1.61514207 +- 4e-8 | 1.6151420502103 | 2e-8 | 4 | 3.6e-12 | +7.2e-13 | 1.0e-34 |
| 120 | 1.63474269555 +- 4e-11 | 1.6347426955782 | 2.8e-11 | 3 | 2.7e-12 | +2.9e-12 | 3.2e-33 |
| 100 | 1.66209211726 +- 1.1e-9 | 1.6620921177441 | 4.8e-10 | 4 | 1.0e-10 | +4.1e-11 | 3.0e-31 |
All inside their errors. Side run (D 220 plain start, --settle 0, --harm 3 --outer 1): first h3 step 2.59e-13 (t5's guess 2e-6: miss).

## F10 (2026-12-23 05:48 UTC) D 80, from the 16 solved states (ten + 220, 200, 170, 140, 120, 100), plain starts
- Delta by degree: 6 1.702946201342, 7 ...215084, 8 ...212495, 9 ...211926. Forecast Delta(80) = 1.7029462119 +- 2.6e-9
  (deg 7 to 8 change; deg 8 to 9 is 5.7e-10). Start |F|: deg 7 1.4e-7, deg 8 4.5e-7: deg 7 used.
- Settle <= 5 steps (60%); harmonics 3-21 released (KMAX 21); forecast first-step dDelta of harmonic 15 about 1e-11
  (h13 at D 100 was 4.1e-11, at 120 2.9e-12), harmonic 19 below 1e-12 (60%).
- Also (D 61.03 deg 6-9 Delta 1.766132067, ...718, ...538, ...480: spread 6e-8; start |F| 6.2e-6 at deg 7) for later.

## F11 (2026-12-23 05:55 UTC) Delta_known - Delta_second from a 1/n fit through D 250..100 (meet.py, degrees 2-5)
| D | forecast | spread (degree) |
|---|---|---|
| 80 | 0.066622 | 6e-5 (deg 2 0.066673; deg 3-5 within 6e-6) |
| 65 | 0.04767 | 2.4e-4 (deg 3-5 within 4e-5) |
| 55 | 0.02912 | 6e-4 (deg 3-5 within 1.3e-4) |
| 50 | 0.01695 | 1e-3 (deg 3-5 within 2.5e-4) |
| 44 | -0.0015 | 1.9e-3 (deg 2 -0.00007; deg 3-5 -0.0019..-0.0013) |
Known Delta(80) = 1.769567914283 (delta_all.csv) gives Delta_second(80) = 1.7029462 from the fit, the same as F10.
Stop rule: Delta_second leaves its forecast by more than ten times the spread of deg 3-5 -> tell t5.

## F12 (2026-12-23 06:04 UTC) D 100 real-rate scan, second state and known control (14 points 0.2-6.6, parts 4, 3 threads each)
- Known control at D 100 (M 32, kfreeze 13, I1220-win2): sign change near 2.03 (D 250: 2.0117, c/n with c = 2.9 from D 250-896 gives 2.030),
  plus the gauge root near 0.95-0.97. The earlier `check --expect=2.0` ended at 1.7495 after 3 determinants, off by 0.25:
  the secant did not converge (last step -1.1e-4); the scan decides. ~15 min per scan.
- Second state: forecast the same two sign changes as at D 250 (gauge ~0.95, growing ~2.0 +- 0.05, D = inf M = 3: 1.978), no others.

### F12 scored (2026-12-23 06:50 UTC)
- Known D 100 (M 32, kfreeze 13): sign changes in (0.69, 1.18) and (1.68, 2.17) only, as forecast. Roots: gauge 0.934098283154 (formula lam_g
  0.934098283156, off 1.1e-12), real rate 2.027845936445, zero at rate 0 at -2.5e-23. My forecast 2.030 missed by 2e-3 (a rough c/n);
  the fit of D 250-896 rates in 1/n (degree 3, 4) gives 2.02787, 2.02784 and the root lies 1e-6 inside that spread.
- Second D 100: the same two sign changes. Roots: gauge 0.885869028955 (lam_g 0.885869028954, 1.1e-12), real rate 1.983709305241,
  zero at rate 0 at -2.2e-12. Forecast "about 2.0 +- 0.05": hit (D 250: 1.996259; D = inf M = 3: 1.978).
- The earlier `check --expect=2.0 --tol=0.1` on the known D 100 state ended at 1.7495 after 3 determinants (last step -1.1e-4):
  its secant from the expected value did not converge; the scan with bracketed roots is the control, not that check call.

### F13: D 65 (written 2026-12-23 07:00 UTC, before the run)
Start: plain, from D 1291...100 and D 80 at harmonic 13 (D 80's harmonics 15-21 are still being released; D 80 h13 is
the same truncation as every other state), degrees 6, 7, 8, 9: start |F| 2.2e-7, 2.1e-7, 7.7e-7, 5.0e-6; start Delta
1.749886099831, 1.749886165176, 1.749886150208, 1.749886155747 (spread of the four 6.6e-8; the error is that spread). Use degree 7.
- Delta at the end: 1.74988616 +- 7e-8. Cross-check, known Delta(65) 1.797557220 (cubic in 1/n through the nearest dd rows of
  delta_all.csv) minus the 1/n fit's difference 0.04767 (+- 2.4e-4): 1.749887, inside the spread of the cross-check.
- Settle at most 5 steps (D 80: 4); first-step dDelta of harmonic 3 about 1e-10.
- Harmonic 21 first-step dDelta below 1e-12: no more than a coin flip. D 80 has +3.5e-11, +6.4e-12, -1.5e-11, +1.8e-12,
  +1.9e-11, +5.2e-12, -6.8e-12 for harmonics 3 ... 15, so the sequence is not falling by a fixed ratio.
- Stop rule: settle over 6 steps, start |F| over 1e-5, or Delta off 1.7498862 by more than 7e-7: tell t5.
- Known Delta at D 55 / 50 / 44 from the same rows: 1.824381994 / 1.841659503 / 1.867352734.

### F10 scored (D 80, 2026-12-23 07:35 UTC)
- Delta_second(80) at harmonic 21 = 1.702946213055624 (forecast 1.7029462119 +- 2.6e-9: off by 1.2e-9, inside). Known - second = 0.06662170 (F11: 0.066622 +- 6e-5: hit).
- Start |F| 1.4e-7 (hit); settle 4 steps (forecast at most 5: hit).
- Harmonic 19's first step has dDelta -5.9e-12, not below 1e-12 (forecast 60% below: MISS). Harmonic 21's is +4.4e-17: below.
- NOT forecast: harmonic 15 at its first step (dDelta -6.8e-12) hit the Delta floor with lam 0.125 and was "not released"; harmonic 17 took lam 0
  (dDelta -5.89e-12 again, same as 19's). Harmonic 19's full step then took Delta from ...061514 to ...055624 and released, and 21 released
  with +4.4e-17. Net h13 -> h21: -6.7e-12 in Delta. run.log says "STOP: harmonic 15 is not released" because walk6.sh asks for all of them;
  the release_ls run itself went on to 21. The D 80 Delta is quoted from the h21 state; 15 and 17 are not released as steps of their own.

### F13 scored in part (D 65 at harmonic 13, 07:34 UTC): settle 4 steps (forecast at most 5), Delta 1.7498861529436 (forecast 1.74988616 +- 7e-8: off by 6e-9). Harmonics 3-13 stepped as at D 80. Harmonics 15-21 still running.

### F14: D 55 (written 2026-12-23 07:36 UTC, before the run)
Start: plain, from D 1291...100 plus D 80 and D 65 at harmonic 13 (not their later harmonics: a start for the next D would put
amplitudes of harmonics 15-19 through a polynomial fitted on states that have none), degrees 6, 7, 8, 9: start |F| 3.5e-7, 1.8e-7,
3.7e-7, 2.6e-6; start Delta 1.795257893802, 1.795258028042, 1.795257990212, 1.795258000691 (deg 7-9 within 3.8e-8, deg 6 off by 1.3e-7;
the error is 1.3e-7). Use degree 7. (A start from D 80 alone had |F| 2e-4 and was not run.)
- Delta at the end: 1.7952580 +- 1.3e-7 (cross-check: known 1.824381994 minus 0.02912 +- 6e-4 = 1.795262 +- 6e-4).
- Settle at most 5 steps. Harmonic-13 first-step dDelta about 2e-12 (D 65: +1.97e-12).
- Stop rule: settle over 6 steps, start |F| over 1e-5, or Delta off 1.7952580 by more than 1.3e-6.

### F14 scored (D 55 at harmonic 13, 08:19 UTC): settle 4 steps (forecast at most 5), start |F| from the start file 1.8e-7 (forecast), Delta 1.795257998899 (forecast 1.7952580 +- 1.3e-7: off by 1.1e-9). Harmonic-13 first-step dDelta -1.29e-12 (forecast about 2e-12, in size). D 55 stopped after h13 (cores for D 50); h15-21 not run there.

### F15: D 50 (written 2026-12-23 08:19 UTC, before the run)
Start: plain, degrees 6..9 from D 250..55 (h13 states of D 80, 65, 55): start |F| 1.7e-7, 6.4e-8, 6.4e-8, 2.0e-7; start Delta 1.824698501418, 1.824698565886,
1.824698546130, 1.824698552654 (degrees 7-9 within 2e-8, degree 6 off by 6.4e-8; error 6.4e-8). Use degree 7.
- Delta at the end: 1.8246986 +- 6.4e-8. Cross-check: known 1.841659503 minus 0.01695 +- 1e-3 = 1.82471 +- 1e-3.
- Settle at most 5 steps; harmonic-13 first-step dDelta about 1e-12.
- Stop rule: settle over 6 steps, start |F| over 1e-5, or Delta off 1.8246986 by more than 6.4e-7.

### F15 scored (D 50 at harmonic 13, 08:53 UTC): settle 3 steps (forecast at most 5), start |F| 6.4e-8 as forecast, Delta 1.82469855095516 (forecast 1.8246986 +- 6.4e-8: hit, off by 1.5e-8 from the degree-7 start 1.82469856589). Harmonic-13 first-step dDelta +1.84e-14 (below 1e-12). D 50 releases cleanly.
D 65 (KMAX 21) finished: h13 -> h21 change of Delta +1.495e-13; h17 hit the Delta floor again (as at D 80).

### F16: D 44 (written 2026-12-23 08:53 UTC, before the run)
Start: plain, from D 240..50 (h13 of D 80, 65, 55, 50), degrees 6..9: start |F| 2.9e-7, 1.0e-7, 5.7e-8, 1.1e-7; start Delta 1.868817914107, 1.868818019937,
1.868817983845, 1.868817997313 (degrees 7-9 within 3.6e-8, degree 6 off by 1.1e-7; error 1.1e-7). Use degree 7. KMAX 21 (t5: h21 at D 44).
- Delta at the end of h13: 1.868818 +- 1.1e-7. The known Delta(44) is 1.867352734 (delta_all.csv): known - second = -0.001465 (+-1.1e-7 from the second), forecast of F11 -0.0015 +- 1.9e-3, so the Deltas cross between D 50 and D 44, near 44.4.
- Settle at most 5 steps; stop rule: settle over 6 steps, start |F| over 1e-5, or Delta off 1.868818 by more than 1.1e-6.
- Meeting number (t5): compare the first harmonic of p1 of both solutions at D 44 and D 50 (A column); known has no M 32 state below D 74, so the known A at D 44 comes from the x-axis of the dd rows? it does not exist: reported only to D 74.

### F16 scored (D 44 at harmonic 13, 09:40 UTC): settle 3 steps (forecast at most 5), start |F| 1.0e-7 (forecast), settled Delta 1.868817993, h13 Delta 1.86881799354012 (forecast 1.868818 +- 1.1e-7: hit, off by 6e-9). Harmonic-13 first-step dDelta -1.22e-14. Known Delta(44) 1.867352734: known - second = -0.0014653 (forecast -0.0015 +- 1.9e-3: hit). The Deltas have crossed between D 50 and D 44. h15-21 of D 44 still running.

### F17: D 39 (written 2026-12-23 09:40 UTC, before the run)
Start: plain, from D 240..44 (h13 of D 80, 65, 55, 50, 44), degrees 6..9: start |F| 4.1e-7, 1.6e-7, 7.0e-8, 6.0e-8; start Delta 1.915941677375, 1.915941821480,
1.915941768434, 1.915941790321 (degrees 7-9 within 5.3e-8, degree 6 off by 1.2e-7; error 1.2e-7). Use degree 8. KMAX 13.
- Delta at the end of h13: 1.9159418 +- 1.2e-7. Known Delta(39) 1.894521044 (delta_all.csv, cubic in s): known - second = -0.021421.
- Settle at most 5 steps; stop rule: settle over 6 steps, start |F| over 1e-5, or Delta off 1.9159418 by more than 1.2e-6.

### F17 scored (10:28 UTC): D 39 settle 3 steps (at most 5), start |F| 7.0e-8 (deg 8), h13 Delta 1.91594178365 (forecast 1.9159418 +- 1.2e-7: hit, off 1.6e-8). h13 first-step dDelta +7.9e-15. A 4.38674. D 44 h13 -> h21 Delta shift +3.06e-11 (h15 +3.02e-11, h17 +4.1e-13, h19 -2.5e-14, h21 held at its seed, step Delta part +2.1e-17): below 1e-8, so h13 only at D 39, 36, 33 and so on, h21 again at D 30 and 20.

### F18: D 36 (written 2026-12-23 10:28 UTC, before the run)
Start: plain from h13 of D 80, 65, 55, 50, 44, 39 (plus the 16 earlier), degrees 6..9: start |F| 2.0e-7, 8.0e-8, 3.4e-8, 1.9e-8; start Delta 1.950518228062, 1.950518296964, 1.950518271002, 1.950518281983. Use degree 9 (lowest |F|), KMAX 13.
- Delta at the end of h13: 1.9505183 +- 1.0e-7 (degrees 7-9 within 2.6e-8, degree 6 off 5.4e-8; the last two hits were off 1.5e-8 and 1.6e-8). Known Delta(36) 1.914268406: known - second = -0.036250.
- Settle at most 5 steps; stop rule: settle over 6 steps, start |F| over 1e-5, or Delta off 1.9505183 by more than 1.0e-6.
