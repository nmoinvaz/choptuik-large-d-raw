# Forecast (written 2026-12-25 16:35 UTC, before any solve; fit script out-1326s5up/fc.py)

Delta of solution 5 from polynomials in 1/(D-2), degrees 6/8/10, through the 25 stored rows (all 32-point, 3e-6 off near D 50):

| D | forecast | spread |
|---|---|---|
| 46 | 1.90251 | 1e-5 |
| 63 | 1.71666 | 1e-5 |
| 105 | 1.52003 | 2e-5 |
| 170 | 1.40848 | 3e-5 |
| 250 | 1.3509 | 2e-5 |
| 300 | 1.331 | 5e-4 |
| 519 | 1.29 | 1e-2 |
| 1291 | 1.25 | 2e-2 |

Beyond D 250 the fits diverge (no data); the series limit 1.2282 is the only anchor. The 48-point value should
differ from the 32-point one by 3e-6 at D 46 to 9e-8 at D 74 (ECHO_LADDER section 3), falling further with D.

Time per point (corrected 2026-12-25 17:45 UTC after the pilots): the 20-60 min guess is wrong. One held Newton
iteration at M 48 takes 350 to 415 s on one nice'd thread (load 13 on 12 threads). The kf 5 stage of a null solve (pilot a,
D 46, |F| 1e-7 start) took 3932 s through the second weak-direction pass. Expect 3 to 4 h per point for kf 5, 9, 13, so
3 workers over 15 h give about 12 points, not 20. The 17 listed D to 250 do not all fit; D above 250 are not reached at M 48.
Points needed: 17 listed D from 45 to 250 (45,46,47,50,54,58,63,68,74,82,92,105,120,140,170,200,250), then 300..8000 (10 more).
Result forecast: the 48-point rows move Delta by 1e-6..3e-6 near D 50, and by under 1e-8 above D 105.

## D 250 on 48 points (written 2026-12-25 21:05 UTC, before the run)

Start: the stored 32-point state raw/I1326-ladder/high/fifth/D250_h5.npz (kf 5, kc 220, old tail, Delta 1.35092870127),
not the series state (conv_v form, no converter to a ladder state exists in my branch). Series value 1.350936157959, moving
6.5e-6 with M.
- Delta at kf 5 on 48 points: 1.35093 to 1.35094 (32-point grid change at D 74 is 9e-8, at D 46 3.3e-6; the series moves 7.5e-6
  from the stored 32-point value). Agreement with the series within 1e-5 is the expected outcome.
- Risk: the stored state has an old tail (kc 220); the D 120 solve from such states converged only linearly and failed.
  Probability the kf 5 base point solves: 50%.
- Time: 2.2 h for kf 5, 4.5 h with kf 9, 7 h with kf 13 (D 47: kf 5 7900 s, kf 9 4450 s).
