# Order (k2) prediction, written 05:12 UTC before the runs

States (extracted from origin/main, no solve): designed `I1153-macm3/rn/rn384_D3.0280_M384.npz` (D 3.0280, h, hp, 20 nodes);
fixed tilt `I1153-macm3/m384/q384_D3.0320_M384.npz` (D 3.0320, A 0.00145, kappa 5.5, 21 nodes). Tool: weak_dir.py --w 8 --threads 14.
The sigma quoted is the exact |J x_j| (dd jvp); the +- is none, a single state each.

Known: designed rn 3.0220 sigma_1 8.3e-13 (M 384), fixed tilt 3.04315 sigma_1 5.1e-7 (M 384). f64 floor of sigma about 3e-15.

1. Chart hypothesis: designed 3.0280 sigma_1 < 1e-10 (collapse, same as 3.0220); fixed-tilt 3.0320 sigma_1 in 1e-7..1e-6.
   I put 55% on this, 30% on D (both near 1e-7..1e-6 or both collapsed, i.e. a threshold between 3.0320 and the 3.0220 / 3.0280 pair does not
   exist in 0.004), 15% on neither pattern (intermediate values).
2. Designed 3.0280: sigma_1 between 1e-13 and 1e-11 (point guess 1e-12); sigma_2..4 also below 1e-9; weak vectors centre odd-field band-edge harmonics.
3. Fixed-tilt 3.0320: sigma_1 3e-7..2e-6 (point 6e-7), sigma_8 under 1e-5.
4. Controls pass on both (|J x_j| within 3x of the LU sigma, random vector 100x sigma_1). The designed state's sigma_1 near the f64
   floor may make the exact-vs-LU control 3x fail as at the rn 3.0220 seed (there the exact value stood).
Falsified if: the designed sigma_1 > 1e-9, or the fixed-tilt sigma_1 < 1e-10.

## Scored 06:12 UTC
1. Chart hypothesis (55%): wrong. Designed 3.0280 sigma_1 2.17e-9 (not < 1e-10); fixed-tilt 3.0320 sigma_1 1.33e-8 (not 3e-7..2e-6, but not < 1e-10).
   Neither pattern: sigma_1 is intermediate in both. This is the 15% case.
2. Designed 3.0280: sigma_1 in 1e-13..1e-11 wrong (2.17e-9, 200x above the top). sigma_2..4 below 1e-9 wrong (2.18e-9, 9.8e-9, 9.8e-9). Weak vectors centre odd-field band-edge harmonics: right (centre 1.0000, Delta part under 4e-16).
3. Fixed-tilt 3.0320: sigma_1 3e-7..2e-6 wrong (1.33e-8, 23x below the bottom). sigma_8 under 1e-5: right (4.24e-8).
4. Controls pass on both: right.
Falsification condition (designed sigma_1 > 1e-9): met.
