# I355-dh610: the M = 7 zero's error estimate against the matching radius, from the records of #964 to #1004 (#355 assessment)

Machine: dh610. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/355. No computation: the numbers are transcribed from
`proof/B_tail_M7.md` section 2 (choptuik-large-d at d6f36a5c), each row of `radius_estimates.csv` with its issue and raw folder
(I989-win2, I1002-rpi5, I1004-rpi5, I974-rpi5, I977).

| file | holds |
|---|---|
| `radius_estimates.csv` | xi1, kind of the quoted number, value, reading, source, issue |
| `plot_radius.py`, `radius_estimates.svg` | the graph embedded in the issue post |

The two kinds of error number differ: a noise estimate from perturbed starts (the zero's spread over solves started 1e-7 apart) and a standard error over
8 + 8 + 8 sampled solves (#1002). A "refused" row is a radius where `m7_outer.py --local` finds no zero: no solve, or 1 of 15, reaches the |r3| < 1e-6 bar.
