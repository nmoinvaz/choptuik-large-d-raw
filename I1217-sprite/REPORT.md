# #1217: what makes the tilted chart's centre unknowns nearly singular below D 3.031

Sprite (Sonnet 5.5) for t5. Date 2026-12-05. Nothing committed, pushed or posted. Code changes in `~/w1217`: none.
Scripts and outputs: `~/out1217/`. Raw-data clone (blobless, sparse): `~/raw1217`, at `d3d3f396` (origin/main at 17:04 UTC).

(Verdicts and results are filled in below the rules, after the runs. This top part is written first.)

## 0. What I had read before writing the rules

Read before any computation on the stored states, so the rules below are not blind to it:

- #1217, #1153 (38 comments), #1209 (result comment), #1201 (comments); `notes/LOW_D_CONTINUE.md` headings; `hp/src/model.rs` header
  (unknown layout); `solver/dss.py` `centre_series`; `I1153-dh610/pilot/README.md` (the 3.030 diagnostics section), `diag/diag030_*.{log,json}`;
  `I1209-dh170/result.md` and `scripts/lib1209.py`; `I1078-dh370/README.md` (the x-chart Jacobian pivots at D 3.0444 and 3.15);
  `I1153-mac/probes/p2_tilt_segment.py` (an independent, scipy-based tilted march); `pilot.py` (`tilt_chart`, `beta`).
- The 8 smallest singular values of dh610's first Jacobian at the D 3.0300 fail state, M 320, are stored, with each one's section masses
  (centre 1.0, node 6 and node 5 below 5e-5) and Delta component. **The singular vectors themselves are not stored** (`singular[i]` in
  `diag030_D3.0300_M320.json` has sigma, sigma_8_iters, delta_component, top_sections only; `_F.npz` hold the residual F, not vectors).
- The 2.78e-8 at D 3.031 quoted in #1217 is not in any file I can reach: `pilot/README.md` lists `diag031c_*` and
  `i1153diag031c.{out,rc}` but the raw repo at `d3d3f396` has no such file (`git ls-tree -r origin/main | grep 031c` is empty). The 3.030 list
  has 2.73e-8 and 2.74e-8 as its 7th and 8th values. I do not use a 3.031 sigma anywhere.
- Hp's stored states carry `kc` 100 (centre series order), `ks` 250, `kt` 36 (`meta`), `A` 2.5e-3 or 1.45e-3, `kappa` 5.5 and the valley index `iv`.
- Unknown layout (`hp/src/model.rs` header; `lib1209.py`): `z = [p1 (M), c0 (M), 21 nodes x (p, m, a, c) (4M), m_h, a_h, Delta]`, M values on the
  half grid theta_j = pi j / M; p, m odd and a, c even under theta -> theta + pi are the extension rule, so a vector in these unknowns cannot
  contain a symmetry-excluded harmonic.

## 1. Pass rules, written before the runs they govern

Notation: x0 = 1.57e-4 (node 0), N = 2M full-grid points, theta_j = pi j / M, harmonic index k in units of omega (period Delta).
"Error bar" kinds are named wherever a number is quoted.

### E0. Planted checks of the reading code (first, before any real state)

- **P-harm** (the Fourier reader for a vector in the centre unknowns). Plant p1 = cos 3t + 0.5 sin 7t, c0 = 0.3 + 0.25 cos 2t + 0.1 sin 4t on the
  half grid. Pass: the reader returns exactly these (field, k, cos/sin, weight), every other entry below 1e-12, weights to 1e-12.
  Mutation controls that must FAIL the plant: `k = j` (treating the half grid as a full period) and swapped parity (p1 read as even).
- **P-layout** (series layout / reader of the stored state). On every stored state the centre series of the stored (p1, c0, Delta) at x0 must
  equal node 0's four fields (p, m, a, c) to 1e-12 absolute. Control that must FAIL: the series run with Delta x 1.001.
