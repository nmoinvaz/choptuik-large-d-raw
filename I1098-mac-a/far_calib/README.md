# I1098-mac-a/far_calib: what the far points add to the ladder fit, by planted truth

Coordinator (t5), Mac, 2026-11-28 20:17 UTC by the clock. Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1098.
`run.sh` (its first attempt lacked `--ladders=X` and ran ladder A; its logs were overwritten): `ladder_fit.py planted`
(main 4b2a4c5c's hp/) on truths T1-T5 at sigma 1e-25, 20 seeds, with each far point's rel 0.7 (an assumption: D 4628 to
8000 had 0.63 to 1.5). Each figure is F x E at the 90th percentile over seeds: the bar the fit would quote, from the
fit's own calibration, not an enclosure.

| ladder | T1 | T2 | T3 | T4 | T5 | F |
|---|---|---|---|---|---|---|
| x20: the 20 records, D 250-8000 | 9.4e-24 | 4.8e-23 | 1.9e-23 | 1.2e-22 | 3.9e-23 | 2.72 |
| x23: + D 10000, 20000, 50000 | 4.0e-25 | 9.0e-25 | 5.1e-25 | 8.2e-25 | 6.4e-25 | 2.55 |
| x24: + D 10000, 20000, 50000, 100000 | 2.4e-25 | 4.5e-25 | 2.8e-25 | 4.0e-25 | 3.3e-25 | 2.58 |
| x24b: + D 16000, 32000, 50000, 100000 | 2.1e-25 | 4.2e-25 | 2.8e-25 | 3.9e-25 | 3.2e-25 | 2.55 |

The three far points under way lower the planted bar 20 to 100 times; D 100000 halves it again; spacing the gaps as
16000 and 32000 instead of 10000 and 20000 changes it by under 15%.
