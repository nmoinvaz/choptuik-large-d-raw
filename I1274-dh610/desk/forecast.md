# Forecasts for #1274 on dh610

Written before the pilot ran. Clock: see the line of each block.

## Block 1, before the pilot (2026-12-12 07:36 UTC, from the README's creation time)

Basis: the Mac's pilot (6 threads) took 3360 s for the LU and 3 steps (128 s) from sigma 6.3318 and ended 2e-15 from the
determinant root. dh610 is an i7-12700 (8 P + 4 E cores, AVX2) and the #1153 walk holds 10 of its 20 threads, so my 8
threads share cores.

| quantity | forecast | range |
|---|---|---|
| pilot lam - 6.331729147993894 | 3e-15 | below 1e-13 (bar 1e-10) |
| pilot steps | 3 | 3 to 4 |
| t128, the factor row's seconds | 5000 s | 3000 to 10000 s |
| pilot peak memory (n 11264, n^2 x 16 B = 1.89 GiB) | 2.4 GiB | 2.0 to 3.0 GiB |
| chart check, |F| at D 3.043 M 320 (rebuilt chart) | 2e-16 | below 1e-14 (the Mac read 9e-17 at M 384) |
| chart check control (--mutate=chart) | 1e-9 | above 1e-12 (the Mac read 1.8e-9 at D 3.04) |

### Block 1 scored (2026-12-12 08:47 UTC)

| quantity | forecast | read | verdict |
|---|---|---|---|
| pilot lam - 6.331729147993894 | 3e-15, below 1e-13 | -2.2e-15 (lam 6.3317291479938918259) | in range |
| pilot steps | 3 (3 to 4) | 3 | in range |
| t128 | 5000 s (3000 to 10000) | 999 s | missed, 3x below the range's low end: the Mac took 3360 s, and the walk beside it did not slow the LU |
| pilot peak memory | 2.4 GiB (2.0 to 3.0) | 2.16 GiB (2 269 448 kB) | in range |
| chart check |F| | 2e-16, below 1e-14 | 1.08e-27 | in range; the state was made on this platform, so numpy's h agrees to the bit and the Mac's 1e-16 does not appear |
| chart control |F| | 1e-9, above 1e-12 | 8.2e-10 | in range |

## Block 2, before the main run (2026-12-12 08:47 UTC)

Basis: t128 999 s, so the LU of M 320 is 15.3 x 999 = 15 300 s (n^3 ratio (28160/11264)^3 = 15.6). The pilot's peak was
2.16 GiB for a matrix of 1.89 GiB (n^2 x 16 B), so 0.27 GiB beyond it; the main matrix is 11.82 GiB. The pilot's
corrections fell by about 1e-6 per step at |sigma - lam*| = 7e-5, so a rate of about 0.011 per unit of shift, and the
main run has a shift of 0.01 to 0.05. The trend of gamma: 0.3224 at D 3.5, 0.3368 at 3.6, 0.15793 at 3.044375, so the
mean exponent d ln gamma / d ln(D - 3) is 0.30 between 3.044 and 3.5 and 0.24 between 3.5 and 3.6; lam rises by
p x 0.0315 in ln between D 3.044375 and 3.043, with p from 0.25 to 0.6.

| quantity | forecast | range |
|---|---|---|
| LU seconds (factor row) | 15 300 s (4.25 h) | 13 000 to 25 000 s |
| peak memory (/usr/bin/time, maximum resident set) | 13.5 GiB | 12.5 to 15.5 GiB |
| steps | 4 | 3 to 6 (max_it 16 is only a cap) |
| seconds per step | 150 s | 60 to 400 s |
| lam | 6.39 | 6.36 to 6.46 (stop if it lands outside 5.88 to 6.88) |
| gamma = 1/lam | 0.1565 | 0.1548 to 0.1572 |
| last step's \|dlam\| / lam | below 1e-13 (pass) | |
| max\|M(lam) x\| / max\|x\| | 1e-19 | below 1e-15 (pass); the pilot read 1.7e-20 |

### Block 2 scored (2026-12-12 10:46 UTC)

The main run was stopped by the coordinator after 1 h 59 min, in the column phase (RSS 1.43 GB, no jump to the matrix). The LU
seconds, peak memory, steps and lam of block 2 were not measured and are not scored. Only this was read: the column phase at
M 320 took more than 1 h 59 min, which block 2 did not separate from the LU.