- **P-trans** (known-answer test of the tangent marcher, E4). The time-translation tangent is exact: Phi_b (d_theta bg_b) = d_theta bg_(b+1). Pass:
  agreement to 1e-7 relative to max|d_theta bg_(b+1)| on every segment tried. Controls that must FAIL: the p equation's `-c p/x` term dropped;
  the chart term omega x_theta dropped (valley segment); the tangent's `delta c` term in the p equation dropped.
- **P-chart** (chart independence). On the valley segment at one state, the end state and the tangent map are the same (1e-7 relative) for tilt
  parameters (A, kappa) = (1.45e-3, 5.5), (2.5e-3, 5.5), (2.5e-3, 3.0). The map between the x = 0.01 and x = 0.02 slices does not depend on the
  tilt, so a dependence is a defect of the marcher or a property of the chart. Control that must FAIL: the unrelated chart term dropped.
- **P-node** (reproduction of stored data). The background marched from node b to b+1 reproduces the stored node b+1 to 1e-6 relative to the node's
  largest value per field, for b = 0..19 at D 3.0425 and 3.031 (hp's own probe 2 gets 4.8e-7 at M 320 on the valley segment from a different
  integration of the same equations, so 1e-6 is the bar there).

If any of P-trans, P-chart or P-node fails, E4 is not reported as a result (only as a failed tool).

### E1. Hypothesis 1: the centre series' truncation or radius

Computed from the stored states, M 320 at D 3.0425, 3.040, 3.03875, 3.035, 3.0325, 3.031, the D 3.0300 fail state, and M 384 at D 3.0425, 3.038,
3.036, 3.033, the D 3.0300 fail state. Quantities: the term sizes T_k = max over the four fields of sup_theta |coefficient_k| x0^k, for the series
in dss.py's recursion (f64, orders up to K_max where it stays finite); the tail q = max over fields of sup|S_(K+8) - S_K| at x0; the ratio T_(k+8)/T_k.

- **Ruled out** if on every state: P-layout holds (1e-12), q (K = 24) is below 1e-12, T_(k+8)/T_k < 0.1 for k near K, AND q grows by less than 3x
  between D 3.0425 and the lowest state (the sigma_min of the Jacobian falls by far more than that: 1.4e-9 at 3.030 against about 1e-4, the x-chart pivots of I1078).
- **Supported** if q (K = 24) at the lowest D is at least 1e-9 (the sigma scale) and q grows by at least 10x from D 3.0325 to D 3.030 or 3.031.
- Otherwise "inconclusive" with the numbers. hp's own kc is 100, so for the real kernel the tail past order 100 is bounded by the ratio
  T_(k+8)/T_k extrapolated; I state what that bound assumes.

### E2. Hypothesis 2: a symmetry-excluded harmonic in the pair

- "Not testable with the stored data" if the singular vectors are not stored (they are not; see section 0). The structural statement (a vector in the
  half-grid unknowns cannot contain an excluded harmonic) is a property of the layout, shown by P-harm, and I mark H2 "ruled out by construction of
  the unknown layout" only for the statement as worded, and keep "not testable" for the pair's actual harmonic content.
- A partial test from my own computation (E4): for the best-attenuated centre perturbations I read their Fourier content with the reader of P-harm
  and report which k carry them. This is my vector, not dh610's.

### E3. Hypothesis 3: the tilt h(theta) near the centre

- The tilt acts only on the segment x in (0.01, 0.02): x = xi + h beta(xi), beta = 16 s^2 (1-s)^2, zero with its slope at both nodes. So "near the
  centre" is a misreading of the chart; I tabulate h's harmonics (even k only; weights I_j(kappa) / I_0(kappa)) at the two A used.
- Test: P-chart. If the tangent map across the valley is the same for the three (A, kappa) to 1e-7, the propagation the near-null pairs depend on is
  chart-independent: **H3 ruled out** for this mechanism. If it moves by more than 1e-3 relative, **H3 supported** (the near-null directions depend on
  the chart parameters). In between: inconclusive.
