# Pass rules, written before any fit, test or planted run touched the real tables

Written 2026-12-05 15:05 UTC (file creation 15:05:50 by `stat`; the clock, not a guess), after the tables `results/g_table.csv` and `results/delta_table.csv` were built
(`scripts/build_tables.py`) and before `scripts/fitlib.py` existed. The planted runs and the real-data runs both come after this
file. If a rule below fails on a control, the report says so; no threshold is moved after the planted runs without a dated
second round written here.

## Data (fixed)

- **g(D)** = min over x (or ξ) and θ of c − x, the continuum minimum: c is interpolated between the θ grid points by zero-padded
  trigonometric interpolation and the minimum refined by a parabola in x (ξ) through three samples. Above the closing the x
  equations of `hp/src/model.rs` are marched in float64 from the stored node states (`scripts/march_g.py`); below, the valley
  segment of each converged tilted state is marched in ξ with x = ξ + h(θ)β(ξ) (`scripts/tilt_g.py`), c − x taken at the true x
  of each θ. Same definition on both charts. The runners' `gap_min` is the grid minimum on hp's plan, which is higher than this by
  0 to 4×10⁻⁷ (θ grid); it is listed, not used.
- **σ_g** = max(|g(M_hi) − g(M_lo)|, |g(A 1.45×10⁻³) − g(A 2.5×10⁻³)|, 3×10⁻¹⁰): a resolution change and a chart change, not a bound.
  The four rows 3.04335–3.044375 are hp's own stored stepper records (the states are not in the raw repository); σ = 10⁻⁹ there.
- **Δ(D)** above: the best rows of `hp/data/delta_dd_lowD.csv` (Δ_hi + Δ_lo), D ≤ 3.7 (rows 3.72–3.8 have no `change_from_lower_M`
  and are not used). Below: the tilted-chart rows of `delta_table.csv`. Three error models, each a stated kind:
  - **R** (resolution): σ = max(|change_from_lower_M|, 10⁻¹⁰); tilted rows: max(|Δ(M384) − Δ(M320)|, 10⁻¹⁰) where both M exist, else 10⁻¹⁰.
    10⁻¹⁰ is the M 320 vs M 384 change measured at D 3.0430 and 3.0425 (1.04×10⁻¹⁰, 1.16×10⁻¹⁰) and above the closing; below 3.04 the
    resolution change is not measured, and R assumes it stays there.
  - **C** (calibrated): R, and for tilted rows also 0.01 × |Δ − Δ_series|. The series' tail estimate equals |Δ − Δ_series| to 1 % at
    3.038, 3.036, 3.033, 3.031 (ratios 0.99–1.01, runner reports), so the solver's own error is taken as at most 1 % of it. An inference.
  - **S** (series difference, conservative): R, and for tilted rows |Δ − Δ_series| in full. It is the series' truncation, not a solver error.
  C is the primary; the verdicts must agree under R, C and S to stand.
- Fits use `la.lstsq` (multidouble double-double, rounded once to float64; `solver/proof/la.py`) for every quoted real-data number. The bulk
  planted runs use float64 QR on column-scaled designs, refuse a design with cond > 10⁹, and are spot-checked against `la.lstsq`
  on 20 realizations (the maximum relative difference of the fitted curve at the data is reported).

## Part 1 (#1200): smooth or kinked

u = D − D_c, D_c free (the root of g), searched in [3.0425, 3.0436]. v = u/0.06 inside the design for conditioning.

Families (weighted least squares, weights 1/σ_i):

| name | model for g | model for Δ (D_c fixed at the step-4 value) |
|---|---|---|
| S_k | Σ_{j=1..k} a_j u^j, k = 1..6 | Σ_{j=0..k} a_j u^j, k = 1..9 |
| K32_k | S_k + b \|u\|^{3/2} | same |
| KL_k | S_k + b u ln\|u\| | same |
| KJ_k | S_k + b u·1[u < 0] (a jump b in the slope) | same |

LOO score = mean over rows of ((y_i − ŷ_{−i}(D_i))/σ_i)², each row left out with every parameter refit (D_c too). Planted bulk runs use the
hat-matrix LOO with D_c fixed at the full-data optimum; the two are compared on the real data and on 20 realizations.

