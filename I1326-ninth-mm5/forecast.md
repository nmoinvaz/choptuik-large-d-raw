# Forecasts (I1326 solution 9, mm5). Times are UTC from date -u.

## F1, written 15:24: solution 9 at D 74 from the blend of 4 to 8, law 1/(n+1), M 17 J 130, a 0.030
- Held Levenberg-Marquardt (lmrow.py), lmfree.py twice, weak2.py solve. 2 threads, peak 3 GiB, 20 to 60 min. Stop at 90 min.
- A root with |R| below 1e-12 and A 6.32 to 6.35, Delta 1.638 to 1.648: less than even from the first start.
- Two smallest singular values near 4e-11 and 4e-10. jstep at J 130 between 1e-4 and 1e-2 in size.

## F2, written 15:25: solution 8 walked from D 74 to infinity (ninth_walk.py, M 17 J 150, a 0.030)
- 11 D, 5 to 10 min each at 2 threads, so 1 to 2 h; peak 4 GiB. Stops after 4 refused points.
- Delta at infinity 1.07 to 1.08, A 6.66 to 6.70. jstep below 1e-5 at every D: better than even.

Scored F1 15:51: not met from the first start. Held and free LM stall at |R| 2.7e-6 (Delta 1.640919, A 6.3380): the third singular direction (3.2e-6) holds it.
The reduction on two directions never solved its regular system.

## F3, written 15:51: the same state, reduction on three directions (weak2.solve k=3), M 17 J 130
- Regular system solved (miss below 1e-12) from the start state: even chance. Then a root: less than even. 10 to 30 min, stop at 40.

Scored F3 16:11: met. k=3 solved the regular system and went down to |R| 2.7e-9; k=2 from there ended on a root:
M 17 J 130 a 0.030, |R| 6.0e-14, Delta 1.63901629, A 6.34409, h3/A 0.1848. Singular values 4.0e-11, 3.5e-10.

## F4, written 16:11: ladder of the candidate at D 74 (lad.sh), weak2.py with conv_fast.py
- jstep at J 130 below 1e-4; J 130 -> 150 moves Delta by under 1e-4. M 17 -> 21 -> 25 by under 1e-3 each.
- a 0.025 J 160 and a 0.033 J 150 come back within 1e-4: less than even for a 0.025. About 1 h; stop at 2 h.

Scored F4 (in part) 16:20: jstep at J 130 is -4.3e-3 (forecast below 1e-4: missed). J 150: Delta 1.63485173, jstep +5.0e-6.

## F5, written 16:20: lad2.sh, J 150
- M 17 -> 21 moves Delta by under 1e-3, 21 -> 25 by under 5e-4. a 0.033 within 1e-4 of a 0.030. a 0.025 needs J 170 and comes within 1e-3.
  J 170 at M 17 within 1e-5 of J 150. About 1 h.

Scored F5 (in part) 16:57: the padded M 21 state has |R| 25; the reduction from it walked away (killed at Delta 1.624 and still moving), and the
center-held solve stalled at 3.3e-6. Walk of 8 (F2): 7 points to D 130; at D 170 the reduction stalls in the weak directions from the predictor. Stopped.

## F6, written 16:57: ninth_lift.py to M 21 (new harmonics first), then weak2 solve
- |R| after the new harmonics below 0.1: even chance. Then a root within 1e-3 of 1.634852: better than even. 30 min.

## F7, written 16:57: second start of 9 at J 150 from 6, 7, 8 only, law 1/(n+2) (no state of 9)
- A root with Delta 1.634852 within 1e-5 and A 6.34817: even chance. 40 to 60 min.

Scored F6 17:11: met in part. M 21 J 150 root: |R| 7.3e-14, Delta 1.64037006, A 6.3410498, jstep +5.4e-6. M 17 -> 21 moves Delta by
+5.5e-3, far above the 1e-3 forecast (solution 8 moved 3.4e-5).

## F8, written 17:11: M 25 J 150 from the M 21 root, same route
- Delta within 1e-3 of 1.64037 (so M 17 was the coarse one): even chance. About 30 min.