- The pair's weight against the tilt's harmonics at the two D cannot be compared directly (no vectors at 3.031); I say so.

### E4. Hypothesis 4: the attenuation of the centre-regular tangent family

Bound (rigorous given the marcher): J v = (0, ..., 0, -v_20) for v = (v_c, v_0 = B0 v_c, v_b = Phi_b v_(b-1) for b = 1..20, horizon data 0, Delta 0), so
sigma_min(J) <= ||G_20 v_c|| / ||v_c|| for every centre vector v_c, where G_20 = Phi_20 ... Phi_1 B0 and node 20 is x = 0.975. The phase row is
a w . p1 = 0 constraint; the translation direction (v_c = d_theta of the centre data) is not attenuated, so it does not bind.
Compute, for the low-harmonic centre subspace (p1: odd k <= 23, c0: even k <= 24; cos and sin), the singular values of G_b for b = 0..20 and
the per-segment attenuation, at each state.

- **Supported** (the near-null pairs are the attenuation of the centre-regular family) if at the D 3.0300 fail state the smallest singular value of G_20 on the
  subspace is within a factor 100 of 1.39e-9 or below it (so the bound is at least as small as dh610's sigma_min), AND the smallest singular values of G_20
  rise toward 1e-4-ish at D 3.0425 (falling by at least 1e3 as D falls from 3.0425 to 3.030).
- **Ruled out** if at the fail state sigma_min(G_20) on the subspace is above 1e-6 (the attenuation cannot produce the pairs: the cause is elsewhere,
  for example the horizon side).
- In between: reported with numbers, no verdict. The cumulative singular values by segment locate where the attenuation happens.
- Error bar kinds: (a) the marcher's integration error (rtol) and (b) the f64 floor of the tangent columns, 1e-15 relative to the largest column entry;
  singular values below about 1e-13 are not resolved by this method and are reported as "below the floor".

### Amendments (each written before the runs it governs; the real tangent chain and the valley had not been run)

- **Amendment 1 (P-trans bar), after the x-chart segments 0..5 of D 3.0425 gave a translation mismatch of 2.4e-5 to 5.8e-5 (M 320) with the
  background end states reproduced to 5.5e-14:** the 1e-7 bar is not reachable at hp's resolution, because the stored states are solutions of a
  pseudo-spectral discretization whose tangent is exactly translation-invariant only up to aliasing. New P-trans rule: (i) mismatch below 1e-3;
  (ii) the mismatch falls by at least 2x from M 320 to M 384 at D 3.0425 on each of segments 0..5 (a resolution-limited, not a marcher, error);
  (iii) the mutants `dropcp` (the `-c p / x` term dropped) and `dropdc` (the tangent's delta-c term in the p equation dropped) exceed 100x the baseline
  mismatch. Observed afterwards: mismatches M 320 -> M 384: 3.3e-5 -> 1.5e-5, 4.0e-5 -> 8.8e-6, 3.1e-5 -> 1.0e-5, 5.8e-5 -> 2.1e-6, 2.5e-5 -> 4.7e-6,
  2.4e-5 -> 4.3e-6 (falls 2.2x, 4.5x, 3.1x, 28x, 5.3x, 5.6x); mutants 5.9e-2 and 3.4e-2 on segment 3 (more than 1000x and 600x the baseline 5.8e-5).
  (`check_march_*.json`, `check_march.py`.)
- **Amendment 2 (P-chart bar):** the end states and the tangent images for the three tilt settings must agree to 1e-6 relative to the largest value
  of each field (the resolution-limit scale above, not 1e-7).

## 2. Results

(to be filled)

- **P-chart as pre-registered (Amendment 2) result, D 3.0425 M 320, valley segment, N' = 640 (`check_march.py`, `valley_3.0425_*.log`, `cm_*_s6_*.npz`):**
  the background end state agrees with the stored node 7 to 4.6e-14 (the state's own A 1.45e-3), 8.8e-9 .. 3.9e-8 (A 2.5e-3, kappa 5.5) and
  1.7e-8 .. 6.8e-8 (A 2.5e-3, kappa 3.0): the end states of the three charts agree with each other to at most 6.8e-8 (< 1e-6, **pass**). The
  translation tangent's image differs between charts by 2.0e-6, 2.6e-6 and 4.4e-6 (relative to its largest entry), **above the 1e-6 bar: the
  pre-registered P-chart bar is missed on the tangent image**. The translation vector's mismatch against the exact d_theta(node 7) is 2.1e-6 (own
  chart), 2.6e-6, 4.5e-6, the same size: it is the discretization's aliasing floor, not a gap between charts beyond it.
- **Amendment 3 (written after that, before the chain runs):** the tangent maps used in E4 are made in the state's own chart (A, kappa, iv from
  `meta`), which is hp's own discretization (the background reproduces hp's node 7 to 4.6e-14 there), so E4's singular values are those of hp's
  discretized blocks to the marcher's integration error. The chart-dependence question (H3) is answered by repeating the E4 chain at another
  (A, kappa) on one state and reporting how the singular values move; singular values below about 1e-5 relative to the largest are then "at
  or below the chart-discretization floor (~2e-6 of the largest entry)" and the H3 verdict is stated at that resolution only. The failed
  pre-registered P-chart on the tangent image is kept in the report as a failure of that bar.