- **Kink size** s = the kink term's value at |u| = 0.01 (units of g or Δ). For the three types, |u|^{3/2}: b = 10³ s; u ln|u|: b = −21.7 s; jump: b = 100 s in slope.
- **Detection of type t** (a window, an error model): (R1) min_k LOO(K_t,k) ≤ 0.5 × min_k LOO(S_k), and (R2) |b̂| ≥ 5 σ_b, σ_b from the
  weighted normal matrix at the fitted D_c with the σ_i as given (not rescaled).
- **Planted truths:** the LOO-best smooth fit of the real data, plus each kink type at s ∈ {10⁻⁹, 3×10⁻⁹, 10⁻⁸, 3×10⁻⁸, 10⁻⁷, 3×10⁻⁷, 10⁻⁶} for g and
  s ∈ {10⁻¹⁰, 3×10⁻¹⁰, 10⁻⁹, 3×10⁻⁹, 10⁻⁸, 10⁻⁷, 10⁻⁶} for Δ, noise N(0, σ_i²) on the real D grid. 200 smooth realizations and 60 per kink size.
- **Bars (each can fail):** false positive rate on smooth plants ≤ 5 % for each type; power ≥ 80 % at the smallest size reported as detected;
  *s\** (the smallest tested size with power ≥ 80 % and the false-positive bar met) is the smallest kink the test detects. Positive control on
  real data: the data plus a planted kink of 20 s\* must be detected (`--mutate inject`). Negative control on real data: replace g by |g| (a slope jump of
  ≈ 0.12, `--mutate abs`) and the jump family must be detected and the smooth family rejected (LOO ratio below 0.5).
- **Verdict on real data (g, then Δ):** "smooth preferred" if no type is detected in the primary window (D ≤ 3.1 for g, all rows D ≤ 3.1 for Δ)
  and the best smooth LOO is within a factor 2 of the best kink-family LOO. If a type is detected the verdict is "kink flagged", reported with its b̂,
  and not moved. "Largest kink the data exclude": for each type and sign, the smallest |s| whose refit with b fixed raises χ² by 9 over the free fit
  (3σ), with χ² scaled by χ²_min/(n − p) when that exceeds 1 (then it is a scaled, not a noise-only, limit). Windows D_max ∈ {3.075, 3.1, 3.125}
  for g, {3.075, 3.1} for Δ, are sensitivity checks; the primary decides.
- **D_c (step 4):** the central value is the D_c of the LOO-best smooth family in the primary window. The "spread over fit choices" is the minimum and maximum
  of D_c over every (family, k, window) whose LOO is within a factor 2 of the best smooth LOO. The estimator error is the standard deviation of D_c over 200
  refits of planted smooth realizations. Compared with #926's 3.043120 (3.043108–3.043122).

## Part 2 (#1201): the law of Δ as ε = D − 3 → 0

Rows: `delta_table.csv` with ε ≤ ε_max, ε_max ∈ {0.05, 0.1, 0.2, 0.4, 0.7}; the 0.05 window has the 12 rows ε 0.031–0.050 (tilted and above). Error models R, C, S.
Families (weighted least squares, LOO as above, all parameters refit):

| name | model | free parameters |
|---|---|---|
| F_K (i) | Σ_{k=0..K} b_k ε^{k/2}, K = 2..8 | b_k |
| P_K (ii) | ε^p Σ_{k=0..K} a_k ε^k, K = 0..6 | p ∈ (0.02, 1.5), a_k |
| Q_K (iii) | Δ₀ + ε^q Σ_{k=0..K} a_k ε^k, K = 0..5 | Δ₀, q ∈ (0.05, 1.5), a_k |
| L_{K,j} (iv) | F_K + c ε^{j/2} ln ε, j = 1..4 | b_k, c |

Only families with at most n − 2 parameters in a window are fitted. A family's score is the minimum over K (and j) of its LOO. "Finite limit" = best of F, Q, L; "power law" = P.

