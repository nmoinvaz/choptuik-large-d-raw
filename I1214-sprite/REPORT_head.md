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

   The three predicted values would be alpha = beta - 1/2 = 0.287, delta/2 = 0.300, Ap = 0.344, Am = 0.333: a spread of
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
   3.045 to 3.033, last-three local slopes within 0.003): |p| eps^0.435, |m| eps^0.417, a - 1 eps^0.500, e eps^0.627.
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
   G p and c p are active at all four peaks and the x-derivative terms at three. No term is down by a factor 10 at eps = 0.045.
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
| E1 comparison | `python compare_ext.py` (relation only, vacuous: `compare_ext_relonly.log`); `python compare_ext2.py`; `python compare_ext3.py` | `compare_ext2.log`, `compare_ext3.log` | 4 min, 2 min |

Equations used: `hp/src/model.rs` lines 7 to 10 (the same four as `solver/dss.py` and `lib1204.Marcher.rhs`), with u = p + m:

```
x (x - c) p_x + omega x p_th = G p - c p + (n/2) c u        G = x c_x = eps c (a^2 - 1)
x (x + c) m_x + omega x m_th = -G m + c m - (n/2) c u
2 x a_x = a e - eps a (a^2 - 1)
sum / difference:  x^2 u_x - c x v_x + omega x u_th = -c (1 - eps (a^2 - 1)) v ;  x^2 v_x - c x u_x + omega x v_th = eps c a^2 u   (v = p - m)
```

The difference equation shows the single place where eps a^2 enters the field equations: `eps c a^2 u`. It is the only coupling of the metric to the scalar's u.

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
5. `step3.md`: "the a-peak is where ... the p- and a-equations are in different regimes" is confirmed (item 9), and so are the equation residual and `e = eps (a^2 - 1)` at the a peak (reproduced by `terms.py`: A1/A2 = -0.01 to 0.00 at the a peaks).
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

