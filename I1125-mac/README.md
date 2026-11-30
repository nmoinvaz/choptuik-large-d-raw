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

## Results (2026-11-30 04:43 UTC by the clock; `python3 summarize.py` prints every number below into `summary.md`)

Code: `hp/ladder_d1e6.py` on branch `wip/i1125-fit`. The planted and real runs of the tables ran at commit 7e4365e0
(`commit.txt`); `planted_x22` and `planted_x20_p3` at d32eb05e, which only adds the ladder x22 (x21 + D 10000).

Δ(10⁶) = 1.6439041203825680454542705 ± 5.8e-24 on the 20 records (x20), and 1.6439041203825680454542703 ± 7.5e-25
with D 20000 as a labeled candidate (x21, σ 2e-26, an estimate). The ± is E: a fit estimator calibrated on planted
truth, not an enclosure. Δ∞ = 1.6438937451253575137228693 ± 5.9e-24 (x20); Δ(10⁶) − Δ∞ = 1.0375257e-5.

| # | verdict | numbers |
|---|---------|---------|
| P1 | OK | 40 of 40 cells (8 ladders x T1-T5) cover the truth at 10⁶ in at least 18 of 20 validation seeds; minimum 18 (x20 T1, x22 T3 and T5, x24w T2); sys+, sys-, ramp covered in every cell |
| P2 | OK | worst E 90th percentile 1.3e-22 (x20 T4); bar 1e-20 |
| P3 | OK | planted: F0 2.7153993918786545 equals the fit of record's F, K and D0 equal for T1-T4; real: Δ∞ and E0 equal to the record's 24 digits (difference 3.0e-25 is the record's truncation), E0 5.923e-24 identical |
| P4 | OK | x20: check 1 0.23, leave-one-out max 0.24; x21: check 1 0.22, leave-one-out max 0.35 (bars 3.5, 10) |
| P5 | OK, with a WATCH | real: forward max 0.25 (x20, x21), D 20000 predicted from the 20 below: difference -1.0e-25, sd 7.4e-25, z -0.14 (an estimate, not a record); planted T1-T3: 0 alarms in 20 seeds in every ladder (T4, T5 also 0). WATCH: on T2 the forward check cannot run at D 4000, 4628, 5555 (no quote from the points below, 20 of 20 seeds), nor on T5 at 4000 and 4628 |
| P6 | OK | E / 10 lowers coverage in 40 of 40 cells; Δ at 10⁵ judged against the truth at 10⁶: covered 0 of 20 in all five truths (error 9.3e-5) |
| P7 | BAD for 14 cases (x20) and 16 (x21), listed | at +-10σ: x20 fires in 26 of 40, x21 in 26 of 42, x21w in 28 of 42. The cases that do not fire are D 250-747 (moves up to 0.61 E, x20) and, in x21, D 20000 (+0.82 E, -0.76 E; with σ 7e-26 it fires). At +-100σ: x20 fires in 29 of 40 (not D 250-519 and 622 +), x21 in 32 of 42 (not D 250-519). No bar changed |

What P7 shows beyond the table. At D 896-1549 a 10σ shift moves Δ(10⁶) by 1.5-9.7 E while the leave-one-out z reaches only
4.6-6.7 (bar 10), so the fit's own checks do not report it; the case fires by the move. At D 2000-6666 the shift removes
the quote. The real records' leave-one-out z are at most 0.35, so the records show no scatter of that kind.

Discrepancies and what changed in the driver:

- The first Dt control (Dt 1e5, truth 1e6) calibrated Ft against the truth at 10⁶, so Ft came out 8.8e19 and the bar
  swallowed the 9.3e-5 offset: P1 stayed OK and the control did not fire. Found by that control. The driver now
  calibrates Ft at Dt and judges coverage at --Dtruth. The rows above come from the fixed driver.
- A first draft of the P3 comparison compared against the wrong key of `fit20/planted20.json` and reported False; the log
  (`planted_x20_p3.log`) has the corrected line.
- x21w, x23w, x24w (D 20000 at σ 7e-26, rel 0.7) are sensitivity rows, outside the P1 cell count of the criteria but
  included in the 40.
- D 10000, 3.2e4, 5e4, 1e5 have no record yet. They enter planted only (x22, x23, x24). Ladders for a rerun:
  x22 (adds 10000), x23 (10000, 50000), x24 (+ 100000).

Commands (from `hp/` of the branch; `RAW` is a clone of this repository):

```
python3 ladder_d1e6.py planted --ladders=x20,x21,x23,x24,x21w,x23w,x24w --held=1 --out=planted_main.json
python3 ladder_d1e6.py planted --ladders=x22 --held=1 --out=planted_x22.json
python3 ladder_d1e6.py planted --ladders=x20 --calseeds=1:10 --valseeds=11:20 --out=planted_x20_p3.json
python3 ladder_d1e6.py planted --ladders=x20 --Dt=1e5 --Dtruth=1e6 --out=planted_p6_Dt1e5.json   # exits 1 by design
python3 ladder_d1e6.py real --ladder=x20 --cal=planted_main.json --ref=$RAW/I1098-mac-a/fit20/real20.json --shift=10 \
    --out=real_x20.json $RAW/I1098-mac-a/ladder_records
python3 ladder_d1e6.py real --ladder=x21 --cal=planted_main.json --shift=10 --out=real_x21.json \
    --extra=20000:1.644412438391850587614423322259381020717:2e-26 $RAW/I1098-mac-a/ladder_records
```

Final runs 2026-11-30 04:35 to 2026-11-30 04:43 UTC; every run exited 0 except the P6 control, which exits 1 because its coverage fails.

## Follow-up: a calibrated leave-one-out bar for P7 (rule written 2026-11-30 04:46 UTC by the clock, before any run of it)

Asked by the coordinator after the first P7 table: at D 896-1549 a 10σ shift moves Δ(10⁶) by 1.5-9.7 E while the
leave-one-out z stays under the bar of 10. The bar is calibrated, not chosen:

- Statistic. For one noise seed, M = max |z_i| over the leave-one-out points i with D_i ≥ D0 of that seed's selection, the
  quantity `check 2` of the real run reports as its maximum. Planted truths T1-T5, Gaussian seeds with no shift, σ_i =
  rel_i x 1e-25, the same ladder code path as the real run.
- Seeds. N = 2000 per truth and ladder, seeds 101-2100 (the P1 calibration used 1-20, validation 21-40). A seed
  counts only when the rule quotes and every leave-one-out run on its points ≥ D0 quotes; seeds with an unrun point are
  counted apart, and stay a fire in the real check as before.
- Bar. q_k = the 99.9th percentile of M over the seeds of truth k (the value at sorted index ceil(0.999 N) - 1). The
  bar B of a ladder = max over k of q_k, rounded up to 0.1. So the false-alarm rate written down is 0.1% per
  ladder and truth, at most. Each of x20 and x21 gets its own B. The sys+, sys-, ramp columns are reported and not used.
  Report the false-alarm count per truth (seeds with M > B), the split-half agreement of q_k, and the unrun rate.
- P7 rerun: the ±10σ shift of every point of x20 and x21, check 2 at B (the bars of check 1, 3.5, and of the forward check,
  10, unchanged). Each case is put in one class: no quote; dropped (D0 above the point); check 1; leave-one-out above B;
  moved only (Δ(10⁶) moves by more than E and no check fires); not fired. Verdict: OK when every case at D ≥ 896 fires by a
  check, WATCH for the cases that fire only by the move, BAD for a case at D ≥ 896 that does not fire. D 250-747 are
  listed with their moves; the coordinator's reading is that the prediction ignores them. The real records must pass
  check 2 at B (P4), else the work stops there.

### Addendum, 2026-11-30 04:49 UTC by the clock, after a 40-seed pilot and before the full run

Pilot (x21, seeds 101-140, no shift): M by truth, median / largest: T1 1.96 / 3.66, T2 1.99 / 8.10, T3 1.88 / 10.42,
T4 9.49 / 70.4, T5 5.09 / 33.3. For T4 and T5 (exponentially decaying transients) M is set by the points D 250-519, where
the transient is still above the noise and the rule's selection has accepted D0 = 250. So the bar as written above will
be set by those two truths and sit far above the shifted cases' z of 4.6-6.7; and it is set at points that the coordinator
reads as harmless to the extrapolation. Nothing about the rule changes. Two statistics are stored per seed and truth (the
|z| of every leave-one-out point with D_i ≥ D0) and each gets its bar by the same rule (99.9th percentile, max over the five
truths, rounded up to 0.1):

- M (as written): all points with D_i ≥ D0. This bar is the one of record.
- M896 (added after the pilot): the points with D_i ≥ max(D0, 896), the range where the coordinator says a 10σ error
  matters. Its bar is reported beside the first, labeled as added after the pilot.

P7 is rerun at both bars with the same classes. A seed counts in a statistic only if its quote exists and no point in
that statistic's range is unrun. The per-truth q99.9, the split halves and the counts of seeds above 10 are reported for
both.

### Results of the calibrated bar and the P7 rerun (2026-11-30 05:47 UTC by the clock)

Tables: `summary_loobar.md` (from `python3 summarize_loobar.py`). Runs: `loobar_x20|x21.{json,log}` (2000 seeds 101-2100
per truth, 04:50-05:45 UTC, code 621e8f18), `real_x20|x21_bar_all|d896.{json,log}` (code 79e12d4a, the four exit 0;
a first launch with a wrong data path read 0 points and failed at once, its logs were moved to the Trash).

- Bar of record (all points D >= D0): x20 151.2, x21 204.7. Set by T4's low-D transient. Fires on no shifted case.
- Bar of the D >= 896 statistic (added after the pilot): x20 6.7, x21 8.0. False alarms above it: 1 of 9829 and 2 of 9873
  seeds; the per-truth q99.9 are 3.6-8.0, set by T2 (x20) and T4 and T5 (x21).
- The old bar of 10 was not calibrated. Over all points D >= D0, seeds above 10 (x20): T1 21 of 1974, T2 15 of 1959, T3 1 of 1965, T4
  1108 of 1966, T5 314 of 1965. P5's planted "0 alarms" counted the points D >= 4000 on 20 seeds only.
- P7 at +-10 sigma, both bars give the same classes: x20 no quote 16, check 2 0, moved only 10 (D 896-1549, 8000), not fired 14
  (D 250-747). x21 no quote 14, check 2 2 (D 2000, through an unrun leave-one-out run; its z, 7.60 and 7.67, is under 8.0), moved
  only 10, not fired 16 (D 250-747 and D 20000, which move Delta(1e6) by 0.82 E and 0.76 E, inside the bar).
- Verdicts at D >= 896 by the written rule: x20 WATCH (ten cases fire only by the move), x21 BAD (D 20000 +-10 sigma does not fire).
- Regression: the first P7 run (bar 10) and these agree in move, check 1, leave-one-out max and forward max in 82 of 82 cases.
- Real records' own check 2: 0.24 (x20), 0.35 (x21) over all points; 0.24 and 0.23 over D >= 896: PASS at every bar.

## Follow-up: a drop-one move check (rule written 2026-11-30 05:49 UTC by the clock, before any run of it)

Asked by the coordinator after the leave-one-out bar could not catch the ten moved-only cases per ladder: a drop-one move
check per point at D >= 896, with a bar per point from the 2000 unshifted planted seeds per truth at the 99.9th percentile,
written down before the shifts are rerun. The leave-one-out z stays recorded as information.

- Statistic. For a point i with D_i >= 896, the rule is run on the ladder without point i. m_i = (Delta_t(without i) -
  Delta_t) / E, where Delta_t is the central value at D = 10^6 of the rule on the whole ladder and E = Ft x max(h, s) of that
  whole-ladder quote (Ft of the ladder from planted_main.json). The sign is kept in the record, the check reads |m_i|.
- Bar. Planted truths T1-T5, the same Gaussian seeds 101-2100 per truth and ladder (x20, x21) as the leave-one-out bar,
  sigma_i = rel_i x 1e-25, no shift. q_(i,k) = the 99.9th percentile of |m_i| over the seeds of truth k (the ceil(0.999 n)-th
  smallest). B_i = the largest q_(i,k) over the five truths, rounded up to two significant figures, in units of E.
- Counting. A seed whose whole-ladder rule quotes nothing is out of every point's count. A seed whose drop-i fit quotes
  nothing is out of point i's count and reported apart; in the real check it is a fire, as an unrun leave-one-out run is.
- Reported with the bars: the split-half q99.9 of each point, the per-point and the family-wise false-alarm rate (the share
  of seeds where some |m_i| > B_i; the per-point rate is 0.1% by construction, and with 13 or 14 points the family-wise
  rate can reach 1.3% or 1.4%), and the median |m_i|.
- Real data. The unshifted records must pass (every |m_i| <= B_i, no drop-i run unquoted); otherwise the work stops there.
- P7 rerun at +-10 sigma on x20 and x21. The classes are those of the first rerun with one inserted: no quote, dropped,
  check 1, check 2 (z at the D >= 896 bars 6.7 and 8.0), drop-one move, moved only, not fired. The check sees the whole
  shifted ladder, its E is the shifted fit's own, and the moves are taken against that fit. The post lists which of the
  ten moved-only cases the check catches, each with the point i of its largest |m_i| / B_i. The check can fail: a shift
  that moves Delta_t but no |m_i| over its B_i stays in moved only, and the 20000 cases (0.8 E) are expected to.

### Drop-one bars (calibration done, written 2026-11-30 06:58 UTC by the clock, before the shift runs)

Code 7671d952 on wip/i1125-fit, `ladder_d1e6.py dropbar`, 2000 seeds (101-2100) per truth, exit 0 for both ladders;
`dropbar_x20.json` and `dropbar_x21.json` hold the bars and every m_i. Bars B_i in units of E (the whole-ladder quote's
E = Ft x max(h, s)), the largest 99.9th percentile over T1-T5 rounded up to two significant figures:

| D | 896 | 1000 | 1291 | 1549 | 2000 | 2231 | 2828 | 3214 | 4000 | 4628 | 5555 | 6666 | 8000 | 20000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| x20 | 4.2 | 4.1 | 3.6 | 5.1 | 5.7 | 4.6 | 2.7 | 8.6 | 5.8 | 8 | 4.1 | 3.1 | 8.9 |  |
| x21 | 4.6 | 4.6 | 7 | 5.9 | 2 | 2 | 3.1 | 3.1 | 3 | 1.9 | 9.9 | 2.1 | 3.6 | 74 |

False alarms on the calibration seeds with these bars: x20 13 of 9943 seeds (0.13%) have some |m_i| > B_i, and 122
(1.2%) have some |m_i| > B_i or a drop-one fit that quotes nothing; x21 23 of 9945 (0.23%) and 84 (0.84%). By the rule
above an unquoted drop-one fit is a fire in the real check, so the check's false-alarm rate per ladder is 1.2% and
0.84%, mostly from the unquoted channel. The bars are heavy-tailed: the 99.9th percentile is the second or third largest of about 2000, and single seeds
reach 10-16 E at x20 and 150 E at D 20000 of x21 (a selection that switches between the whole and the drop-one fit, or a
small E). The bars were not adjusted. Next: the unshifted records against them, then the shifts.

### Drop-one move check: results (2026-11-30 07:01 UTC by the clock)

Code 56f8f189 (wip/i1125-fit), runs `p7drop_runs.sh` (exit 0 for x20 and x21), tables `summary_drop.md` and
`summary_drop_calib.md` by `summarize_drop.py`. The unshifted records pass the check (x20 max m / B 0.005, x21 0.014).
Of the 20 cases that were moved only (10 per ladder), the drop-one move catches **none**: the largest m / B is 0.16 (x20)
and 0.48 (x21) against a bar of 1. A bar low enough to catch them (|m_i| of the case, 0.19-1.26 E) fires on 0.25% to 43% of
the planted seeds at that point (the table "Cost of catching" in `summary_drop.md`). The class table is that of the
leave-one-out rerun with moved only unchanged: x20 no quote 16, moved only 10, not fired 14; x21 no quote 14, check 2 2,
moved only 10, not fired 16; the move, leave-one-out max, check 1 and forward max of all 82 cases agree with that run.
Verdicts at D >= 896 by the written rule: x20 WATCH, x21 BAD (the two D 20000 cases, 0.8 E, inside the bar).

What the shift does to the quote's own E (recorded in each case from 56f8f189): with a point moved by 10 sigma the shifted
fit's E is 1.9 to 48 times the unshifted E (h, the candidates' spread, grows), so the drop-one moves, taken in units of that
E, are 0.19 to 1.26 of it. Against the shifted fit's own E, |move| exceeds 1 in two of the 24 quoted cases at D >= 896:
x20 D 8000 +10 sigma (1.19) and x21 D 8000 -10 sigma (1.26). The forward check's fires on 16 of the 20 moved-only cases
come from forward fits that quote nothing; its z stays under 3.9, and unshifted planted seeds also have unrun forward fits
(T2: all 20 of 20 at D 4000-5555), so it does not detect them.