- **Family verdict per (window, error model):** "finite limit" if score(finite) ≤ 0.5 score(P); "power law" if score(P) ≤ 0.5 score(finite); else "undecided".
- **Planted identification:** for each window and each truth family T ∈ {F, P, Q}: realizations (100) drawn from the real-data LOO-best fit of T in that window
  with noise σ (model C) on the real ε grid; the whole selection is run; the rate at which the family verdict equals T's class (finite limit for F and Q, power
  law for P). "Undecided" and a wrong class count as failures. **Bar: ≥ 90 % for each T in a window for that window's verdict to count as identified.** The
  confusion table is reported.
- **Real-data verdict:** "finite limit" or "power law" only if, over the 5 windows × 3 error models, the same class is the family verdict in at least 2/3
  of the cells *and* the planted identification rate of that class is ≥ 90 % in those windows; otherwise "undecided".
- **Decisive ε for one extra converged point (error 10⁻⁶):** for each window and error model, the real-data best (i) = F and (ii) = P fits give d(ε) = |Δ_F(ε) − Δ_P(ε)|.
  ε* = the largest ε below the smallest ε in the data (0.031) with d(ε) ≥ 10 × 10⁻⁶; if d ≥ 10⁻⁵ already at 0.031 it is reported as "decided at the data's edge". The
  next D that would decide is 3 + ε*. Spread over windows and error models is a spread over fit choices. Planted check: with truth F (resp. P), refit both on 100
  noise draws and add the point y = Δ_T(ε) + N(0, 10⁻¹²); the fraction of draws with (|y − Δ_wrong| − |y − Δ_right|)/10⁻⁶ ≥ 10 is reported at ε*; a fraction
  below 80 % is reported as a failure of the 10-sigma claim.
- **Predictions** at D 3.02, 3.01, 3: each family's best fit per window, with the planted-refit standard deviation (estimator error, parametric bootstrap from that fit) and the
  spread over windows and error models (fit choices). The pure power law A ε^p of Ecker et al. (A = 3.878, p = 0.15) is listed for reference.
- **Controls:** (a) planted truths above; (b) `--mutate swap`: swap the Δ values of two rows (3.0475 and 3.062) before fitting: the LOO of every family must rise by a factor ≥ 10;
  (c) `--mutate noerr`: all σ_i set equal to 10⁻⁶: the verdict must become "undecided" (the data lose their power).

## Amendment 1 (2026-12-05 15:08 UTC, `stat` mtime 15:08:24; before any kink statistic was computed on the real tables)

Reason. D = 3 is singular for g and Δ, 0.0431 below D_c, so a polynomial in u = D − D_c cannot converge past |u| = 0.043. A timing run on the real g
table showed the smooth LOO of S_k in u is 10⁷ (σ units) at D_max = 3.1 and 3×10⁶–2×10⁵ at 3.075–3.0625: misfit, not noise, and only the window D ≤ 3.045 (16 rows,
k = 6, LOO 9.4) reaches the noise level. A kink test on a misfit-limited window would let the kink term absorb the misfit. A smooth-only scan (no kink term,
no kink statistic) in the variable w = √(D − 3) − √(D_c − 3), which is analytic in D at D_c, gave LOO 0.6–2 at k = 4–5 for D_max = 3.05, 3.0625, 3.075
and 0.6 at k = 8 for 3.125 (44 at 3.1, k = 7).

Changes (all before the kink statistics):
1. The smooth part of every family is a polynomial in w, v = w/0.1 (g: powers 1..k; Δ: 0..k). The kink terms stay functions of u = D − D_c, as written above, so
   they are non-analytic at D_c in D whatever the variable of the smooth part. The u-polynomial is kept as a reported misfit table, not a test.
2. k_max = 10 for g, 12 for Δ (with n − p ≥ 3 and the cond ≤ 10⁹ guard).
3. Windows for g: D_max ∈ {3.05, 3.0625, 3.075, 3.1, 3.125}. A window is *resolved* if the best smooth hat-LOO there is ≤ 10 (noise level, σ units). The kink verdict
   is "smooth preferred" iff no kink type is detected in any resolved window; the planted bars (false positive ≤ 5 %, power ≥ 80 %) are checked in each resolved window.
   A window that is not resolved is reported and does not enter the verdict. For Δ: D_max ∈ {3.05, 3.0625, 3.075, 3.1, 3.125}, same rule, error model C primary.
