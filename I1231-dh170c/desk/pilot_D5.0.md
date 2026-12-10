# D 5.0 M 96 to 128, the pilot; written before the start (dh170, see the date of the file's commit and run.log for the start)

## Premise check
- The start is I1231-dh170b's converged M 96 state (Delta hi 3.221701944626664, lo -5.646490187428543e-18, |F| 1.09e-30). Its M 96 lift took 66 s at THREADS 6, 5 Newton calls, 171 steps, peak RSS 430 MB.
- Earlier M 128 history of this D range (dh170b notes): D 4.75-5.75 at M 128 stalled in an older run. That was before PR 1's loop; the loop is what this pilot is the first production use of.

## Step prediction
Last steps (delta_dd_lowD.csv): M 48 to 64 +8.656e-12, M 64 to 96 -5.194e-14, ratio -6.0e-3. Next step M 96 to 128: about +3e-16 (5.19e-14 x 6.0e-3, sign flipped by the ratio's sign).
Range 1e-17 to 1e-14 in size, sign uncertain. The steps are over different M intervals, so this is a ratio guess, not an error bar.

## Run predictions
- Converges, |F| below 1e-25 (the M 96 states of D 5.0-6.75 ended at 1e-30), 4 to 7 Newton calls, no 'failed'. Probability 65%; the other 35% is a stall (slow linear cut or no decrease) as in the M 128 history.
- Wall at THREADS 6, one lane: 220 s (range 150 to 400). Basis: 66 s at M 96, Jacobian-dominated cost scaling as M^3 (2.4x) with the same call count, plus the pass overhead.
- Peak RSS under 1 GB (430 MB at M 96).
- Stop: the unit's RuntimeMaxSec is 440 s plus the start, i.e. 2x the prediction; memory limit 24 GB (MemoryMax).
- Pilot passes (go on with 4.75 and 3.6) if: converged, |F| < 1e-25, wall within 440 s, memory under 24 GB.

## Result (10:19:23 to 10:26:46 UTC, run.log, out/lift_D5.0.log; THREADS 6, nice 10, native build of main ecad16f9a; STOPPED by the 2x rule)
- The lift did NOT converge and was stopped by watch_lift.sh at 442 s of lift wall (limit 440 s), inside Newton call 14 of 14, after 13 completed calls. No state of M 128 was written other than the checkpoint states/lift1231_p1_D5.0000_M128_ckpt.npz.
- |F|: start 2.7e-11 (M 96 state resampled to M 128, 252 steps), then 3.3e-11, 3.1e-11, 3.6e-11, 3.5e-11, 1.7e-11, 1.9e-11, 1.5e-11, 1.5e-11, 1.3e-11, 1.1e-11, 1.0e-11, 1.1e-11; call 14 printed "no decrease along the f64-Jacobian step; retrying with the exact Jacobian". Newton lam 0.004 to 1 (median about 0.1). A cut of 2.5x over 13 calls, no linear floor reached, no quadratic phase.
- Delta moves over the calls from 3.221701944626656 to 3.2217019446309 (13 calls, dDelta per call up to 1e-11, sign alternating): not settled at the 1e-13 level, so no M step is quoted.
- Per call 26-30 s, the Jacobian-dominated cost: predicted about 31 s from the M^3 scaling (hit).
- Predicted: converged |F| below 1e-25, 4 to 7 calls, 65%: MISSED (stall; the 35% case named in the desk, as in the earlier M 128 history of D 4.75-5.75). Wall 220 s (150-400): not reached, 442 s at the stop and the lift not finished (miss). Step +3e-16: no step available. RSS under 1 GB: not read in this run.
- Pilot rule: converged inside its prediction, else stop and report. D 4.75 and D 3.6 were NOT started.