### E-inflation check, calibrated forward z and P7 as coverage: the rule, written before the run (2026-11-30 07:07 UTC by the clock)

Asked by t5 on #1125 after the drop-one results (comment 7271324631). Nothing below has been run on the 2000 seeds.

**P7 as coverage.** A shifted case is *covered* when |Delta(1e6) shifted - Delta(1e6) unshifted| is at most the shifted
fit's own E, and a *coverage miss* when it is more and no check fires. Recorded now from the drop-one rerun (56f8f189,
`summary_drop.md`): two coverage misses at D >= 896, x20 D 8000 +10 sigma (move 1.19 of its own E) and x21 D 8000
-10 sigma (1.26). "Moved only" (the move against the unshifted E) stays in each row as information.

**E-inflation check.** E = Ft max(h, s) of the whole-ladder quote at Dt. Per ladder, E_ref = the median of E over all
quoted unshifted Gaussian seeds (101-2100) of all five truths T1-T5 pooled (the sorted list's element n // 2; sigma_i =
rel_i x 1e-25). R = E / E_ref. B_E = the largest over T1-T5 of the 99.9th percentile of R (the ceil(0.999 n)-th smallest
of the n quoted seeds of that truth), rounded up to two significant figures. A seed whose whole-ladder rule quotes
nothing is left out. The check fires when E / E_ref > B_E. The bar is of the form "E exceeds the planted spread of E"; it
is a planted-calibrated percentile of a fit statistic, not an enclosure.

