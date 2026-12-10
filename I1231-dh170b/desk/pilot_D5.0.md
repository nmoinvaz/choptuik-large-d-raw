# Pilot: D 5.0 at M 96 on dh170, preceded by a control (D 4.25); written 2026-12-10 04:02 UTC, before the run

## Premise check
- Why D 5.0 is not in macm3's six (inference, not a log line): macm3b took its M 64 starts from `I775-win/m64_D<D>.npz`, and `I775-win` has no D 5.0
  (nor D 6.0, 7.0, 8.0, 8.2). Those five are in `T79-win/m64_D5.0000.npz`, `m64_D6.0000.npz`, `m64_D8.0000.npz` and `I766-win/m64_D7.0000.npz`,
  `m64_D8.2000.npz`; hp/data/delta_dd_lowD.csv names them as the sources of the M 64 rows (D 5.0, 6.0, 8.0: data/lowD_dd_t79.jsonl). The ten others are in I775-win.
- The D 5.0 M 64 state is clean (T79-win/m64_D5.0000.log: |F| 1.31e-30, 6 steps). Its M 64 value differs from M 48 by +8.66e-12 (csv change_from_lower_M).
- macm3b's six: M 64 to 96 changes -8.2151e-11 (4.25), -5.1083e-12 (4.5), -4.8401e-14 (4.75), -1.4397e-15 (5.25), +1.0004e-16 (5.5), -7.2235e-18 (5.75).
- Build: native hp from main 4b7c45fb (hp/src and Cargo.toml unchanged since the build of 0773, so the same kernel; d43e1ef5 is in it). hpkernel from
  choptuik-main-0773/.venv. tools/lowd_lift.sh = dh370b's with `${LIFT_ARGS:-}` after --no_dtau_timing (original kept as .orig;
  the first form $LIFT_ARGS died on set -u, found by tools/test_lowd_lift_names.sh, which now passes and whose four-decimal mutant fails as it must).

## Control (planted truth: a known answer through the same path)
D 4.25 from I775-win/m64_D4.2500.npz, same options. Known answers on macm3 and t5's machine: Delta hi 3.3982728527670973, |F| 4.1e-30, change from M 64 -8.2151e-11.
Pass: converged, hi within 1e-20 of that, change within -8.1e-11 to -8.3e-11. Prediction: pass, hi bit-equal (60%; x86 against arm64 can differ in the last digit), wall 60-150 s at THREADS 6.
If the control fails, D 5.0 is not trusted and the cause is found first.

## D 5.0 predictions
- Converged, |F| below 1e-25 (the five neighbours ended at 1.8e-30 to 4.1e-30), no 'failed'.
- Change M 64 to 96 about -8e-15 (interpolating the geometric mean of D 4.75's and D 5.25's), range 1e-16 to 1e-13 in size, sign uncertain (D 5.5 is positive). Not an error bar.
- Wall: 100-250 s at THREADS 6, peak RSS 0.8-1.0 GB (D 5.25: 130 s at THREADS 3 on macm3).
- Stop condition: 2 h of wall for the unit (RuntimeMaxSec 7500 s); anything past 20 min for M 96 is already a miss.

## Note (04:05 UTC)
The queue file is inputs/list.txt, not the folder's top level (I wrote the two-line list to the wrong file), so the pilot started D 5.0 alone at 04:02:38 UTC; the D 4.25 control
was appended to inputs/list.txt and runs after it in the same lane. Its predictions above stand. D 5.0's result is read against the control's.

## Result (written 2026-12-10 04:06 UTC; run 04:02:38 to 04:04:59 UTC, run.log, out/lift_D5.0.jsonl, out/lift_D4.25.jsonl; THREADS 6, nice 10, native build)
- Control D 4.25 M 96: PASS, bit for bit against I1231-macm3b (arm64): Delta hi 3.3982728527670973, lo -1.2273168116550826e-16, |F| 4.118408593077665e-30, converged in 67 s (predicted 60-150 s: hit; hi bit-equal: hit). Change from M 64 -8.2151e-11 as on macm3.
- D 5.0 M 96: converged, |F| 1.0877652325899108e-30, 5 Newton calls, 171 steps (start 200), Delta hi 3.221701944626664, lo -5.646490187428543e-18, 66 s, peak RSS 430 MB, tails 1e-70 / 1e-46 (no 'failed').
  Change M 96 minus M 64 = -5.194e-14 (the stored M 64: hi 3.221701944626716, lo -2.1745e-17), a difference of two converged solutions of different M, not an error bar.
  Predicted: converged below 1e-25 hit; change about -8e-15 within the range 1e-16 to 1e-13 in size and sign negative: inside, 6.5x off the central value; wall 100-250 s: WRONG, 66 s; peak RSS 0.8-1.0 GB: WRONG, 430 MB.
- D 5.0 is between D 4.75 (-4.84e-14) and D 5.25 (-1.44e-15): -5.2e-14 is as large as D 4.75's, not between. The M 64 to 96 changes are not monotonic in D here.
