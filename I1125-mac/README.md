# I1125-mac: Δ(10⁶) from the ladder fit and Δ∞, planted truth first (route 2)

Machine: Nathan's Mac (task agent of coordinator t5). Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1125.
Code: branch `wip/i1125-fit` of choptuik-large-d, `hp/ladder_d1e6.py`, which imports `hp/ladder_fit.py` of main
689d6611 unchanged (RULE, the planted truths, the leave-one-out machinery).

## Pass criteria, written before any planted run (2026-11-30 04:22 UTC by the clock)

What is quoted. Δ(10⁶) is the value at D = 10⁶ (x = 1/(10⁶ − 2), 1/(10⁶ − 1) or 10⁻⁶ in the fit's variable) of the
fits the rule of `ladder_fit.py` selects. The selection (K\*, D0, up to 12 candidates) is the rule's, made at x = 0 and
unchanged. The value is the median of the candidates' values at 10⁶, h the half range of those values, s the central
fit's propagated 1σ data error at 10⁶, E = F x max(h, s). F is the largest |error| / max(h, s) over the calibration
cases of that ladder (seeds 1-20 of T1-T4 and the sys+, sys-, ramp columns, floored at 1), as the rule's own `planted`.

What the ± is. E is a planted-calibrated fit estimator: a spread over fit choices (h), a propagated data error (s),
times a factor from planted truth (F). It is not an enclosure. The data's σ are the records' err_sum (a bound to k\*,
an estimator past it), not enclosures either. A candidate point's σ (D 20000) is an estimate and is labeled so.

Planted setup (same code path as `ladder_fit.py planted`): σ_i = rel_i x 1e-25, rel as in `I1098-mac-a/far_calib`
(the 20 records' rel, far points 0.7), except D 20000, whose σ is the coordinator's estimate 2e-26 (rel 0.2); a
sensitivity row at rel 0.7 if time allows. Ladders: x20 (the 20 records, D 250-8000), x21 (+ 20000),
x23 (+ 10000, 20000, 50000), x24 (+ 10000, 20000, 50000, 100000). Truths T1-T5 at their exact value at D = 10⁶
(`truth(kind, 1e6)`, mpmath 60 digits). Calibration seeds 1-20, validation seeds 21-40.

| # | check | pass (OK) | else |
|---|-------|-----------|------|
| P1 | coverage of the truth at 10⁶, per ladder and per truth T1-T5 | in at least 18 of the 20 validation seeds the rule quotes and \|Δ_fit(10⁶) − T(10⁶)\| ≤ E; and the sys+, sys-, ramp columns are covered | BAD for that cell |
| P2 | the 90th percentile over the 40 Gaussian seeds of E and of \|error\| at 10⁶, per ladder and truth (reported) | E 90th percentile ≤ 1e-20 (`TARGET`) | WATCH |
| P3 | the driver at x = 0 reproduces the fit of record (`I1098-mac-a/fit20`: Δ∞ 1.643893745125357513722869, F 2.7154, E 5.92e-24, central 1/(D-1) K 12) | the same 24 digits and F, E to 4 digits | BAD |
| P4 | real data, same code path: Δ(10⁶) quoted with check 1 (central residuals ≤ 3.5) and check 2 (leave-one-out, ZLOO = 10, every point from D0 up run) | both pass | BAD, the reason named |
| P5 | the forward check: each far point predicted from the points below it (and from all others), z = (y − prediction) / sd, sd as the rule's check 2 | \|z\| ≤ 10 on real points; planted T1-T3: \|z\| ≤ 10 in at least 18 of 20 validation seeds (T4, T5 reported) | BAD; the direct route is recommended |
| P6 | control, planted: the coverage check must be able to fail | with E / 10 coverage fails in some cell; with the target D set to 10⁵ (not 10⁶) P1 fails | BAD (check blind) |
| P7 | control, real: one point shifted by +10σ_i and by -10σ_i, every point of the ladder | each case fires: no quote, or the point dropped (D0 above it), or check 1 > 3.5, or some leave-one-out \|z\| > 10, or Δ(10⁶) moves from the unshifted value by more than the unshifted E | BAD per non-firing case; every non-firing case is listed with its move in units of E; no bar is changed |

Deviations from these rows, and anything that disagrees, are reported in the issue and below, not edited here. The
thresholds above are not changed after a run.

## Clarifications, before any run (2026-11-30 04:26 UTC by the clock)

- P3's F is reproduced with far_calib's convention (`--seeds=20`: calibration seeds 1-10, validation 11-20). P1 uses the
  rule's default convention (`--seeds=40`: calibration 1-20, validation 21-40), which is stricter in cases.
- Real ladders (coordinator, 2026-11-30): the 20 records, plus D 20000 as a labeled candidate (Δ
  1.644412438391850587614423322259381020717 from `I1098-mm5/ladder/D20000/tail_nk/release_ls.jsonl`, σ = 2e-26, an estimate;
  never in the x20 baseline). D 10000 has no final value (its M 48 tail runs on dh170), so it enters planted only, with
  far_calib's σ (rel 0.7).
