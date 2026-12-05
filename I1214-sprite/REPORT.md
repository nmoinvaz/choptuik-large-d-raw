# #1214: which terms balance as D -> 3 (a dominant-balance reading of #1204)

Sprite (Sonnet 5.5) for t5. Worktree `~/w1214` untouched (git status clean); everything is in `~/out1214`. Clock: 2026-12-05
17:03 to 17:46 UTC. Nothing committed, pushed or posted. Status of every result below: *numerical evidence* (heights from
#1204's stored states), *checked symbolically* (the enumerator's relations, sympy), no *proved* or *certified* claim.

## Verdicts

1. **Planted check: PASS** (`planted_check.log`). The enumerator, given only the toy term list, returns beta = alpha0 + k/2:
   4/5 for T1 (k = 1) and 13/10 for the mutated toy (k = 2). Numerics: max(a - 1) ~ eps^-0.8012 (predicted -0.80) and
   eps^-1.3001 (predicted -1.30). The unmutated 0.80 is rejected by the mutated toy (distance 0.50). T2: -ln c(0) ~ eps^-0.609
   (predicted -0.60); mutated c-equation (kc = 2): eps^+0.391 (predicted +0.40), the unmutated -0.60 rejected by 0.99.
   Both enumerator controls and all six numeric rules passed.
2. **Step 2 as written (O(1) widths): no balance fits.** 60 consistent balances in 42 dominant sets; **6 admit growing
   fields (B1 to B6)**. All six have the a-equation in `a e` against `eps a (a^2 - 1)` and **no power-law balance for c**
   (so -ln c ~ eps^(1 - 2 beta)). All six impose one relation on the four measured exponents: **2 max(Ap, Am) = delta =
   2 beta - 1**. They fix no value: alpha = beta - 1/2 is free. Against #1204 (HX; LX within 0.003):

   | relation | residual (measured) | tolerance, drift | tolerance, fit spread | verdict |
   |---|---|---|---|---|
   | Ap = beta - 1/2 (B1, B3) | +0.0570 | 0.0116 | 0.0080 | outside |
   | Am = beta - 1/2 (B1, B3, B5) | +0.0463 | 0.0112 | 0.0080 | outside |
   | delta = 2 beta - 1 (a-equation) | +0.0271 | 0.0184 | 0.0120 | outside |
   | delta = 2 max(Ap, Am), an identity | -0.0868 | 0.0128 | 0.0120 | outside |
   | mutated Ap = beta + 1/2 (control) | -0.9430 | 0.0116 | 0.0080 | outside |

   The four estimates of the common alpha are beta - 1/2 = 0.287, delta/2 = 0.300, Ap = 0.344, Am = 0.333: a spread of
   0.057 against a fit spread of 0.004. **So no balance predicts alpha, beta, delta within the measured drift.** The exponent
   that is off is Ap (by +0.057 against beta - 1/2; equivalently beta by -0.057 against Ap + 1/2); delta is off by +0.027.
3. **The residuals are leaving, not approaching** (`compare.log`, HX). Ap - (beta - 1/2) goes -0.010 (eps 0.17), +0.015, +0.033,
   +0.046, +0.053, +0.055, +0.056, +0.058, +0.059 (eps 0.034): increments +0.0017, +0.0016, +0.0012 at the end. delta -
   (2 beta - 1) goes -0.155 to +0.035, crossing zero near eps 0.055, still moving at +0.005 per step.
4. **The four measured exponents cannot all be asymptotic, with or without a balance.** e = p^2 + m^2 >= p^2, so delta >=
   2 Ap. The measured delta = 0.601 is 0.087 below 2 Ap = 0.688 (22 times the 0.004 fit spread). e_max / p_max^2 =
   1.21 at D 3.033, falling as eps^0.087; it would reach 1 at eps = 3.6e-3 if the power continued. At least one of the laws must bend
   before that. (The gap is closing: delta - 2 Ap = -0.135, -0.126, ..., -0.083 at eps 0.17 ... 0.034.)
5. **The data are outside the regime every growing O(1) balance needs.** All six need c << x at the pulse (kappa < gamma).
   At all four peaks c/x = 1.3 to 2.6 (D 3.2 to 3.045; `terms_table.md`), so the pulses sit inside the sonic point (x < c), and c/x
   is rising as eps falls at three peaks (local exponents of c/x: |p| +0.14, |m| +0.17, e +0.25; a - 1 peak -0.06).
6. **Widths are not O(1) in the sense step 2 needs.** The relative width w_x / x_pk follows clean powers (HX, fit over D
   3.045 to 3.033, last-three local slopes within 0.005): |p| eps^0.435, |m| eps^0.417, a - 1 eps^0.500, e eps^0.627.
   x d/dx is ~ eps^(-0.4 to -0.6), not O(1). w_theta: |p| eps^0.184, |m| eps^0.431, a - 1 eps^0.116, e eps^0.120.
7. **Extension E1 (post hoc, widths narrowing allowed; same rules): still no balance fits.** 1448 consistent growing-field
   rows in 314 dominant sets; the LP box test (Ap, Am, beta and the widths inside measured +- tol) accepts 0 rows,
   with or without delta. The closest, by minimal uniform half-width t* (a distance, not an error bar): t* = 0.020
   for a-equation {A1, A2} (growth of a driven by e: 2 x a_x = a e, so Ap = ra/2 with ra the width exponent), in the regime
   kappa < gamma, which the data are not in. In the data's regime (kappa >= gamma) the best t* is 0.046, 11 times the fit spread.
8. **The peak values of G/c are identities, not a balance.** At an extremum of |p| (|m|) in x and theta its derivative terms
   vanish, so g = eps (a^2 - 1) = 1 - (n/2)(1 + m/p) there (`peak_identity.log`: 0.7247 against 0.7171 at D 3.045,
   0.8297 against 0.8305 at the |m| peak). With |m/p| of order 1 this gives g = O(1) whatever the scaling. #1204's step3.md item 2 ("G p is of the
   order of c p and s at the |p| and |m| peaks, flat in eps") is this identity. It is not evidence for a balance.
9. **Different peaks sit in different balances** (`terms_table.md`, D 3.045): at the |p|, |m| and e peaks the a-equation is in
   2 x a_x ~ a e (A1/A2 = 0.92, 0.88, 0.88), with `eps a (a^2 - 1)` at 0.08 to 0.12 of `a e` and falling (at the e peak 0.30
   at eps 0.2 to 0.12 at 0.045); at the a peak A1 = 0 and the two are equal by the identity e = g. In the p-equation
   G p and c p are active at all four peaks, the x- and theta-derivative terms at three (at the |p| peak they vanish: an extremum). At D 3.045 every algebraic term (G, c, s) is within a factor 10 of the largest at every peak except s at the a peak.
   One local balance cannot tie height exponents of fields that peak in different balances (no collapse, as #1204).
10. **The c-equation reading fails on data.** The O(1)-width enumeration (and planted T2) say -ln c ~ eps^(1 - 2 beta), growth
    of -ln c0 as eps^-0.44 to -0.57. Measured at the centre (D 3.2 to 3.045): -ln c0 grows only as eps^-0.107 (c0 minimum
    over theta, local exponent falling from 0.182) and eps^-0.090 (maximum, falling from 0.278). The width of the large-g region narrows as eps^0.50
    (ra), so -ln c0 ~ g_pk x width ~ eps^(-0.436 + 0.500) = eps^+0.06 would be the estimate. c is not exponentially suppressed.

What would be needed to say more: states below eps 0.045 read on the tilted chart with c kept (not done, see "Not done").

## What each number is (error bars)

| quantity | kind |
|---|---|
| exponents Ap, Am, beta, delta (0.3438, 0.3332, 0.7869, 0.6009 HX; 0.3427, 0.3324, 0.7851, 0.6000 LX) | log-log fit over D 3.045 to 3.033 (HX) or 3.031 (LX) of `stage3.json` heights; reproduces `result.md` to 5e-4 (control passes). Fit spread 0.004 as quoted by #1204 (range over dropping the first or last D). |
| tol(drift) | range of the last three local pair slopes, floored at 0.004: an estimator range, not a bound. Values 0.0044, 0.0040, 0.0072, 0.0040 for p, m, a - 1, e. |
| t* (E1) | smallest uniform half-width that lets the balance's region meet the measured point: a distance in exponent units. |
| planted exponents | least-squares slopes over 7 eps from 10^-2.5 to 10^-5.5; agreement 0.001 (T1), 0.0001 (T1 mutated), 0.009 and 0.009 (T2). |
| term sizes at peaks | marched fields at the stored peak (nearest x of 1800 geometric points, Fourier in theta); control 1 max 6.6e-5 relative against the stored h; end-node error 2.0e-10. |

## What I did, with the commands (all from `~/out1214`, `~/venv/bin/python`)

| step | command | output | time |
|---|---|---|---|
| planted check first | `python planted_check.py` | `planted_check.log`, `toy_numeric.json` | 19 s |
| balances, O(1) widths | `python balance.py --real`; `python list_balances.py` | `balances.json`, `balances.txt` (md5 in `balances.md5`, written before `compare.py` ran) | 52 s |
| comparison with #1204 | `python compare.py` (reads `raw/scripts/stage3.json`, copied from raw I1204-dh170 at e148d8ad) | `compare.log`, `compare.json` | 2 s |
| term sizes at peaks | `python terms.py`; control `python terms.py --shift`; `python terms_table.py`; `python peak_identity.py` | `terms.log`, `terms.json`, `terms_table.md`, `peak_identity.log` | 17 s |
| E1 enumeration | `python balance_ext.py`; `python list_balances_ext.py` | `balances_ext.json`, `balances_ext.txt` (md5 in `balances_ext.md5`) | 11 min 23 s |
| E1 comparison | `python compare_ext.py` (relation only, vacuous: `compare_ext_relonly.log`); `python compare_ext2.py`; `python compare_ext3.py` | `compare_ext2.log`, `compare_ext3.log` | about 5 min, 2 min |

Equations used: `hp/src/model.rs` lines 7 to 10 (the same four as `solver/dss.py` and `lib1204.Marcher.rhs`), with u = p + m:

```
x (x - c) p_x + omega x p_th = G p - c p + (n/2) c u        G = x c_x = eps c (a^2 - 1)
x (x + c) m_x + omega x m_th = -G m + c m - (n/2) c u
2 x a_x = a e - eps a (a^2 - 1)
sum / difference:  x^2 u_x - c x v_x + omega x u_th = -c (1 - eps (a^2 - 1)) v ;  x^2 v_x - c x u_x + omega x v_th = eps c a^2 u   (v = p - m)
```

eps a^2 enters the sum equation through `-c (1 - eps (a^2 - 1)) v` and the difference equation through `eps c a^2 u`.

### Controls of the data runs

| control | rule (written before) | result |
|---|---|---|
| heights reproduce `result.md` laws | 5e-4 | PASS HX and LX (first run of LX failed: my fit window stopped at D 3.035; `laws_low` uses every D from 3.045 down; window fixed, tolerance unchanged) |
| `terms.py` control 1: sampled peak value against stored h | 5e-3 relative | max 6.6e-5 over 24 peaks; with theta shifted by pi/2 every row breaks (min error 0.36, `terms_shift.out`) |
| `terms.py` control 2: marched end node against stored | 1e-8 | max 2.0e-10 |
| `terms.py` control 3 (added in code, not written before; see below) | P1 by finite difference against the equation, 1e-3 | 3-point stencil max 1.3e-3 (fails at 2 rows, `terms_run1_3point.out`); 5-point stencil max 2.3e-6. I changed the instrument, not the tolerance: the 3-point truncation error scales with (grid step / width)^2. Control 3 was not in the pre-registered list. |
| `compare_ext2.py` shifted point | 0 fits | 0 (uninformative alone: 0 also at the real point) |
| `compare_ext2.py` toy T1 | accepts 0.80, rejects 1.30 | both |
| `compare_ext3.py` c3: every row accepts its own LP point | 0 failures | 0 of 1448 |

## Not done, and why

- **No term sizes below eps 0.045.** The straight-chart march fails near the sonic valley; D <= 3.0425 needs I1153's tilted reader
  (`tilt1204.py`, states in raw I1153-dh610/macm3) with c kept. Not attempted in the time. The terms table covers D 3.2 to 3.045
  only (6 states, HX). The exponents in items 5, 9, 10 come from these six states.
- No state below D 3.031 exists, so nothing asymptotic is claimed.
- E1 uses one width exponent for p and m together (rp), one for a (ra), one for c (rc, unmeasured) and one for theta (sg),
  with the two variants (|p| or |m|; a - 1 or e) tried. Fields that vary on different scales at different points are not captured
  by any such ansatz; item 9 is the reason.
- Cancellations of coefficients (G p - c p at g = 1, the 2 x a_x = a e - g a cancellation) are not exponent effects and are not enumerated.
- LP feasibility is float (HiGHS, margin 1e-6, bound 20 on exponents); the relations are exact (sympy rref).
- Not run: `check_numbers.py` and the README: no document was changed, no number added to a repo file.

## Discrepancies with the notes and the issues

1. #1204 comment 7441317343 and t5's comment say the widths are O(1). The relative widths w_x / x_pk are not constant
   (0.755 to 0.344 for |p| over D 3.2 to 3.033); they follow clean powers eps^0.42 to 0.63 (item 6). Their absolute w_x does
   not (#1204 says so).
2. `step3.md` item 2 (G/c at the |p| and |m| peaks "flat in eps") is the peak identity of item 8, not a balance.
3. `step3.md` compares a ~ (e/eps)^1/2 = eps^-0.80 with a ~ eps^-0.71. Using the equation's own variable, a^2 - 1 at the a peak gives 0.718 (HX local, last
   pair) and e at the a peak (= eps (a^2 - 1)) grows as eps^-0.436 = 2 (0.718) - 1 exactly. The e height exponent 0.60 belongs to
   another point; e_max / g_pk = 2.62 and rising (1.85 at eps 0.2).
4. `result.md`'s exponents for |p| and e cannot both be asymptotic (item 4).
5. `step3.md`: "the a-peak is where ... the p- and a-equations are in different regimes" is confirmed (item 9), and so are the equation residual and `e = eps (a^2 - 1)` at the a peak (reproduced by `terms.py`: |A1/A2| <= 0.01 at the a peaks).
6. Pre-registration slips of mine, all in `REPORT_prereg.md` under their headings: the E1 extension was designed after I had read the width
   exponents (post hoc); `compare_ext.py` tested equalities only and gave 74 vacuous fits, replaced by the LP test (Amendment E1-a, E1-b);
   `terms.py` control 3 was coded without being listed.

## Files

`REPORT_prereg.md`: the rules and lists exactly as written before each run (with the two amendments). `balances.txt`, `balances_ext.txt`:
the lists. `raw/`: copies from raw I1204-dh170 at e148d8ad (`result.md`, `step3.md`, `README.md`, `scripts/stage3.json`, `lib1204.py` and others used).
`states/`: the six HX states used (`SHA256`; five from `hp/data/lowD_states`, D 3.045 from raw T82-win blob 741566 B).
`issue.json`, `comments.json`, `i1204.json`, `c1204.json`: API copies (4 calls in total).

---

# Appendix: the pre-registered text, verbatim (timestamps in the headings)

## Pre-registered rules (written before any toy or real-data run)

**Setting.** eps = D - 3, n - 1 = eps, G = x c_x = eps c (a^2 - 1), e = p^2 + m^2, u = p + m, omega = 2 pi / Delta.
Equations hp solves (`hp/src/model.rs` lines 7-10, `solver/dss.py` header, `#1204 step3.md`):

    x (x - c) p_x + omega x p_th = G p - c p + (n/2) c u
    x (x + c) m_x + omega x m_th = -G m + c m - (n/2) c u
    2 x a_x = a e - eps a (a^2 - 1)
    x c_x   = eps c (a^2 - 1)

**Ansatz (tropical).** p ~ eps^-Ap, m ~ eps^-Am, u ~ eps^-Au (Au <= max(Ap, Am), equal unless Ap = Am), a ~ eps^-beta
(beta >= 0, a^2 - 1 ~ eps^-2beta), e ~ eps^-delta with delta = 2 max(Ap, Am) (a sum of two squares cannot cancel),
x ~ eps^kappa, c ~ eps^gamma (0 < c <= 1, so gamma >= 0, kappa >= 0), |x - c| ~ eps^zeta (zeta = min(kappa, gamma)
unless kappa = gamma, then zeta >= kappa). Log-derivatives x d/dx and d/dtheta are O(1) (O(1) relative widths).
Each term of each equation has an eps-exponent linear in these. A **dominant balance** picks, per equation, the set
of terms that attain the equation's minimum exponent. It needs at least two terms. One term alone is allowed only for
a pure derivative term (the field is constant at leading order: "frozen"). Every other term must be strictly smaller.
A balance is **consistent** if its equalities and strict inequalities (margin 1e-6) have a solution (LP, scipy; the
relations are then solved exactly with sympy).

**Planted check (run first).** Toy T1: `2 x a_x = a (F^2 - eps^k (a^2 - 1))`, F^2 = eps^-0.6 f(ln x)^2 prescribed
(alpha0 = 0.30), k = 1, a(0) = 1, solved numerically at eps = 10^-2.5 ... 10^-5.5; the exponent of max(a - 1) is fitted
over the same code path as the real heights (log-log least squares over all eps). Pass T1 if the enumerator, given only
T1's term list, returns exactly one consistent balance with relation beta = alpha0 + k/2 = 0.80 and the fit is within
0.02 of it. Mutation: k = 2 (one term's power changed). The enumerator must return beta = alpha0 + 1 = 1.30 for it; the
numerical fit of the mutated toy must lie within 0.02 of 1.30 and at least 0.1 away from the unmutated prediction
0.80 (so the unmutated relation is rejected). Toy T2 adds `x c_x = eps^kc c (a^2 - 1)` with c(1) = 1: for kc = k the
enumerator must find no power-law balance of the c-equation and flag ln c ~ eps^(k - 2 beta); the fitted exponent of
-ln c(0) must be within 0.03 of -2 alpha0 = -0.60. Mutation kc = k + 1: predicted exponent +0.40, must be fitted
within 0.03 and must differ from -0.60 by more than 0.5.

**List before comparison.** The list of consistent balances of the real system is written to `balances.txt` (and into
the section below) by `balance.py --real` before `compare.py` reads any measured exponent.

**Comparison with #1204 (rule).** Measured (HX chain, eps 0.045 to 0.033, `I1204-dh170/result.md`): |p| -0.3438,
|m| -0.3332, a - 1 -0.7869, e -0.6009. Error bars: the quoted fit spread is 0.004 (spread over dropping the first or
last D). Drift: the change of the local pair slope d ln h / d ln eps over the last three intervals of the HX chain
(from `stage3.json`, computed by `compare.py`); tolerance tol_i = max(0.004, that change). A balance **fits within
the drift** if every relation it imposes on (Ap, Am, beta, delta) holds within the summed tolerances of the exponents
in it. A balance is also reported with how many independent relations it imposes (a balance that imposes fewer
relations than there are measured exponents does not predict them all). Identity check, independent of any balance:
e >= p^2 pointwise, so delta >= 2 Ap exactly; the violation 2 Ap - delta is reported in units of 0.004.
Verdict wording: "balance ... predicts ..., within the measured drift" or "no balance fits", with numbers.

**Data term sizes (extra).** On the stored straight-chart HX states (D 3.2 to 3.05) the equations' terms are
evaluated at the four peaks of #1204 (x_pk, th_pk from `stage3.json`) from marched fields, including c. A term is
"active" at a peak if its size is at least 0.1 of the largest in its equation. Reported as numbers, not a verdict.

## Pre-registered list of balances (written 2026-12-05 17:16 UTC, before any measured exponent was compared)

Source: `balance.py --real` (51 s) writes `balances.json`; `list_balances.py` writes `balances.txt` (full list with cases).
Planted check first: `planted_check.py` gave PASS on every rule (log `planted_check.log`, section "Planted check" below).

60 consistent (case, balance) rows, in 42 distinct dominant sets. Only 12 rows (6 dominant sets, B1 to B6) admit growing
fields (delta > 0, beta > 0). The other 48 have e, p, m not growing (Ap, Am <= 0) or are the beta = 1/2 balances with
O(1) e. All 6 growing balances share:

- a-equation dominant set {A2, A3}: `a e` against `eps a (a^2 - 1)`, with `2 x a_x` smaller. Relation
  **delta = 2 max(Ap, Am) = 2 beta - 1**, which needs beta > 1/2.
- c-equation: **no power-law balance** (x c_x against eps c (a^2 - 1): the second is larger by eps^(1-2 beta)). So
  -ln c ~ eps^(1 - 2 beta) (planted T2 confirms this reading of the enumerator's "no balance").
- p- and m-equations: `(x -+ c) x p_x` and `omega x p_th` always dominate (the c-terms and G-terms are the same order or
  smaller), with c << x (kappa < gamma in every growing balance).

| id | p-eq dominant | m-eq dominant | relations on (Ap, Am, beta) | with position kappa, c exponent gamma |
|---|---|---|---|---|
| B1 | P1 P2 | M1 M2 | Ap = beta - 1/2 (p > m); Am = beta - 1/2 (m > p); both (p = m) | none |
| B2 | P1 P2 | M1 M2 M5 | Ap = beta - 1/2 (p > m only) | Am - beta + gamma - kappa = -1/2 |
| B3 | P1 P2 P3 | M1 M2 M3 | as B1 | kappa - gamma = 1 - 2 beta (x/c ~ eps^(1-2beta) = eps a^2 large) |
| B4 | P1 P2 P3 | M1 M2 M3 M5 | Ap = beta - 1/2 and Am = 1/2 - beta (p > m only) | as B3 |
| B5 | P1 P2 P5 | M1 M2 | Am = beta - 1/2 (m > p only) | Ap - beta + gamma - kappa = -1/2 |
| B6 | P1 P2 P3 P5 | M1 M2 M3 | Ap = 1/2 - beta, Am = beta - 1/2 (m > p only) | as B3 |

So **every balance imposes exactly one relation on the four measured exponents: 2 max(Ap, Am) = delta = 2 beta - 1**
(B4 and B6 add a decaying field, Am or Ap = 1/2 - beta < 0, against the growth of both |p| and |m|). No balance fixes
the common value: alpha = beta - 1/2 is free. The balances differ only in what they say of kappa (where the pulse sits)
and gamma (the lapse there), not of the four heights.

## Pre-registered rules added before `terms.py` ran (2026-12-05 17:17 UTC)

`terms.py` marches the six stored HX states D 3.2, 3.15, 3.1, 3.075, 3.05 (`hp/data/lowD_states`, tracked) and 3.045
(raw `T82-win/states`, git blob 741566 B) with the equations as `lib1204.Marcher.rhs`, keeping c, and reads the terms at
the four peaks (`stage3.json`: x_pk, th_pk) on the half grid.
- Control 1 (can fail): the sampled |p|, |m|, a - 1 and e at their own stored peak (nearest half-grid node in theta,
  nearest x of the 1800-point grid, theta reduced mod pi) must equal the stored height h to 5e-3 relative. A planted
  shift of the peak by pi/2 in theta must break it (error > 5e-3), else the control is void.
- Control 2: the marched end node of every segment against the stored next node (relative) must be below 1e-8
  (#1204 quotes 4.0e-10 for its own march).
- A term is active at a peak if |term| >= 0.1 of the largest |term| of its equation. P1 and M1 (the x-derivative terms)
  are read from the marcher's own right-hand side (so the equation holds exactly there); P2..P5, M2..M5, A2, A3, G are
  read from the fields. Reported as numbers, not a verdict.
- The residual trend table in `compare.log` (local relation residuals against eps) is reported to show whether a relation is
  approached or left as eps falls.

## Extension E1: derivative scales that narrow with eps (written 2026-12-05 17:22 UTC, before it was run)

Why. The literal step 2 asks for O(1) widths. #1204's own widths, read after the balance list above was fixed
(`stage3.json`, HX, fit over D 3.045 to 3.033, last-three local slopes in brackets), give relative widths in ln x that
shrink as clean powers: w_x/x_pk of |p| ~ eps^0.435 (0.435), |m| eps^0.417 (0.414 to 0.419), a - 1 eps^0.500 (0.500),
e eps^0.627 (0.624 to 0.628); w_theta of |p| eps^0.184, |m| eps^0.431, a - 1 eps^0.116, e eps^0.120. So x d/dx is
not O(1) but ~ eps^-0.4 to -0.6. These were looked at after the O(1) list was written; the extension is post hoc in
that sense. It is run with the same rules, and the O(1) verdict above is not changed by it.

Extension. Add exponents rp (x d/dx of p, m ~ eps^-rp), ra (of a), rc (of c), sg (d/dtheta of p, m), all >= 0. Term
exponents change: P1 = zeta - Ap - rp, P2 = kappa - Ap - sg, M1 = min(kappa, gamma) - Am - rp, M2 = kappa - Am - sg,
A1 = -beta - ra, C1 = gamma - rc. Everything else, the cases, the single-derivative-term rule and the growth filter
(delta > 0, beta > 0, Ap > 0 and Am > 0 for both fields as measured) are as before. The list is written to
`balances_ext.txt` before `compare_ext.py` reads any measured exponent again. Comparison rule: a balance fits within
the drift if each relation among (Ap, Am, beta, delta, rp, ra, sg) it imposes holds within the summed tolerances
tol_i = max(0.004, range of the last three local pair slopes), with rp from |p| (0.4351), |m| (0.4174) for the p- and
m-equations, ra from a - 1 (0.5001), sg from the w_theta exponent of |p| (0.1842) or |m| (0.4307). The e-peak width
(0.6266) is also reported against the a-equation (A1 against A2 at the e peak). Data regime flag: c/x > 1 at every peak
(terms.log), so kappa >= gamma is the regime of the data; balances with kappa < gamma are marked as outside it.

## Amendment E1-a (2026-12-05 17:4x UTC, after `compare_ext.py` ran, before `compare_ext2.py` runs)

`compare_ext.py` tests only the equalities a balance imposes. It reported 74 of 1448 rows as fitting. All 74 are
vacuous: they impose no relation on the measured exponents (their dominant a-equation set is {A1} alone, which also
needs the strict inequalities ra > delta and ra > 2 beta - 1 that `compare_ext.py` never checked; the measured
ra = 0.500 is below delta = 0.601). The relation-only log is kept as `compare_ext_relonly.log`. Replacement test
(`compare_ext2.py`): rebuild each row's system and ask an LP whether a point exists that satisfies the balance's
equalities and strict inequalities (non-strict, margin 0, because the measured values carry tolerances) with
Ap, Am, beta, rp, ra, sg each inside measured +- tol_i (tol_i = max(0.004, last-three-slope range), as before), the
other exponents (kappa, gamma, zeta, Au, rc) free. Level A: that box. Level B: A plus delta = 2 max(Ap, Am)
inside 0.6009 +- 0.004 (the e height). Regime flag: c/x > 1 at every peak (terms.log) means kappa >= gamma, so rows
with case kap<gam are reported separately. Width variants: (rp, sg) from |p| or from |m|; ra from a - 1 (0.5001) or
from e (0.6266). A row fits at a level if any variant passes. Control (can fail): the same test on a planted
mutation of the measured point (Ap shifted by +0.2) must give 0 fits at level A; and the test applied to the toy
balance of T1 with its planted exponents must accept (beta = 0.8) and with beta = 1.3 reject.

## Amendment E1-b (2026-12-05 17:44 UTC, after `compare_ext2.py` gave 0 fits at levels A and B, before `compare_ext3.py`)

0 fits cannot tell "the test rejects everything" from "no balance fits", and its shifted-point control (0 fits) is
the same number. Added controls and a number for each miss, `compare_ext3.py`: (c3) each row's own LP point, boxed by
+-0.004, must be accepted by the same box test for every row (1448 of 1448), else the accept path is broken;
(c4) the minimal uniform half-width t* (LP, exponents in the box |v - measured| <= t, the same width variants) for each row; the
smallest t* and the exponent farthest from its measured value are reported for the best rows. t* is a distance in
exponent units, not an error bar. Level A only (Ap, Am, beta, rp, ra, sg); delta is reported separately.
