# #1177 step 1: why the pivot is weak at D 253-260

t5's session, a Fly sprite, 2026-12-04 21:24 to 21:45 UTC (`date -u`). Worktree `~/w1177` at main 906de79c, unchanged.
Probes read stored files only. No solve, no hp build, nothing committed, pushed or posted. GitHub API calls: 33 of 50
(issues and comments of #1177, #1097, #806, #807, #805, #902, #903, #787, #637, #759, #966, #603, #1087, #1088, two
directory listings, one commit lookup). Raw files came from `raw.githubusercontent.com` one at a time (hashes in
`raw/MANIFEST.sha256`, raw head b1a37593). Four processes at most, each under `nice -n 10`; every run took seconds.

## Answers

| # | Question | Answer, with the evidence below |
|---|---|---|
| 1 | What is the weak pivot? | `pivots[0]` of the octo-double LU of #603's pinned M = 32 system at horizon order 130, form A. It falls 9.8e-19 (D 225.13) to 2.9e-37 (D 259.8994). Two layers: a smooth fall that steepens as ks − σ_R reaches 0 at D 256.8 (loss of conditioning of the order-130 formulation), and, from about D 259, the fold of that truncated system at D* = 259.9033 (p_min ∝ √(D* − D)). Not a gauge direction. Not a property of the solution. |
| 2 | What was tried? | Section 2. The order cut is a real, partial cause (#902). Fixed orders 135–160 did not clear it (#903, ln 10 bar missed). The order-293 chain passes the fold but sits 1e-9 to 1e-6 off the direct values (form A) and meets a singularity at 265.08 (#966). Full solves in form S at D 263, 265.08, 267 show neither wall (#1087). |
| 3 | Is a direct solve well posed as the ladder does it? | Yes at D 250 and 263–267. Inside 253–260 no form-S solve exists, so it is untested. No datum calls for bordering, deflation or another parameter. The fold, the thing that would, belongs to the order-130 system. |
| 4 | Pilot | Form S by `ladder_new.sh` at three D, the stored rows' own D: 255.05502978, 258.06797468, 259.89943950. Bar and controls in section 4. About 23 thread-hours, 3 to 4 h wall on mm5. |

## 0. The band's rows, reproduced

`python3 -I probes/p0_band_counts.py hp/data/delta_all.csv probes/p1_pmin.csv` (log `probes/p0_band_counts.log`).

| Count | Value |
|---|---|
| rows in `delta_all.csv` | 2539 |
| err_kind "weak pivot", whole table | 127, D 246.2616 to 259.8994, err 2.1e-10 to 1.5 |
| err_kind "fits extrapolated", whole table | 26, D 258.9957 to 259.7148, err 0.028 to 0.14 |
| rows with D in [253, 260] | 139: 112 weak pivot, 26 fits extrapolated, 1 series (D 260.0, err 1e-10) |
| of those, chain_fit rows | 138, every one with err above 1e-6; max err 1.5 at D 259.8992 and 259.8994 |
| weak-pivot rows below D 253 | 15 (from D 246.26), all with err at or below 1e-6 |
| sources of the 138 | chain_nsr 121, chain 9, chain_ns 5, chain_nat 3 |
| err × p_min over the 127 weak-pivot rows | 4.24e-37 to 4.56e-37 (K = 4.4e-37, err printed to two digits) |

The issue's "127 + 26 in D 253-260" is the whole table: the 127 start at D 246.26. In the band the count is 138, and 138
of 138 chain_fit rows exceed 1e-6. The "138 of 153" reads right with 153 = 127 + 26.

## 1. What the weak pivot is

**Matrix.** The Newton matrix (exact Jacobian) of #603's pinned system: M = 32, form A, horizon order ks = 130,
kfreeze 3 (p₁ harmonics 5–13 held on the held fit, 15 and up zero), octo-double. `anm_run.py` forms its LU at each base
(`Solver.olu_pivots_at` returns `lu.pivot_range()`) and stores `pivots: [pmin, pmax]` in `anm_run.jsonl`. The exporter
takes `pivots[0]` of the record of the step from each state (`hp/export_delta_all.py` `backbone_pivots`). I did not read
`pivot_range`'s definition (it lives in a crate that is not on this machine); I take it as the range of |U_ii|.

**How small.** `probes/p1_pmin.py` on `I603-win2/{chain,chain_ns,chain_nat,chain_nsr}/anm_run.jsonl` (181 records) and
`I1087-mac/chain/ks_chain3b_legs_anm_run.jsonl` (77 records). Log `probes/p1_pmin.log`, CSV `probes/p1_pmin.csv`.

| D | margin ks − σ_R (order 130) | p_min, order 130 | p_max, order 130 | p_min, order 293, nearest state |
|---|---|---|---|---|
| 225.13 | 15.8 | 9.77e-19 | 7.9e31 | – |
| 235.13 | 10.8 | 3.50e-22 | 2.6e33 | – |
| 240.12 | 8.3 | 7.31e-24 | 1.5e34 | 1.34e-15 (D 239.86) |
| 245.64 | 5.6 | 4.37e-27 | 1.0e35 | 1.63e-16 (D 245.56) |
| 250.17 | 3.3 | 1.07e-29 | 5.1e35 | 3.03e-17 (D 250.11) |
| 253.07 | 1.9 | 1.46e-31 | 1.4e36 | – |
| 255.06 | 0.87 | 1.14e-32 | 2.8e36 | 1.82e-18 (D 255.80) |
| 256.95 | −0.07 | 2.68e-34 | 5.4e36 | – |
| 258.07 | −0.63 | 4.63e-35 | 8.0e36 | 4.28e-19 (D 258.20) |
| 259.00 | −1.10 | 1.61e-35 | 1.1e37 | – |
| 259.49 | −1.35 | 5.92e-36 | 1.3e37 | 2.30e-19 (D 259.46) |
| 259.80 | −1.50 | 1.71e-36 | 1.4e37 | 2.09e-19 (D 259.74) |
| 259.8994 | −1.55 | 2.87e-37 | 1.5e37 | – (order 293: 2.44e-20 at D 263.58) |

The margin is 128.4 − D/2, which is ks − σ_R with σ_R = (D − 2)/2 + 2.6 (notes/LARGE_D_BASICS.md §2; the formula
reproduces its tabled 10.34, 3.89, −0.09 and the fold's −1.55 to within 0.02). Error bar: none; each value is one record.

**What its smallness means.** The four readings the task names, tested against the data:

| Reading | Verdict | Evidence |
|---|---|---|
| Fold | **Yes, from D 259 on, and only of the order-130 system** | P2, below. The order-293 chain has no real fold there. |
| Loss of conditioning in the formulation | **Yes, the main cause below D 259** | The slope of ln p_min steepens with falling margin (P1). Raising ks lifts Δ's grip by e^18.5 to e^34.8 at fixed z (#902). p_min at order 293 over order 130 is e^18 at D 237.8 and e^39 at D 259.8 (P4). |
| Near-degenerate mode | Partly: the weakest σ come in equal pairs, but p_min is not one of them | Pairs: σ₁ = σ₂ = 1.461e-25 at D 245.56, kfreeze 13 (`I1088-dh370/weak_sv/`). p_min/σ₁ of the ks 130 Jacobian is 141, 15, 10.7 at D 237.13, 249.01, 253.80. p_min/g is 6.6, 7.6, 10.3 (g = Δ's grip, #902 README). |
| Gauge direction | **No evidence for it** | The weak vectors carry Δ (share 0.91 to 0.99 at ks 130, harmonic 1; #902 README) or are the harmonic-3 pair (Δ share 1e-4; #903 c102). The gauge is fixed by the pin. λ_g, the gauge rate, is a derived quantity that follows the same 1/p_min law (#807). The pair's Δ share is small, but its σ falls 15 to 17 times per unit D at onset (#903 c102), so it is not a constant-σ null direction either. |

### P1: the fall is not a pure exponential

`probes/p1_pmin.py`. Least-squares slope of ln p_min against D in windows. The spread column is the largest residual in
ln over the window's states (p_min's scatter about the line; I did not test it for a period).

| Window D | slope of ln p_min per unit D | states | spread (ln) |
|---|---|---|---|
| 240–243 | −1.154 | 6 | 0.44 |
| 243–246 | −1.332 | 4 | 0.18 |
| 246–249 | −1.430 | 5 | 0.38 |
| 249–252 | −1.514 | 8 | 0.24 |
| 252–255 | −1.749 | 28 | 0.59 |
| 255–258 | −1.794 | 14 | 0.26 |
| 258–261 | −2.889 | 98 | 1.33 (includes the fold factor, P2) |
| 246–253.5 (#805's range) | −1.407 | 18 | 0.75 (note quotes −1.44) |

Six-wide windows: −1.24 (240–246), −1.42 (246–252), −1.64 (252–258); the last minus the first is −0.40. The planted
control, a pure e^(−1.4 D) with 0.3 scatter on the same D, gives 0.00 ± 0.06 (300 seeds). That scatter is independent per state and the real one is correlated in D, so this control
is weak; the steepening is a measured trend, not a tested one.
Order 293, D 240–263.7: slope −0.51 (spread 1.04).

### P2: the pivot goes as √(D* − D) near the fold

`probes/p2_fold_pivot.py probes/p1_pmin.csv` (and `--mutate`). Model ln p = a + b (D − D*) + α ln(D* − D), D* held at
259.90330383 (#829, from Δ's series; an independent estimator). The decision rule was in the script before the run.

| Window D ≥ | states | α̂ (free) | rms ln, α free | rms ln, α = 0 | rms ln, α = ½ |
|---|---|---|---|---|---|
| 259.00 | 86 | 0.506 | 0.056 | 0.435 | 0.056 |
| 259.30 | 80 | 0.513 | 0.042 | 0.392 | 0.043 |
| 259.60 | 69 | 0.473 | 0.027 | 0.281 | 0.032 |
| 259.80 | 52 | 0.498 | 0.0002 | 0.184 | 0.0006 |
| 259.85 | 41 | 0.499 | 0.0001 | 0.119 | 0.0002 |

- p_min/√(D* − D) at D ≥ 259.85: 4.61e-36 to 4.95e-36 (max/min 1.073, 41 states).
- Planted truths through the same code, 200 seeds, 0.02 noise in ln, D ≥ 259.6: α = ½ reads 0.500 ± 0.004, α = 0 reads
  0.000 ± 0.004, α = 1 reads 0.999 ± 0.004. So α̂ = 0.47 to 0.51 cannot come from a smooth pivot.
- Mutation, D* moved by +0.01: α̂ = 0.797 (D ≥ 259.6), 1.383 (D ≥ 259.85), rule reads OUTSIDE. As required.
- D* free (scan 259.8996 to 259.93): best 259.9025 at α̂ 0.44, against 259.9033. Both estimators agree to 8e-4.

Error bars: α̂ is a least-squares fit, its ± the planted spread (an estimator spread, not a bound). D* is a spread over
bases and approximants in #829, below 1e-13 (not a bound).

Reading: at the chain's front the pivot vanishes as the fold's square root, which fits the fold mode being the weakest
direction there. The fit was not run below D 259; there the slope is the smooth fall of P1.

### P3: the pivot's envelope against direct solves, independent of track C

`probes/p3_err_vs_ladder.py RAW hp/data/delta_all.csv probes/p1_pmin.csv`. Reference: the ladder fit's prediction of Δ
at 57 of the order-293 chain's states (`I1087-mac/chain/chain_vs_ladder.csv`), interpolated to the 138 band rows by a
degree-7 Chebyshev fit in D. Control: its leave-one-out error is 9.8e-14 (in-sample 7.6e-14), 3 orders below the smallest
departure compared (3.5e-8). A second check: `hp/i1087/predict.py` at the three stored rows' own D gives
row − prediction of +2.5306e-5, −3.4667e-3, −4.89373e-2, the interpolant's +2.531e-5, −3.467e-3, −4.894e-2 to four digits.

| D | rows | \|row − ladder\| | err | max \|dev\|/err |
|---|---|---|---|---|
| 253–255 | 26 | 3.5e-8 to 1.8e-5 | 3.0e-6 to 4.4e-5 | 0.457 |
| 255–257 | 8 | 1.9e-5 to 2.7e-4 | 3.9e-5 to 1.6e-3 | 0.649 |
| 257–258.5 | 11 | 5.3e-4 to 6.6e-3 | 2.3e-3 to 1.3e-2 | 0.504 |
| 258.5–259.5 | 20 | 7.4e-3 to 2.8e-2 | 1.3e-2 to 8.6e-2 | 0.620 |
| 259.5–259.9 | 73 | 2.9e-2 to 4.9e-2 | 9.1e-2 to 1.5 | 0.317 |

- All 138 rows lie within their err of the direct-solve prediction (worst 0.649 at D 255.055). The rule's K-halved
  mutation fails at 8 rows against the ladder (it failed at 13 against track C in #806). So the envelope can fail.
- |row − ladder| × p_min over the 112 weak-pivot rows: 5.1e-39 to 2.87e-37. #805 calibrated K/2 = 2.2e-37 against
  track C. Against the ladder the largest is 1.3 times that, so the factor 2 in K leaves 1.53, not 2 (discrepancy 3).
- The departure does not diverge at the fold: |row − ladder| = 4.9e-2 at D 259.8994, while p_min → 0. There the law
  K/p_min = 1.5 overstates the departure by 30. The row's Δ is the truncated system's Δ* + a₁√(D* − D), 1.6345, not the
  continuum's 1.6834.

Error bars: the ladder's E is an estimator set by the candidate fits' spread (3e-20 to 1.5e-19, F_t = 1 from planted
truths), not a bound. The interpolant's LOO is a cross-validation estimate.

### P4: the margin, and the order-293 chain across the fold

`probes/p4_margin_and_293.py`. Raising the order from 130 to 293 at matched D:

| D | margin (130) | ln(p_min 293 / p_min 130) |
|---|---|---|
| 237.8 | 9.5 | 18.3 |
| 245.6 | 5.6 | 24.3 |
| 250.2 | 3.3 | 28.7 |
| 254.1 | 1.4 | 32.6 |
| 256.95 | −0.08 | 36.1 |
| 258.07 | −0.63 | 36.8 |
| 259.5 | −1.35 | 38.2 |
| 259.8 | −1.50 | 39.3 |

The order-293 chain's Δ minus the ladder prediction, across D* = 259.9033 (same script, `chain_vs_ladder.csv`):
−1.5e-9 (D 250.11), +7.3e-9 (255.80), −6.3e-8 (258.20), −7.4e-8 (259.19), +1.5e-7 (260.25), +2.8e-7 (260.93),
−1.0e-6 (262.38), −4.4e-7 (263.60). The order-130 row at D 259.20 departs by −2.0e-2 (P3's CSV), 2.7e5 times the order-293 chain's −7.4e-8 at D 259.19. So
the continuum shows no feature of the order-130 fold's size at 259.9, to the form-A offset of 1e-7.

### P7: track C against the ladder at D 260.0

The table's series row at D 260.0 (err 9.99e-11) minus the interpolant: +9.1e-12 (0.09 of its err).
`probes/p7_series_row_260.py`. So track C, the comparator that calibrated K, is good to about 1e-11 at the band's edge.

## 2. What has been tried

| Issue (comment id) | What | What it found |
|---|---|---|
| #603 (6907214562, 6907203288) | Chain on main's exact freeze projector from D 225.13 | 122 steps to D 259.8997 (59 h, 35 refusals, 0.10 D/h over the run), stopped by the coordinator's order for #903. It cleared the rounded-projector wall at D 242.57 (notes/LARGE_D_WALL.md "The octo-double wall near D 232–242") and ran into the fold. The exact projector did not stop p_min's fall (P1). |
| #805 (6885084185), #806 (6885485987) | Departure of #603's chain from track C's series, and the err rule | |chain − series| × p_min ≤ 2.2e-37 at 246–253.5, one smooth analytic term (test J). Rule err = max(fits, 4.4e-37/p_min) covers 66 later states out of sample, 95 of 95 rows past 245.64. Not identified: what the weak direction amplifies. P3 re-tests the rule against direct solves: covered, worst 0.649. |
| #787 (6885485478), #807 (6885281441) | λ_g screen failing from D 250.47 | The departures are the same term's curvature: \|δλ_g\| × p_min within 1.77 over 250.47–259.7. The screen past 250.46 compares to the stored prediction (1e-20). |
| #902 (6920377487, 6921150177) | Raise ks at the stored z, no Newton step | g = 1/‖e_Δᵀ J⁻¹‖ rises e^18.5, e^27.7, e^34.8 at D 237.13, 249.01, 253.80, complete by ks 160–200, 43–54% short of the f model (verdict "neither"). At ks 250 g is still 7.1e-16, 7.7e-18, 6.3e-18, against M5's σ_∞ 1.6e-5 at D 253.80: "something other than the horizon order caps it." D 60 control: 0.00. |
| #903 tied order (c102 6939342854, c111 6940968421) | Chains with the order tied to D, and fixed orders 135, 142, 150, 160 | Tied chain ks 240 at D 232: pivots 5e5 to 6e6 times #603's. Orders 150, 160 stall at D 233–234; the Δ-mode collapse there is the cut's (#937, #944, #941). Order 160's weakest pair (harmonic 3, Δ share 1e-4) rises 781 times at ks 200; p_min falls with it. |
| #903 ln 10 bar (c36 6921183278; c158 6965874086, c161 6967642687) | Pre-registered: remaining lift L = ln g(200) − ln g(own) below ln 10 = 2.303 at D 255, else a fixed-order fold test is not a fair test of the cut | **Not met.** L = +21.73 at order 135, D 254.70; +9.61 at order 142, D 250.25 (the substitute, 4.75 short of 255). L is above ln 10 at every base from D 229: order 135 +9.79 to +21.73 (D 229.13 to 254.70), order 142 +3.84 to +9.61, order 160 +2.39 (D 229), +2.92 (D 231). Fixed-order folds are those orders' folds, probably below the problem's. |
| #903 order 142 (6965540882) | Chain at ks 142 from D 225.13 | Reaches D 251.128 (stopped by the coordinator's order). Follows track C to −2.3e-12 to −3.1e-12 where #603 departs by up to 2.7e-8. The departure is the order-130 cut. Fold not read. |
| #903 #841 (6948684523) | Re-planned order-130 chain | D* = 259.90361142 against #603's 259.90330383. The plan moves the fold by 3.1e-4. |
| #1008 (LARGE_D_WALL "The fold belongs to the order-130 system") | Order-135 arclength run; order-293 chain across D* | Arclength run stalled at D 259.575 (gain 3.4e21, predicted \|F\| at its floor). Order 293 crossed D 259.903 to 261.27 in D alone, which continuation cannot do across a fold. |
| #966 (7073244919, 7073300341) | Order-291/293 chain from D 237.7132 | 76 usable states to D 263.5987 (77.7 h). Nearest singularities complex pairs, 258.361 ± 2.269i and 262.081 ± 0.973i, no real fold at 259.9. A real singularity of the order-293 system near 265.078 lies on the path (root test within 1.75%); type unresolved. Paused by Nathan's decision. p_min 2.4e-20 at D 263.6. |
| #1087 (7351145282, 7353223932, 7357107342) | Full solves in form S at D 263, 265.08, 267; held system in form S, D 263.6–265.2 | Δ within −1.15e-22, −1.08e-22, −0.99e-22 of the ladder prediction (bar 4.5e-20 to 5.6e-20). No fold: kfreeze-3 gain 1.1818e9, 1.1698e9, 1.1581e9; σ_Δ 1.06e-6 to 1.09e-6. The form-S held system is smooth through 265.2 (gain within 1.4%). The order-293 chain's form-A offset grows from 1e-9 to 1e-6. So both walls (259.9, 265.08) belong to the chain's formulation. |
| #903 (7357305062) | Coordinator's triage, 2026-12-02 | Chain route closed; Δ from D 250 on comes from direct solves in form S. |

On "#603's exact projector": the projector's rounding made 3 of 4 weak σ at D 242.36 (7.4e-35 against 2.8e-39 to
1.9e-37 with the exact one, #562). Removing it let the chain reach the fold. It did not change p_min's trend (P1).

## 3. Is a direct solve well posed there?

Well posed here means: the Newton matrix is nonsingular at the root, the gain from residual to Δ is bounded, and the
error of Δ is gain × |F|.

| Option | What the data support | Evidence |
|---|---|---|
| Direct solve as the ladder does it (form S, D fixed) | Well posed at D 250 and 263 to 267. **Untested inside 253–260.** | D 250 row (err 2.1e-25) and D 263, 265.08, 267 (err_sum 0.9e-20 to 2.4e-20, final \|F\| 5.5e-59 to 6.4e-58). No form-S solve lies between 250 and 263. |
| Bordered system (a fold) | Not needed for the continuum, as far as stored data go | The only fold in the band is the order-130 system's (P2; order 293 has none, P4; #1008). The ladder fit sees its nearest singularity at e = 1/(D − 2) ≈ −0.055, none on the positive side, and predicted D 263, 265.08, 267 to 1e-22 without them. Bordering is needed only to follow the order-130 branch across its own fold, and #1008 failed at that. |
| Deflation of a known mode | Not needed at kfreeze 3; not used at kfreeze 23 | Form S, kfreeze 3: σ₁, σ₂ ≈ 3.55e-10 (harmonic 3, Δ share 0.03), σ_Δ 1.06e-6, gain 1.18e9 at D 263. At kfreeze 23, σ₁ ≈ 3e-50 (harmonic 23, Δ share 0.000), gain 8.3e37 at D 263; gain × final \|F\| = 8.3e37 × 1.06e-58 = 8.8e-21, the size of err_sum 1.15e-20. The ladder releases harmonics in stages (h5–h11, h13 at M 32, then the M 48 tail) and carries the gain in err_resid. |
| A parameter other than D | No sign of need | Form S's gain moves 1.4% over D 263.6–265.2 (arm M), 2.1% over 263–267 (full solves). |

**What the data do not support.**
- That the band's continuum Δ is smooth between 250 and 263 on a direct solve. The ladder fit predicts it from points
  at D ≥ 250, so the band is an interpolation between the D 250 and 263 solves. The order-293 chain agrees with it to
  1e-9 to 1e-7 across 250–261 (P4), and no form-S solve checks it. That is the pilot.
- The order-293 chain as the reference. Its form-A offset is 1.5e-9 at D 250 and 1e-6 at 262.4–262.8. Rows taken from it
  (if #1097 moves the backbone) would be 1.5 to 4.5 orders above the 4.4e-11 fits term #805 quoted there (discrepancy 5).
- What the weak direction amplifies in the order-130 system. #805 left it open: held values' extrapolation or the
  discretization. This probe set does not settle it either.
- Raw σ and pivots compared across layouts. Form A and form S differ in scale (notes/LARGE_D_WALL.md "Where the weakness
  lives in the layout"). The 8 orders between form A's 1/g at ks 250 (1.6e17 at D 253.80) and form S's gain 1.18e9 at D 263
  are the two systems' own numbers, the same quantity up to norm, at different D. #1087 puts the gap on form A.

## 4. Proposed pilot

**Formulation.** Form S, as `ladder_new.sh` runs it (#1087 recipe: blob 3039e5b9 with `ladder_point2.sh` e0cf5880,
`kstar_stage.sh` v4 c524e441, `kmax_rule.py` v2 ea7e4776; kernel fastmul7 at d40a9c62): Moebius horizon a 8, ks = 1.5n +
20, held jump (harmonics 5–13 at the held fit), downward ks gate (bar 1e-64), release h5–h11 and h13 at M 32, M 48 tail
to kmax 23, k* stage. D fixed, no continuation, no border, no deflation.

**Seeds.** The ladder's own: `I1087-mm5/inputs/D250_h31` (from `I1098-mac-a`; D 250 is the nearest solved D below the
band), with D 300 h31 and D 360 h23. I read #1087's "the guess is degree 2 in 1/n" as a quadratic in 1/(D − 2)
through the direct Δ at D 250, 300, 360 (guess A). Distance of the guesses in Δ from the ladder
prediction (`probes/p5_guess_distance.py`, log `probes/p5_guess_distance.log`):

| D | guess A (250, 300, 360) | guess B (250, 263, 267) | guess C (250, 263, 265.08, 267) |
|---|---|---|---|
| 253 | +1.2e-8 | +5.2e-10 | −9.8e-13 |
| 255 | +1.9e-8 | +5.9e-10 | −9.0e-13 |
| 258 | +2.7e-8 | +4.2e-10 | −4.6e-13 |
| 259.9 | +3.0e-8 | +2.5e-10 | −2.0e-13 |
| 263 (control) | +3.4e-8 | 0 | 0 |

Prediction: the held jump converges from guess A, as D 263's did from +3.4e-8 (#1087), since the band's distances are
smaller. Guess C would start 4 to 5 orders closer in Δ; it needs a change to `ladder_new.sh`, which I did not make. The
distance in state space is not predicted. Mutation: D 300's Δ moved by 1e-6 moves guess A at 259.9 by 4.4e-7, so the
comparison can fail.

**The three D.** Each is the exact D of a stored #603 row, so the direct Δ meets the row's Δ at equal D.

| Pilot D | Row (source state) | Row Δ | Row err | Row p_min | Margin (130) | Ladder Δ_pred (E) at that D | Row − pred | / err |
|---|---|---|---|---|---|---|---|---|
| 255.05502978 | chain_nsr `anm_pin3_D255.0550.npz` | 1.68417496646 | 3.9e-5 | 1.14e-32 | +0.87 | 1.684149660269735643831572 (1.14e-19) | +2.5306e-5 | 0.649 |
| 258.06797468 | chain_nsr `anm_pin3_D258.0680.npz` | 1.68021774622 | 9.5e-3 | 4.63e-35 | −0.63 | 1.683684394432357378403899 (8.50e-20) | −3.4667e-3 | 0.365 |
| 259.89943950 | chain_nsr `anm_pin3_D259.8994.npz` | 1.63446945754 | 1.5 | 2.87e-37 | −1.55 | 1.683406795611066679047779 (7.09e-20) | −4.8937e-2 | 0.033 |

The predictions come from `hp/i1087/predict.py` on the 22 records of `I1098-mac-a/ladder_records`
(`predict/pred_pilot.{log,csv,json}`), run now, before any solve. Their controls fire: tight (E/10) drops T1 coverage to
60–65%; the D 300 shift (+1.1e-18) moves the prediction 2.9e-17 to 4.2e-17 against E 7e-20 to 1.1e-19; exit 0.
D 255.055 has the worst coverage ratio of the band (0.649). D 259.8994 is 0.0039 below the order-130 fold, where the
old system has no solution past 259.9033. Run the hardest first: D 259.8994.

**The bar, written before any run.**

| # | Criterion | Fails when |
|---|---|---|
| B1 | \|Δ_direct − Δ_pred\| ≤ E + err_sum, with E above and err_sum ≤ 2.4e-20 (the largest of #1087's three): 1.4e-19, 1.1e-19, 9.5e-20 | any D exceeds it. A failure is a finding about the fit or the band, reported with the numbers. |
| B2 | final octo-double \|F\| ≤ 1e-48; k* stage rc 0; ks gate (bar 1e-64) passes; err_xcheck_M ≤ err_sum | any |
| B3 | `hp/i1087/sv.py` at kfreeze 3 on the final state: gain G within ±25% of 1.1818e9·exp(0.00506 (263 − D)); σ₁, σ₂ within ±25% of 3.548e-10·exp(−0.00647 (263 − D)); σ_Δ (Δ share above 0.9) within [0.5, 2] × 1.07e-6. Slopes from #1087's three points, extrapolated 3 to 8 in D. | any. If sv.py at the D 250 state (step 0) disagrees with the extrapolation by more than 25%, replace it with the log-linear interpolation between D 250 and D 263 and post that before the pilot runs. |
| B4 | No fold: `held_control.py foldfit` (its planted test first: D* 259.9033 recovered to 1e-3, follows D* moved) on σ_Δ² and gain⁻² at D 250, the three pilot D and D 263 puts D* more than 0.2 from 259.9033 | a D* within 0.01 of 259.9033, or Newton fails at D 259.8994 |
| B5 (corollary, reported) | \|Δ_row − Δ_direct\| ≤ err_row at the three D; predicted ratios 0.649, 0.365, 0.033 | a ratio above 1 |
| Stop | A step that cuts max\|F\| by less than 10× ends the run at its floor (AGENTS.md). If D 259.8994's held jump does not reach 1e-48, stop and report before the other two. | |

**Controls that must fail** (`probes/p6_bar_dryrun.py`, log `probes/p6_bar_dryrun.log`, run now):

| Stand-in for the direct Δ | \|dev\| / bar (B1) | Verdict |
|---|---|---|
| order-130 row at D 255.055, 258.068, 259.8994 | 1.8e14, 3.2e16, 5.2e17 | BAD |
| order-293 state nearest each (D 255.80, 258.20, 260.25) | 5.3e10, 5.8e11, 1.6e12 | BAD |
| the prediction + 1e-18 (the #1087 shift control) | 7.3, 9.2, 11 | BAD |
| the prediction itself | 0 | ok |

The order-293 and order-130 stand-ins sit at nearby D (not equal), so their numbers test the bar's reach, not Δ. Also:
`hp/i1087/verdict.py`'s six mutations on the new folder (each must report BAD), and B5's K-halved mutation, which must
fail at D 255.055 (ratio 0.649 × 2 = 1.30).
I found no stored control that reproduces the order-130 departure inside form S.

**Cost on a fleet machine.** `hp/data/ladder_seconds.csv`: D 250 took 4598 s (jump 18, h13 2892, tail 1689). #1087's
`run.log`s on mm5, beside D 50000's far point:

| D | threads | start to end | thread-hours |
|---|---|---|---|
| 263 | 2 | 15:32:44 to 19:20:45 (3 h 48 m) | 7.6 |
| 265.08 | 3 | 15:32:29 to 18:14:21 (2 h 42 m) | 8.1 |
| 267 | 2 | 15:32:45 to 19:16:43 (3 h 44 m) | 7.5 |

Three pilot points: about 23 thread-hours, 3 to 4 h wall at 3 threads each (9 threads) on mm5 (where #1087 ran) or any machine with the fastmul7 build, plus sv.py reads
(about 45 min per point at kfreeze 3 and 23, from #1087's timeline; not measured). It needs the fastmul7 build; not
built here. Raw output to `I1177-<machine>/` per AGENTS.md.

## 5. Not done, and why

- No solve and no hp build, by instruction. B3's D 250 baseline needs `sv.py` on the D 250 state, which needs the kernel.
- I did not read `pivot_range`'s definition (crate not on this machine).
- Whether K's amplitude is the held values' extrapolation or the discretization: needs fixed-D Newton (#805 task 3).
- The type of the real singularity at D 265.078 (#966): not this task.
- No graph. The tables carry the numbers.
- P3's reference is a polynomial through the ladder's predictions at 57 states, not a direct solve at the band's D.

## 6. Discrepancies and my own mistakes

1. **Row counts.** #1177 and this task's text give 127 + 26 rows "in D 253–260". The CSV has 138 chain_fit rows in the band
   (112 + 26), and the 127 weak-pivot rows start at D 246.26 (section 0).
2. **"p_min falls as about e^(−1.44D)"** (#805, LARGE_D_WALL). Over 246–253.5 I get −1.41, as quoted. It is −1.24 at
   240–246, −1.64 at 252–258 and steeper in the fold's window (P1). `hp/data/chain_pivots.csv` ends at D 237.76 and has
   no band row; the band's p_min exists only in `anm_run.jsonl` and the exporter reads it there.
3. **The envelope's margin.** Against the ladder, max \|dev\| × p_min is 2.87e-37, 1.3 times #805's 2.2e-37 (against
   track C). Coverage holds (worst 0.649), with a factor of 1.53 in K instead of 2.
4. **The err at D 259.9 is a poor number.** The row (Δ 1.6345, err 1.5) carries the truncated system's Δ. The continuum's
   Δ there is 1.6834, and track C's series row at D 260.0 reads 1.68339 ± 1e-10. The err covers the departure but the row
   is not the solution's value.
5. **If #1097 moves the backbone** to the ks chains, band rows would come from form A at order 293, 1.5e-9 to 1e-6 from
   the ladder prediction (P4). Whether the exporter would quote an err that large is not checked here (`update_delta.py`
   needs the raw clone). #1097 says the rebuild has no weak-pivot rows.
6. **Ladder records.** #1087 used 21 records; `I1098-mac-a/ladder_records` now has 22 directories. The D 263 prediction
   reproduces to 22 digits, E is 5.2e-20 against the posted 4.4e-20.
7. **`predict.py` at fewer seeds.** With `--seeds=20` the "tight" control did not fire and the script exited 1 (n = 10
   validation seeds). At the default 40 it fires and exits 0. The pilot's predictions use 40.
8. **`pred_i603.csv` and `pred_ks3b.csv`** round D to 1e-7, which limits an interpolant built from them to 1.5e-11.
   `chain_vs_ladder.csv` has D in full; P3 uses it.
9. **My mistakes, all fixed before the numbers above.** (a) P2's first D* scan began at 259.904, above the fold, and
   returned its own grid edge. (b) P3's first interpolant used the rounded-D files (item 8). (c) P4's first output
   annotated each D with 0.035√(D* − D), which is meaningless away from D*; the column is gone.

## 7. What each error bar is

| Quantity | Kind |
|---|---|
| p_min, p_max, margin | one stored record each; no error bar |
| slopes in P1 | least-squares fits; spread = largest residual in ln (p_min's scatter about the line) |
| α̂, rms in P2 | least-squares fit, with a planted-truth spread (200 seeds); an estimator, not a bound |
| D* = 259.90330383 | #829's spread over bases and approximants (estimator); the free-D* scan 259.9025 is a fit-choice spread |
| ladder Δ_pred ± E | estimator, from the candidate fits' spread, F_t = 1 from planted truths; not a bound |
| interpolant LOO 9.8e-14 | cross-validation estimate |
| row err ("weak pivot") | an envelope of the departure from track C, calibrated on 246–253.4 and tested out of sample; an estimate (#806) |
| row err ("fits extrapolated") | log-linear extrapolation of the d6/d10 fit spread; an estimate |
| kfreeze-3 gains and σ in the bar | single runs from #1087, three points, extrapolated; no error bar |
| cost | wall times from `run.log`; sv.py's 45 min is an estimate from a timeline |

## 8. Commands (from `~/out1177`, `RAW=~/out1177/raw`)

```
~/venv/bin/python -I probes/p0_band_counts.py ~/w1177/hp/data/delta_all.csv probes/p1_pmin.csv
~/venv/bin/python -I probes/p1_pmin.py $RAW
~/venv/bin/python -I probes/p2_fold_pivot.py probes/p1_pmin.csv [--mutate]
~/venv/bin/python -I probes/p3_err_vs_ladder.py $RAW ~/w1177/hp/data/delta_all.csv probes/p1_pmin.csv
~/venv/bin/python -I probes/p4_margin_and_293.py probes/p1_pmin.csv $RAW/I1087-mac/chain/chain_vs_ladder.csv
~/venv/bin/python -I probes/p5_guess_distance.py ~/w1177/hp/data/delta_all.csv $RAW/I1087-mac/chain/chain_vs_ladder.csv
cd ~/w1177/hp && ~/venv/bin/python -I i1087/predict.py $RAW/I1098-mac-a/ladder_records \
    --targets=255.05502977642467,258.06797467813294,259.89943950473935 --seeds=40 --out=$HOME/out1177/predict/pred_pilot
~/venv/bin/python -I probes/p6_bar_dryrun.py ~/w1177/hp/data/delta_all.csv $RAW/I1087-mac/chain/chain_vs_ladder.csv \
    probes/p3_band_vs_ladder.csv predict/pred_pilot.csv
```

`~/venv/bin/python -I probes/p7_series_row_260.py ~/w1177/hp/data/delta_all.csv $RAW/I1087-mac/chain/chain_vs_ladder.csv`
reproduces P7 (log `probes/p7_series_row_260.log`). Files I used from the raw repository: `I603-win2/*/anm_run.jsonl`, `I1087-mac/chain/*`,
`I1087-mac/predict/*`, `I1087-mm5/{delta_direct,sv}.csv`, `I1087-mm5/D*/run.log`, `I1088-dh370/weak_sv/*.log`,
`I1098-mac-a/ladder_records/*/direct_s.jsonl`, `I902-mac/README.md`; `hp/data/{delta_all,ladder_seconds}.csv` from the
worktree.