### Resume note and Amendment 4 (written 2026-12-05 18:5x UTC, before the runs it governs)

**This run was resumed.** The first run ended at about 17:48 UTC without an exit line (the sprite restarted at about 18:09 UTC, `uptime` 14 min at
18:23). Complete outputs kept as they are: E0 (`plant_harm.out`), E1 (`e1_series.out`), the tilt table (`tables.out`), P-chart
(`valley_3.0425_*.log`), P-trans (`check_march_*.json`), the three E4 chains at D 3.0425, 3.0350 and 3.0310 (`chain_*_M320_low.{json,npz}`), the
horizon columns (`hor_*`). Incomplete, discarded: `chain_3.0300fail_M320_low.log` (Np 512, segments 0..5 only; its node mismatch of 1e-4 shows that
512 points lose content of the stored fail state, so it is not a result) and `chain_3.0350_M320_low_A2.5e-3.log` (segments 0..4 only).
`spec_tail.py` (spectral tails of the stored states, `spec_tail.out`) was run **before** its rule was written; it is descriptive and no verdict rests
on it alone.

Reading of the pre-registered E4 rule after the three finished chains (numbers in section 2): sigma_min of the tangent images on the low subspace
(k <= 5 of p1, <= 4 of c0, 11 columns) is 1.6e-3, 1.5e-3, 1.5e-3 at D 3.0425, 3.0350, 3.0310, with or without the horizon columns (K, dh = 33), far
above dh610's 1.4e-9. The pre-registered subspace is the **wide** one (p1 odd k <= 23, c0 even k <= 24, cos and sin: 24 + 25 = 49 columns), which has
not been run, and the rule names the fail state. Hence:

