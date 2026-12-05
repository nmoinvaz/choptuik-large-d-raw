# #1214: which terms balance as D -> 3 (dominant-balance reading of #1204)

Status: draft. The sections "Pre-registered rules" and "Pre-registered list of balances" below were written
before the run they govern (clock: `date -u` 2026-12-05 17:03 start). Results are appended after them.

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
