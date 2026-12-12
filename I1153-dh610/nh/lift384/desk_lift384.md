# desk_lift384: forecasts for the M 384 lifts of the M 320 half-node states, D 3.018, 3.017, 3.016 (#1153, t5's order of 2026-12-12 20:52 UTC)

Written before any solver call. Measured before writing (inputs, not outcomes): the seed build's asserts passed (band-limit tails 1.07e-16 and 1.11e-16, round trip 6.5e-19
and 1.3e-18; raw `build_3.0180.log`), and the bands of the M 320 state and of the seed (`p1_bands`, read 20:53:58 UTC):

| state | M | max p1 .8-.9 | .9-.95 | .95-1 |
|---|---|---|---|---|
| nh_D3.0180_M320 (macm3) | 320 | 3.99e-01 | 1.17e-01 | 5.09e-02 |
| seed384_from320_D3.0180 | 384 | 3.96e-02 | 1.54e-14 | 9.92e-15 |

The seed has no content above the M 320 band limit, so Newton must grow the top two bands from 1e-14. The walk's M 384 states read .8-.9 1.03e-1, .9-.95 2.71e-2,
.95-1 1.23e-2 at 3.0193 and 1.22e-1, 3.25e-2, 1.47e-2 at the 3.0184 start state.

## D 3.018 (seed from I1153-macm3/nh/nh_D3.0180_M320.npz, sha256 5899706c9e34196e..., REFD 2.1783780060146865; cap 5 h; 10 threads, the machine otherwise idle)
t5's forecasts are adopted where marked (t5); mine have my own basis.
- Start |F|: 1.4e-3 (5e-4..4e-3) (t5; the 3.022 lift's 3.6e-4 and a doubling of the M 320 to 384 change per 0.002). Mine: 1.5e-3 (3e-4..1e-2), wider because the 3.022 lift was on the
  re-noded chart and this is the half-node chart.
- |F| after call 1: 3e-6 (3e-7..3e-5), from the 3.022 lift's ratios |F1| / |F0|^2 = 1.5 and |F2| / |F1|^2 = 5. After call 2: 4e-11 (1e-13..1e-8).
- Calls to 1e-12: 3 (P 0.6), 4 (P 0.3), more or a stop (P 0.1) (t5; mine the same).
- lam 1 at every call (P 0.8).
- Time per call: t5 about 40 min. Mine: 36 min (30..42): the walk's calls took 2337..2456 s at 10 threads alone on 2053 tilted steps, and the M 320 plan the seed keeps has
  1772 tilted steps. Step total 3 calls = 1.8 h (1.5..2.2).
- Delta(384) - Delta(320): -1.1e-7 (-5e-8..-2.5e-7) (t5; mine -1.1e-7, -4e-8..-3e-7). The branch guard (1e-6) must not fire.
- Bands of the converged M 384 state: .8-.9 1.3e-1 (1.0e-1..1.8e-1), .9-.95 3.5e-2 (2.7e-2..5e-2), .95-1 1.6e-2 (1.3e-2..2.2e-2): the 3.0193 values grown by 1.19 per 0.0009
  over 0.0013. The top band stop line 0.05: P(above) < 0.001.

## Stop rules written into run_lift384.sh (t5's, with my reading of the second)
- call N >= 3 not converged with a cut |F|_(N-1) / |F|_N under 100: stop.
- after each call the iterate's bands (`p1_bands.py` on `ln384_D<D>_M384_ckpt.npz`): stop if .9-.95 or .95-1 is 1e-1 or more, or .8-.9 is 5e-1 or more. The converged
  states carry about 1.3e-1 in .8-.9 by themselves, so 1e-1 there would stop a correct run; the failed 3.0184 iterate read 1.0, 1.5 and 1.6. The check is first run on that iterate (must stop) and on the seed (must not).

## D 3.018, scored (21:32 UTC; unit i1153lift18, 20:55:57 to 21:31:03 UTC, one call, stopped by lift_stops.sh on the bands rule; Newton call 1 of the lift read at 21:31 UTC)
- Start |F| 8.602e-4: t5 1.4e-3 (5e-4..4e-3) hit, inside the range, 0.61 of the centre; mine 1.5e-3 (3e-4..1e-2) hit. The start has 1772 tilted steps (mine: as the M 320 plan).
- |F| after call 1 1.979e-5 (cut 43.5): mine 3e-6 (3e-7..3e-5) inside, on the high side. |F1| / |F0|^2 = 26.8, against 1.5 at the 3.022 lift.
- lam 1: hit. Call time 2106 s = 35.1 min: mine 36 (30..42) hit; t5 40: 12% under.
- Delta(384) - Delta(320) after call 1: +9.8e-10 (the branch guard reads 9.806e-10, ok). Forecast -1.1e-7 (-5e-8..-2.5e-7) for the converged state: not scorable, the state is not converged.
- Calls to 1e-12: not scorable, stopped after 1.
- Bands of the iterate (`p1_bands`): .8-.9 6.05e-1, .9-.95 4.56e-1, .95-1 1.26 (the seed: 3.96e-2, 1.5e-14, 9.9e-15; forecast for the converged state 1.3e-1, 3.5e-2, 1.6e-2): the stop fired,
  and so does t5's own wording (O(1e-1) or more above k/M 0.8). The step's max|dz| is 14.8, smallest pivot 2.8e-9 (largest 3.3e+1).
- Smallest pivots of the first call of each M 384 step, for the trend: 2.4e-5 (D 3.0202), 3.6e-7 (3.0193), 1.0e-8 (3.0184), 2.8e-9 (this lift at 3.018).
Not run: 3.017 and 3.016 (the order is "if 3.018 converges"). Nothing is running on dh610. Resuming from `ln384_D3.0180_M384_ckpt.npz` needs a start call number in run_lift384.sh (it restarts at call 1,
and the bands stop fires again on the same iterate).
