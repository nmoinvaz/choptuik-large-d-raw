# Forecast, #360 full run of lemma 6a(7)'s flow in CAPD (written 2026-12-23 12:19 UTC, before the run)

Pilot leg 0.15 -> 0.14 at 128 bits, one process each (pilot/*.log; jump.py logcmp shows every setting overlaps):

| order | tol   | steps | wall s | B largest radius at 0.14 |
|-------|-------|-------|--------|--------------------------|
| 16    | 1e-30 | 43    | 1919   | 2.60e-12                 |
| 24    | 1e-20 | 5     | 515    | 6.93e-12                 |
| 24    | 1e-30 | 11    | 1128   | 4.15e-12                 |
| 32    | 1e-30 | 6     | 1199   | 5.98e-12                 |

Chosen: order 24, tol 1e-20 (fastest; B's radius is 2.7x the best, far below what rho_6a needs: the stored B's radius
is 7.84e-10 and rho_6a has margin 0.85).

Forecast of the full run (0.15 -> 0.0625, `real` legs with stops 0.14 .. 0.0625):
- steps: 50 to 150 (5 steps per 0.01 of xi in the pilot leg, if the step size does not grow as xi falls)
- time: 1.5 h to 4 h on one process (about 100 s per step); under the 12 h limit, so the full run starts
- B's largest radius at xi_a: 1e-10 to 1e-9 (stored python-flint run 7.84e-10; capd_m5 at M = 5 gave 0.29 of it)
- rho_6a from CAPD's B: 0.14805 (agrees with the stored 0.14804620673 to the digits that B's radius allows, 6 or more)
- every component of X and B overlaps the stored one; verdict "agree" if the radius ratio is <= 2, else "overlap only"
- swap run (hull without the reflection, radius 0.32): no rho_6a below 1; the flow may fail (exit 4) or give huge B

## Restart at 12:32 UTC
The first full run (12:18) stopped at its first --save: capd_flow writes `<prefix>_<tag>.set` and the tag `x7/50` has a slash
(exit 4, 598 s lost). Tags are decimals now (`x0.14`). Both full jobs (`full`, `swap`) were restarted at 12:32; the old
folders are `full_failed_slash_tag_0` and `swap_failed_0`.

## Known case at M = 5 (started 12:3x UTC)
#426's box (I103-macm3/A_M2_6a_M5_sub1e-18.json), xi1 = 0.3 -> 0.067 in one leg, order 24, tol 1e-20, 128 bits, one process.
- steps: 60 to 300 (capd_m5 at order 16 took 1440); time 1 to 3 h; B's largest radius 3e-6 to 3e-5 (I184: 3.03e-5, #426: 8.78e-6)
- every component of X and B overlaps I184's (the X comparison is at the 38 reals, B at 1444 real enclosures)

## Scored at 15:10 UTC
| item | forecast | result |
|---|---|---|
| full run steps | 50 to 150 | 80 (23 + 17 + 18 + 22 on the last four legs; 10 on the first two) |
| full run time | 1.5 to 4 h | 9257 s wall (2.57 h), CPU 9163 s |
| B's largest radius at xi_a (u-columns, stored coordinates) | 1e-10 to 1e-9 | 1.23e-10 (stored 9.29e-11 in the same coordinates) |
| rho_6a | 0.14805, 6 or more digits | 0.148046206504 (stored 0.148046206733: 8 digits, relative -1.5e-9) |
| overlap of X and B | every component | 50/50 and 850/850; verdict agree, worst radius ratio 1.85 |
| swap run | no rho below 1 | flow blows up (B radius 283 at the first stop, 2.7e7 at step 52, stopped by me); rho refuses at its first stop (exit 2) |
| M = 5 known case steps / time | 60 to 300; 1 to 3 h | 102 steps; 4830 s wall |
| M = 5 known case B radius | 3e-6 to 3e-5 | 4.36e-6 (stored 5.26e-6); overlap 494/494 and X 38/38; verdict "overlap only" (worst radius ratio 2.27) |
