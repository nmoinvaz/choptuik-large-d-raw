# kstime: the wall time of one form-S residual against the Moebius series' order ks (#1098 far points)

dh610 (i7-12700), 18 threads, nice 10, fastmul7 (hp_z, site_z at c21ba40d), HP_HORIZON_RELAXED=1, octo-double residual
(8 parts), `I1098-mac-a/tools/ks_time.py` (raw 7c2e256e9; `--kfreeze` from 1cb44cbcc). Run on 2026-11-28 because D 50000's
downward gate (unit i1098-d50000b, ks0 51000) logged no residual pair in 2 h. It was stopped at 21:46:44 UTC for this.

| state | kfreeze | ks | residual, s |
|---|---|---|---|
| D 20000, #1088's I1088-mm5/L20000 (2659 Taylor steps, a 49.995) | 3 | 21000 / 30000 / 32700 / 32800 / 40000 / 51000 | 151 / 259 / 282 / 277 / 422 / 684 |
| D 50000, its far point's start_kc260.npz (6513 steps, a 124.995) | 3 | 21000 / 27918 | 121 / 402 |
| D 50000, the same | 13 (the gate's full system) | 21000 | 142 |

- The D 20000 state's time rises about as ks^1.7, with no step at 2^15.
- The D 50000 state's rises much faster: 3.3 times from ks 21000 to 27918. Projected to ks 51000, that gives about 75 min per residual, which fits the gate's silence. kfreeze adds 17%. The cause inside the series products is not identified.
- The setup (make_solver_s) takes under 0.5 s at every ks.

`kstime_D50000_mob50.log` (23:5x UTC, after dh610's move): the same D 50000 state with Moebius a 50 in place of 124.995
(variant_state.py mob50), kfreeze 3: ks 21000 / 27918 / 35000 take 147 / 258 / 340 s, near the D 20000 state's curve.
But from ks 27918 its residual is 5.9e90, so the series diverges at a 50 on this layout, and a smaller a is not an
option. At a 125 the same ks cost 402 s against 258 s: the products cost more as the converging series' coefficients
span more decades. A likely cause, not shown: the relaxed product's exact block scaling covers the whole exponent range.
