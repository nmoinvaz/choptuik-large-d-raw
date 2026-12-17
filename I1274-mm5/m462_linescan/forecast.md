# m462 forecast (written 2026-12-17 13:37 UTC, before the first evaluation; ranges, then scored)

Prior: m460: d6 5.5e-4 (step 3.8e-6) and 9.0e-4 (7.6e-6) on the max norm, ratio 1.63; per entry of n6.a median ratio 4.1, signs agree 55%;
n6.a 29 reads as a smooth trend plus zigzag of about 2e-5 per entry (white noise of sigma 1.8e-5 would give d6 = sigma sqrt(924) = 5.5e-4, as read);
n6.a 169 ratio 37. A white noise would keep d6 at 2^-20 near 5e-4; a resolved structure would give d6 near 5.5e-4/4096 = 1.3e-7.

| quantity | forecast | P | scored |
|---|---|---|---|
| all 42 evaluations finite, exit 0 | yes | 0.95 | |
| pipeline check at j = 0 | 2.742..2.748e-28 | 0.95 | |
| vectors at j = multiples of 4 and ctl bit-identical to m460's | yes | 0.93 | |
| s = 4 d6 equals m460's d6_d.npz | yes | 0.93 | |
| 42 evaluations wall | 33 min (30..42; m455 also running), user cpu 3,150 s, max RSS 0.56 GB | 0.70 | |
| n6.a reading at the smallest steps (R21, both norms) | non-smooth 0.55, between 0.25, smooth 0.20 | | |
| if non-smooth: n6.a max d6 at s = 1 | 1e-4 .. 1e-3 (the same level as s = 4) | 0.70 | |
| if smooth: n6.a max d6 at s = 1 | 1e-9 .. 1e-6 | 0.70 | |
| n6.c and n7.p have the reading of n6.a | yes | 0.80 | |
| n7.m reads at the floor or smooth | yes | 0.60 | |
| the largest other block (s = 1) | n7.c 0.35, n8.p 0.20, n7.a 0.10, other 0.35 | | |
| flagged steps in n6.a (first differences) | at most 2 N0 and spread over j: 0.60; clustered at one j: 0.20; neither: 0.20 | | |
| control as ordered (whole-vector max-norm rise at least 10x) | passes 0.25 (the probability that the base is smooth at 2^-20); fails 0.75 | | |
| control at its own entry (n5.a 29) rises at least 10x | yes | 0.90 | |
| supplementary: d6 at s = 1 uniform over c = -17..17 (max norm varies by less than 5x across c) | yes | 0.55 | |

## Scored (2026-12-17 14:14 UTC)

See `README.md`, "Forecast scored". Hits 11, misses 2 (n7.m between, not at the floor or smooth; the d6 spread over centres 38 times, not under 5), one item where the counts matched and the rule's output differs (the ratio-100 clause).
