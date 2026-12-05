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
| x23c: + D 10000, 20000, 32000 (a fallback for D 50000; run by hand with run.sh's arguments) | 9.1e-25 | 2.6e-24 | 1.3e-24 | 2.6e-24 | 1.8e-24 | |

The three far points under way lower the planted bar 20 to 100 times; D 100000 halves it again; spacing the gaps as
16000 and 32000 instead of 10000 and 20000 changes it by under 15%.

`tailfit/` (2026-11-28, coordinator): `tools/patch_held2.py` on D 8000's tail start (I1098-mm5/ladder/D8000/tail/start.npz,
the resampled kfree-13 state at M 48) with harmonics 13-21 fitted, degree 3 in 1/n, to the final M 48 states at D 3214,
4000, 4628 and 6666 (ladder_records), against D 8000's final state (`--truth`). `d8000_tail.log`: the fit's distance from
the final values is 5.3e-18, 1.2e-18, 8.6e-19, 4.1e-17 and 2.4e-15 at k = 13, 15, 17, 19 and 21, where the start is off
by 1.1e-12, 6.6e-11, 3.9e-12, 2.3e-13 and 1.4e-14. `d8000_tail_mutate.log`: the control exits 1 and writes no state. The
states were in a temporary folder; the inputs are the named raw files.