**Forward z, calibrated.** For each point D_i >= 4000 (the code's default, as the real run), z_i is the forward z of
`held_z`: the point predicted from the points below it. B_i = the largest over T1-T5 of the 99.9th percentile of |z_i|
over the quoted seeds whose forward fit at D_i runs, rounded up to two significant figures. The check fires when some
|z_i| > B_i. A forward fit that quotes nothing is counted apart: its rate per point and truth is reported, it is not a
fire (the T2 truth has no forward quote at D 4000-5555 on all 20 seeds of `planted_main.json`, so counting it as a
fire would make the check fire on T2 always). The old bar of 10 stays in the rows as information.

**Calibration runs** (`ladder_d1e6.py ecal`, new subcommand): ladders x20 and x21, 2000 seeds per truth, one process
each, nice 10. Reported: the bars; the share of seeds with R > B_E, with some |z_i| > B_i and with either (the false-alarm
rates); the controls bars x 0.5 and x 0.25, which must fire more seeds; the two halves of each q99.9. Code cross-check
before the full run: `ecal --seeds=21:40` reproduces `planted_main.json` (E of the whole-ladder quote and the forward
`maxz_by_D` and `unchecked_by_D` of the validation seeds) to rounding; a run that does not stops the work. The bars of
x22, x23 and x24 are calibrated the same way on that ladder before its real run, on t5's word.

**Real runs after the bars are in the README** (`real --shift=10` with `--ecal`, with the loo bars 6.7 and 8.0, the
drop-one bars of record and the new ones): pass criteria, set before the run.
- The unshifted real E / E_ref is at most B_E and every forward |z_i| is at most B_i with no forward fit unrun, on x20
  and x21.
- The 20 cases that were moved only (D 896-1549 and D 8000, +-10 sigma, per ladder): t5 expects all 20 to exceed B_E.
  The count and each case's E / E_ref against B_E are reported, with the two coverage misses named. A case that does not
  exceed is reported as a miss of this check. The bars are not changed after the run.
- Classes of the 82 cases, first that applies: no quote; dropped; check 1; check 2; drop-one move; E inflation; forward;
  coverage miss; covered. Each row also lists every check that fires, so each check's own catches are visible.
- The regression: move, check 1, leave-one-out max and drop-one max m / B of all 82 cases equal the drop-one rerun.
- A check that has only passed is untested: the bars x 0.25 on the planted seeds must fire (control), and the shifted
  cases that exceed or do not exceed B_E are the demonstration on real data.

#### Amendment before the full run (2026-11-30 07:10 UTC by the clock)

Found while cross-checking the code on seeds 21-40, before any calibration over the 2000 seeds. On planted seeds the forward
fit often quotes nothing: at D 4000 it runs on 18-19 of 19 quoted seeds for T1 and on none for T2-T5, and T2 never runs at
D 4000-5555. The 99.9th percentile of fewer than 1000 values is the sample maximum, so a truth sets the forward bar at a
point only when at least `--mincount` = 1000 of its quoted seeds have a forward fit that runs there. The counts per truth
and point are reported. A point where no truth reaches 1000 keeps the old bar 10 and is marked uncalibrated in the output.
Nothing else in the rule changed.

Cross-check of `ecal` on seeds 21-40 against `planted_main.json` (`ecal_crosscheck.py`): E (planted Et x Ft) and the
largest forward |z| and the unrun counts per point agree for x20 and x21 and all five truths (relative difference 0; files
`ecal_x20_check.*`, `ecal_x21_check.*`). Its control, the same run on seeds 22-41, fails the cross-check
(`ecal_x20_control.*`, exit 1). The first cross-check run failed at 2e-6 in the forward z because the new code stored it
to 5 decimals; it stores full floats now.

#### Bars of record for the E-inflation check and the forward z (2026-11-30 07:25 UTC by the clock, before the shift runs)

From the `ecal` runs (code 9725e404; `ecal_x20.json`, `ecal_x21.json`, `summary_ecal_calib.md`; both exit 0 at 07:24 UTC),
2000 unshifted Gaussian seeds per truth, T1-T5.

| ladder | E_ref (median E, all truths) | B_E (of E / E_ref) | forward bars B_i at D 4000, 4628, 5555, 6666, 8000, 20000 |
|---|---|---|---|
| x20 | 2.5643e-23 | 13 | 3.1, 3.6, 3.5, 4.3, 3.7 |
| x21 | 3.3247e-24 | 29 | 3.1, 3.6, 3.5, 4.3, 3.5, 3.8 |

False alarms on the planted seeds (a seed counts once): x20 E 4 of 9943 (0.04%), forward 20 (0.20%), either 24 (0.24%); x21
E 4 of 9945 (0.04%), forward 27 (0.27%), either 31 (0.31%). The halves of each q99.9 differ by up to 1.9x (x20 T2-T5 16.2
and 11.6; x21 T1 4.6 and 10.7): the tail of E is heavy and B_E is good to a factor of about 2. Controls: the bars x 0.5 and
x 0.25 fire many more seeds (x20: E 43 and 823, forward 1921 and 6950 of 9943). The forward fit quotes nothing on 1986-1989
of 1986-1989 seeds at D 4000 for T2-T5 and on T2 at D 4628 and 5555; the bar at D 4000 is T1's alone and D 4628 uses T1-T4
(T5 runs on 91 seeds, below `--mincount`). No point is uncalibrated.

What these bars imply for the 20 moved-only cases, from the stored drop-one rerun (`real_x20_drop.json`,
`real_x21_drop.json`; known before the run, no new fit): the real E is 0.227 of E_ref on both ladders (inside B_E), and the
20 shifted fits' E / E_ref is 0.42-6.08 on x20 (at most 0.47 of B_E) and 1.58-10.95 on x21 (at most 0.38 of B_E). So the
E-inflation check as specified is expected to fire on none of the 20. The criterion "all 20 exceed B_E" stays as written;
the run reports the count, and B_E is not changed. The stored forward maxima of the four D 8000 cases (3.71-3.90) are above
the forward bars 3.7 (x20) and 3.5 (x21), so the calibrated forward check is expected to fire on them.

#### Results: E-inflation check, calibrated forward z, P7 as coverage (2026-11-30 07:27 UTC by the clock)

Code 9725e404 (`wip/i1125-fit`). Runs, all exit 0: `ecal` x20 and x21 (07:10-07:24 UTC), `real --shift=10 --ecal` x20 and x21
(07:25-07:26 UTC; `real_x20_ecal.json`, `real_x21_ecal.json`). Every figure comes from `summarize_ecal.py`
(`summary_ecal_calib.md`, `summary_ecal.md`).

| Criterion written before the run | x20 | x21 |
|---|---|---|
| unshifted real E / E_ref at most B_E | 0.227, bar 13: PASS | 0.227, bar 29: PASS |
| unshifted real forward |z| at most B_i, none unrun | max z / B 0.071: PASS | max z / B 0.071: PASS |
| the 20 moved-only cases exceed B_E | 0 of 10 (highest 0.47 x B_E): BAD | 0 of 10 (highest 0.38 x B_E): BAD |
| regression against the drop-one rerun | 40 of 40 | 42 of 42 |
| uncaught coverage miss (|move| above the shifted fit's own E, no check fires) | 0 | 0 |

Classes of the cases: x20 no quote 16, forward 2, covered 22 (of 40); x21 no quote 14, check 2 2, forward 2, covered 24 (of
42). No case is a coverage miss by class.

- The E-inflation check does not detect the shifted cases. The shifted fits' E / E_ref is 0.42-6.08 on x20 and 1.58-10.95 on
  x21, below B_E = 13 and 29. The one case above B_E is x21 D 2000 +10 sigma (31.2, also check 2). The bar is the 99.9th
  percentile of a heavy tail set by T2-T5 (x20: 12.3 against T1's 5.5; halves differ up to 1.9x), and the real E is 0.227 of
  E_ref, near the planted median of T1 (0.30). A bar low enough to fire on all 10 would fire on 84-100% of the planted seeds
  of T2-T5 on x20 (0.42 x E_ref) and 77-96% of T2 and T4 on x21 (1.58 x E_ref). The bars are not changed.
- The calibrated forward z fires on the four D 8000 moved-only cases: z / B 1.03 and 1.00 (x20, +10 and -10 sigma), 1.09 and
  1.06 (x21). The x20 D 8000 -10 sigma case is marginal: |z| 3.7106 against the bar 3.7 (1.003). The two coverage misses
  (x20 D 8000 +10 sigma, move 1.19 of its own E; x21 D 8000 -10 sigma, 1.26) are among the four: both are flagged. The
  shifted point is the predicted point itself there; at D 896-1549 the forward |z| is at most 0.57 of its bar.
- The 16 other moved-only cases (D 896-1549, both ladders) are covered: the move is at most 0.39 of the shifted fit's own E.
  Their forward fits are unrun at 1-4 of the far points (unrun is counted apart, not as a fire).
- The old forward rule (bar 10, unrun counted as a fire) fires on 10 of 24 quoted x20 cases and 12 of 28 quoted x21 cases,
  all for unrun fits; the calibrated rule fires on 2 and 2.
- False alarms on the planted seeds: x20 E 0.04%, forward 0.20%; x21 E 0.04%, forward 0.27%.