- **C (wide chain at the D 3.0300 fail state).** `chain2.py`, M 320, Np 640 (full), the state's own chart (A 2.5e-3, kappa 5.5), 49 columns split into
  three processes by index mod 3, column 0 (p1 k1 cos) in all three. Rules (those of E4, unchanged, plus controls):
  - **P-split** (control, must be able to fail): the common column's image at every node agrees across the three processes to 1e-7 of its largest entry.
    If it does not, the split is rejected and nothing from C is a result.
  - **P-wide-low** (control): the 11 columns of the earlier low subspace, taken from C, give sigma_min(G_20) within 2x of the earlier run's value at
    D 3.0310 only if the state is converged; at the fail state no earlier run exists, so this control is made at D 3.0310 for the nodes 0..6 only
    (run `chain2.py --last=5` at D 3.0310, 49 columns, and compare the 11 low columns' sigma_min(G_b), b <= 6, with `chain_3.0310_M320_low.json`
    within 2%; a mismatch beyond 2% means the marcher's step control changes the result and the error bar is that spread).
  - E4 verdicts as pre-registered: supported if sigma_min(G_20 on wide) <= 1.4e-7 at the fail state AND it falls by >= 1e3 from D 3.0425 (the wide
    subspace at 3.0425 then also has to be run); ruled out if sigma_min(G_20 on wide) > 1e-6 at the fail state; otherwise reported without verdict.
  - **Floor qualifier (new).** The marcher is not hp's discretization. P-trans's mismatch of the exact translation tangent, 2.4e-5 to 5.8e-5 of the
    largest entry at M 320, falls with M and is the aliasing of products with the stored fields' unresolved tail (relative amplitude 1e-4..6e-4 of p
    at k > 240 near the centre, `spec_tail.out`). A singular value of G_20 below about 1e-5 x (the column's peak amplitude, 2.5e2) = 2.5e-3 is therefore
    **not resolved** by this method. A "ruled out" is then stated as: the marched continuum-like map has no attenuation of the sampled subspace down to
    its resolution; the perturbation bound sigma_true >= sigma_meas - ||E|| with ||E|| of that size is quoted, not "sigma_true >= sigma_meas".
- **P-res (resolution control for the floor).** At D 3.0425 (converged), `chain2.py --d=low --Np=512 --last=5` against the Np 640 run: sigma_min(G_b),
  b = 0..5, agree within 5% -> the low-k images are resolution-stable at that level. Fails otherwise (reported as the error bar).
- **A (E1b, the series at hp's own kc = 100).** Terms T_k up to K = 100 in f64 (`e1_tail100.py`) at M 320: D 3.0425, 3.0325, 3.0310, fail 3.0300.
  H1 **ruled out** (for hp's kc) if T_100 < 1e-15 (absolute, field values at x0 are below 1) at all four and T_(k+8)/T_k < 0.5 for 40 <= k <= 92;
  **supported** if T_100 >= 1e-10 at the fail state and rises by >= 10x from D 3.0325; else inconclusive. (By the letter of the first E1 rule, at
  K = 24, H1 reads "supported": q(24) rises 219x from 3.0325 to the fail state and is 4.6e-7. That rule used K = 24, not hp's kc; both are reported.)
- **B (E3b, the tilt's margin).** `margin_bg.py`: the background alone (no tangent) through the valley segment (x 0.01 to 0.02) from stored node 6 with
  the state's own chart, the margin min over (xi, theta) of c - X + omega X_theta sampled at 2000 xi points per segment from dense output.
  Reproduction rule: within 10% of the margins dh610 reports (#1153 comments: 1.064e-3 at 3.0425, 8.62e-4 at 3.040, 7.57e-4 at 3.03875,
  4.24e-4 at 3.035 (all A 1.45e-3), 1.863e-4 at 3.0325 (A 1.45e-3) and 3.381e-4 (A 2.5e-3), 9.185e-5 at 3.030 (A 2.5e-3)); the control (omega x_theta
  dropped) must differ by more than 10x at 3.0425. Then the margin of every state at the same A 2.5e-3 is tabulated against D. The margin is a
  *correlate* of the sigma collapse and is **not** a test of cause: with the stored data a cause needs sigma at the same D at two charts, and the
  stored data have the Jacobian only at the fail state.
- **D (chart variant, the interrupted run).** `chain2.py --d=low` at D 3.0350 with A 2.5e-3 (own A 1.45e-3). Rule: the five smallest sigma of G_b at
  b = 7..20 agree with the own-chart run to within 30% (the floor qualifier above puts the sigma at about 2x the floor, so 1% would fail a correct
  marcher). Agreement -> no chart dependence of the low-k family at that resolution (H3's mechanism ruled out *for that family*); beyond 30% and
  growing with b -> supported; in between: inconclusive.