4. The "largest kink the data exclude" is taken in the widest resolved window and the smallest resolved window.

## Amendment 2 (2026-12-05 15:27:39 UTC; after the planted g runs of windows 3.05, 3.0625, 3.075, before the real-data kink statistics of windows ≥ 3.0625 were read)

Reason. The planted smooth realizations of window D ≤ 3.0625 (base k = 6, 20 rows) give a false-positive rate of 7.0 % for |u|^{3/2} and 5.7 % for the slope jump at
(R1 ratio ≤ 0.5, R2 |z| ≥ 5): above the 5 % bar. The z of a kink term fitted at a smaller smooth degree than the plant's absorbs the missing smooth term, so |z| is not N(0, 1) under the null;
the planted smooth runs give its empirical null. At |z| ≥ 6 the same realizations give 3.0 %, 0.0 %, 3.0 % (windows 3.0625) and ≤ 0.3 % elsewhere; no smooth realization of
900 (three windows, three types) had ratio ≤ 0.5 with |z| ≥ 8.
Change. R2 becomes |z| ≥ 6 for the g and Δ kink tests, in every window; R1 (ratio ≤ 0.5) is unchanged. The pre-registered |z| ≥ 5 results are listed beside the amended ones. If the planted runs of
windows 3.1 and 3.125 then exceed 5 % at |z| ≥ 6, R2 becomes the smallest integer z that meets the bar in all five windows, and that is the last change. The detection rates, s* and the real-data
verdicts under the amended rule are recomputed from the stored per-realization ratio and z (nothing is rerun). The real-data fits of windows 3.0625–3.125 were running when this was written; their ratios and z
were not read before this amendment (only the first 80 characters of their log, which print the window, k, LOO and D_c).

## Amendment 3 (2026-12-05 15:39:57 UTC; additive, before the runs below were read)

Reason. The planted extra-point check of Part 2 at ε* (pairwise prediction difference ≥ 10⁻⁵) refits the families on noisy realizations with the K of lowest LOO; that K is not the
plant's K, and the refit's prediction is biased: in window 0.05 the mean refit of an F plant is 1.9×10⁻⁵ low at D 3.02 and 0.029 low at D 3 (`results/p2/extra_0.05_C.json`). The pairwise
difference of the two real-data fits therefore overstates what a point can decide. Added, not replacing: the decisive ε is also given by the planted *identification* with the extra point included.
For ε_x ∈ {0.025, 0.02, 0.015, 0.01, 0.005, 0.002}, plants F, P, Q from the real best fits of window ε_max (0.05 and 0.1), the data plus one point at ε_x (σ = 10⁻⁶, value truth + N(0, 10⁻¹²)),
the whole selection run, 100 realizations (`part2.py withpoint`). The decisive ε_x of a window is the largest ε_x with identification ≥ 90 % for all three truths; if none, "no ε_x in the grid decides it".

## Amendment 4 (2026-12-05 15:50:36 UTC; additive; the fixed-p runs below had not been run, the p-profile of the real data had)

Reason. In the real data the family P (p free in (0.02, 1.2)) puts p at its lower bound in the windows ε_max ≤ 0.2 (`results/p2/real_C.json`), so the planted "P truth" of the rule above is a curve
with p = 0.022, which is a finite limit in every practical sense, and its 24 % identification in window 0.05 says that such a P cannot be told from F there. It does not say whether the proposed
law (p ≈ 0.15, Δ → 0) would be identified. Added: (a) the profile of the real fit over fixed p (χ² and LOO of ε^p (a₀ + … + a_K ε^K), best K, `p2_pprofile.py`), with the published curve 3.878 ε^0.15 against the rows;
(b) planted identification with the plant P at fixed p = 0.1 and p = 0.15 (the coefficients and K fitted to the real rows of the window at that p), same noise, same selection, 100 realizations (`part2.py plantedP`).
They are reported next to the rule's identification table; they do not replace it, and the verdict word follows the rule's text.
