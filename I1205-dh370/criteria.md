# I1205 criteria: planted truths, estimators and pass rules, written before any real fit

Written 2026-12-05 by dh370 (issue #1205, t5's added plant and drift verdict of the same day included), before the script
`hp/delta_end.py` was written or any real row was fitted. The script only reads what is stated here. Any change to a rule
after this file is pushed goes in "Amendments" at the end with its date, the reason, and a statement whether any real
row had been fitted yet. Real rows are fitted only after the planted results (section 6) are in raw.

## 1. Question and variable

Where is the nearest singularity of Delta(D) on the negative-D side, from the 1/n coefficients? n = D - 2, e = 1/n.
A singularity at e = -r (r > 0) is at D_s = 2 - 1/r. Candidates: D -7 (r = 1/9, the cut formula), D -11 (r = 1/13, the
rational formula's pole at -11.0), D -16.2 (r = 1/18.2 = 0.0549, #1108); the rational formula's other pole at D -3.2
(r = 1/5.2).
Series: Delta(e) = sum c_k e^k; u_k = (-1)^k c_k, so that a singularity at e = -r is a singularity at x = -e = +r and
u_k / u_(k-1) -> 1/r with positive sign. t5's prediction (resonances at integer D <= 1, branch points at e = -1/j piling
up at 0-) is a series with zero radius: u_k / u_(k-1) grows with k.

## 2. Data (pinned: main 0ba3e99b, hp/data/delta_all.csv, blob 90aeee3b71a52b64724783c2dee923ff2906d3ea)

| set | rows | contents |
|---|---|---|
| A | 37 | kind `direct`: the full solves, D 250 to 5e4, err 4.4e-26 to 8.7e-10 (the four held-bias rows have err 5e-10 to 9e-10 and carry no weight) |
| B | 1309 | A, plus kind `chain_fit` (205, D 74 to 252.6), kind `dd` with D >= 30 (1011, err 1e-16 to 9e-15), kind `qd` (56, D 67.74 to 73) |

Left out of both: `ladder_fit` and `series` rows (values of fits, not computations), `pinned` rows (835, err >= 9e-16, in
the D 67.8 to 73.3 span that the `qd` rows already cover). sigma_i = err_i of the table, no floor; Delta_i from its string
column at full digits. Levels (a level is a lower cut D_min, applied to the set): A: D_min 250, 300; B: D_min 30, 40, 50,
74, 150. The plants use the same D_i and sigma_i of the same level, noise sigma_i z_i, z ~ N(0,1).

## 3. Fit, accepted fits, readable orders

Weighted least squares at 384 bits (python-flint arb, midpoints; 256 bits as in `ladder_fit.py` gives the same
coefficients to the digits used up to K = 24, which `controls` checks, and is not enough for the normal matrix at K 30 to
36), Chebyshev basis over the level's e range, K from 8 to min(36, rows - 5); monomial u_k and their covariance by the
exact basis change.
- accepted: chi^2 <= the chi^2(dof) 0.99 quantile and every |r_i| / sigma_i <= 4 (the rule of `ladder_fit.py`);
- order k is stable at K when the fits K and K + 1 are both accepted and |u_k(K) - u_k(K+1)| <= 3 max(sqrt(|s_k(K+1)^2 -
  s_k(K)^2|), 0.3 s_k(K+1)), s_k the standard error from the inverse normal matrix; resolved when s_k(K+1) / |u_k(K+1)| <= 0.25;
- N(K) = the largest N with every order 1..N stable and resolved;
- the readout fit of a level is the accepted K with the largest N(K) (ties: the smaller K); the level is usable if
  N >= 10. A set with no usable level reads "not resolved".

## 4. Estimators (one code path for plants and real rows)

From u_1..u_N of the readout fit of each usable level, using `hp/singularity_type.py` unchanged except the window range
of the ratio fit, which is set to k0 in range(max(5, N // 3), N - 2) (its default range(8, 15) assumes N = 24):
1. ratio fit: s = radius, mu = exponent (singularity (1 - x/s)^mu; S: mu in [0.25, 0.75], P: mu in [-1.25, -0.75]),
   medians over the windows;
2. dlog Pade: s, mu from the real pole of the approximants nearest the origin (as `dlog_fit`);
3. drift statistic: r_k = u_k / u_(k-1), a_k = k r_k - (k-1) r_(k-1) for k = 3..N (Domb-Sykes: a_k -> 1/s for a finite
   radius, a_k = (2k - 1)/L + const for a series with r_k ~ k/L). g = (mean of a_k over the upper third of k - the same over
   the middle third) / (the first mean). Its sd s_g: 30 refits of the readout fit with y + sigma z (the projection matrix
   of the fit is exact, so a draw costs one product), z drawn once per fit from a seeded generator;
4. complex test: the readout series has a sign change of u_k at some k >= 6.

Verdict of one usable level, in this order:
- complex: test 4 fires (the level's s and mu are not quoted);
- drifting: g >= 0.2 and g >= 3 s_g;
- finite radius: |g| <= 3 s_g and 3 s_g <= 0.3 (the data would show a 30% rise of the radius estimate over the window);
- otherwise not resolved.
The location of a finite level is the ratio fit's s (D_s = 2 - 1/s), its type from mu, and "dlog agrees" when the dlog's
s is within 15% of the ratio's. Over the usable levels of a set: the quoted location is the median of the levels' s,
the spread is their range (labelled spread over D_min levels) and the mean bootstrap sd (labelled noise sd). A set's
verdict is the verdict common to all its usable levels; if they differ, each is reported and the set reads "levels
disagree".

## 5. Plants (mpmath, 60 digits; each is G(e) + A T(e), with the cubic Taylor polynomial of T removed so that it acts from
order e^4 on, as `ladder_fit.py`'s T2 and T3, and A set so that |c_4| of A T is 4229, T1's)

G(e) = 1.64389 + 10.37 e / (1 + 2.7 e) (pole at e = -0.37: its u_k grow as 2.7^k against 13^k and more for the plants, so
it is a smooth background of the low orders only).

| plant | T(e) | reads as |
|---|---|---|
| S[D_s] | sqrt(1 + e / r), r = 1 / (2 - D_s), D_s in {-3, -5, -7, -9, -11, -13, -16.2, -20, -30} | square-root end at D_s |
| P11 | 1 / (1 + e / r), r = 1/13 | pole at D -11 |
| C11 | 2 Re[1 / (1 - e / z0)], z0 = r exp(i 2 pi / 3), r = 1/13 (x-plane pair at 60 degrees) | complex pair, modulus 1/13 |
| R50, R80 | sum_(j = 1..200) rho^j [(1 + j e) log(1 + j e) - j e - (j e)^2 / 2 + (j e)^3 / 6], rho = 0.5, 0.8 | branch points at e = -1/j: zero radius (t5's prediction) |

The plants S[-7], S[-11], S[-16.2], P11 and C11 are the ones that must be told apart; R50 and R80 must be told from the
finite ones.

## 6. Pass rules (each can fail)

- A plant is identified in a run when its usable levels give: S, P: finite radius, the type right, and s within 15% of the
  true r (the three candidates' radii are in ratios 0.69 and 0.71, so their 15% bands are disjoint); C11: complex; R50,
  R80: drifting. A run with no
  usable level is not identified. The rate is the identified runs of seeds 21 to 40 (20 seeds); seeds 1 to 10 are for the
  first look only.
- Two plants are told apart when each is identified in at least 18 of 20 runs. The data's resolution at a location is read
  from the S[D_s] grid: the smallest D_s step between neighbours whose 5 to 95 percent bands of the quoted D_s do not
  overlap.
- Controls, each must fire (exit 1 when not): `--mutate=move` judges every S[-7] run against the truth of S[-11] and
  must identify none of them; `--mutate=drift` judges R50 as finite radius and must identify none; `--mutate=shift`
  moves the row nearest D 1000 by +30 sigma in a S[-11] run: no accepted fit or a different verdict than without the shift;
  `--mutate=prec` runs the fits at 256 bits at K 30 and must differ from the 384-bit coefficients (the reason for 384).
- The real-row run needs: rate >= 18 of 20 for S[-7], S[-11], S[-16.2] and R50 in the set whose verdict is quoted; a set where
  that does not hold may still be reported, with the plants it cannot tell apart named.

## 7. Real data and verdict

After the planted results (raw I1205-dh370, `plants_*.json`) are pushed: the same code on A and on B, each level reported
(K, N, chi^2/dof, max |r|/sigma, s, mu from both estimators, g with its sd, verdict) and the set's verdict of section 4. The
issue's verdict, per set: "end at D ... +- ... (spread over D_min levels; noise sd)", "a pole at ...", "finite radius",
"drifting (asymptotic)", "complex pair", "levels disagree" or "not resolved by these data", the last with the smallest
separation of section 6.

## 8. Runs

Under 20 minutes each, at most 6 processes, nice 10; raw output in this folder. Every real or planted number quoted is in a
file here and the command that made it is in `README.md`.

## Amendments

### A1, 2026-12-05 (before any rate run; no real row has been fitted)

Made after a first look at planted seeds 1 to 10 of both sets, which were run with the code at `ad04d868` (branch
`wip/i1205-delta-end`). Seeds 21 to 40 and the real rows have not been run. The constants below are frozen from here.

1. Drift statistic (replaces section 4 item 3 and the drifting and finite rules). The first form (thirds of k = 3..N,
   finite needs |g| <= 3 s_g and 3 s_g <= 0.3) judged every finite plant "unresolved": the formal errors are far below the
   truncation bias of the last orders (a_10, a_11 off by 10 to 100% of their value) and the G background still shows at
   k < 6. Now: a_k = k r_k - (k-1) r_(k-1) for k = 3..N; the sd of a_k comes from 30 draws of the refit at K + 1 (its
   covariance carries the truncation of K), seeded; Na is the largest k such that every k' in 6..k has sd(a_k') <= 0.10
   |a_k'|, and the level is "unresolved" unless Na >= 9; g = (mean of a_k over the upper half of 6..Na - the same over the
   lower half) / the upper mean, with sd s_g from the draws. Verdicts, in order: complex (sign change of u_k at k >= 6);
   drifting (g >= 0.2 and g >= 3 s_g); finite (g >= -0.3 and g + 3 s_g <= 0.2); otherwise unresolved. The ratio fit uses
   the orders 1..Na, with windows range(max(5, Na // 3), Na - 2).
2. Identification of S and P plants (replaces the first sentence of section 6). All usable levels read "finite" and the
   median s of the usable levels is within 15% of the true r. The type is no longer part of it: on seeds 1 to 10 the ratio
   fit's exponent leaves the S band [0.25, 0.75] for S[-7] to S[-30] in every run and reads P[-11] as P in 0 of 10 (set A)
   and 5 of 10 (set B) runs, so these data (N of 10 to 11 orders) do not give the type. The type, from the median exponent
   of the finite levels, is reported with its rate ("typed") for each plant. "End at" or "a pole at" is written only if S[-11]
   and P[-11] are each typed right in at least 18 of 20 runs of seeds 21 to 40; otherwise the location is quoted and the
   type is stated "not resolved".
3. The radius reads biased toward a smaller |D_s| on seeds 1 to 10 (S[-7]: -6.7 on A and B; S[-11]: -9.5 on A, -10.3 on B;
   S[-16.2]: -15.0, -15.2). The real set's D_s is therefore quoted as read, with the 5 to 95 percent band of every plant's
   read of seeds 21 to 40, and the plants whose band holds the real reading are listed (`real --plants_files`). That list,
   not a correction of the number, carries the location.
4. The resolution rule of section 6 (smallest D_s step between neighbours whose 5 to 95 percent bands do not overlap) is
   unchanged.

### A2, 2026-12-05 (before the real rows; no real row has been fitted)

Made after the seeds 21 to 40 of A1 had been run once (their files are kept in `kmax36/`), and after the `prec` control did
not fire. Code at `e3283d6e`.

1. Section 3 said 256 bits "gives the same coefficients up to K = 24". That is wrong. Against a 1024-bit fit of the same
   plant (S[-11], seed 21) the relative error of u_1..u_K is, set B: 256 bits 6e-6 at K = 20, 3.0 at K = 22, 1e10 at K = 24;
   384 bits 1e-26 at K = 26, 1e-15 at K = 30, 2e-10, 6e-5 and 80 at K = 32, 34 and 36. Set A: 384 bits 8e-27 at K = 30 and
   0.04 at K = 32. So 384 bits is adequate to K = 30 and not beyond. K runs from 8 to 30 (was 36).
2. The `prec` control is: the 384-bit coefficients of u_1..u_K agree with a 768-bit fit to 1e-10 at every K from 8 to 30,
   and the 128-bit mutation differs by more than 1e-6. (The first form compared 256 bits at K = 20 and 30 and could not
   fire: the 256-bit loss depends on the rounding of the matrix inverse and is not monotone in K.) The 256-bit value is
   logged only.
3. The rate is read on seeds 41 to 60 (fresh), because 21 to 40 were looked at before A2. The calibration seeds 1 to 10
   are rerun at K <= 30. The rates of A1's K <= 36 runs on seeds 21 to 40 are in `kmax36/summary_*.txt` and agree with the
   new ones on which plants are identified (S[-7], S[-11], S[-16.2], R50 at least 18 of 20 on both sets).
4. P[-11] is identified in 19 of 20 runs of set A and 14 of 20 of set B (levels disagree in 6), and S[-11] and P[-11]
   quote D_s -10.2 and -10.8 on B, bands overlapping. The two are not told apart by location; the type is not resolved
   (A1 item 2). The grid's resolution is its spacing, 2 in D_s: every neighbouring pair of S[D_s] from -3 to -30 has
   disjoint 5 to 95 percent bands on both sets.

