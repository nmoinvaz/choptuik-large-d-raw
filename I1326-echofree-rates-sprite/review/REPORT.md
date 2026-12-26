# Report: independent review of the theorem on the rates without an echo (#1326)

Started 2026-12-26 17:35 UTC, report 18:05 UTC (`date -u`). Branch `wip/echofree-formula-review` from 185e664b0.

## Verdict

**The note may say "proved by hand, read by one independent reader", with one added sentence: step 3's uniform remainder
estimate is outlined, not proved.** No wrong step. One gap in the argument (finding 1). Five wording repairs. The theorem
also holds numerically in a test with none of the author's code (below).

## Commits (patches in ~/outformularev/patches/, 3 files)

- b784f638d no_echo_formula_review: residues and free-even-power fit
- 66ff55bb4 no_echo_formula_review: phase test by integrating f_c and f_1
- c0b2f907b notes: review of the formula for the rates without an echo (#1326)  (adds notes/NO_ECHO_FORMULA_review.md, 120 lines,
  solver/newmath/no_echo_formula_review.{py,csv}; `make_doc_index.py write` touched SOFTWARE.md and notes/README.md)

## Findings, ranked (full text in notes/NO_ECHO_FORMULA_review.md)

Wrong step: none.
Gap: (1) step 3: f_1 = sum r^-m phi_m + O(r^-N |y|^N) up to |y| = 2 r^a, and phi_m being f_1's coefficient (Theorem A step 5 does
only m = 0), are stated, not shown. Repair by the contraction argument of Theorem A step 2 on f_1 minus the truncated sum.
Wording: (2) say why the relative error of delta is controlled (it is, through M = int F_f(f_1 + s delta) ds, which has absolute
errors; and Im phi_0(i eta) != 0 for all eta >= eta_R from Lemma 2 at every omega_0 < -2R); (3) zeta_0 is not on Theorem A's
horizontal path (Im omega(zeta_0) ~ eta^3/(3r)); (4) the proof gives O(r^(1/2-N)), not O(r^-N); (5) Lemma 1 item 3: distance in the plane
vs difference in f at the same zeta, factor 1 + O(y); (6) state the sheet of phi_m(-y) for y in the upper half plane.
The note's own statement that parity and check "take one to three minutes" is not mine (12 s and 4 s here).

## Commands, exit codes, decisive lines

Author's (from solver/newmath, `no_echo_phase.py`, logs ~/outformularev/author_out/):

| command | exit | decisive line |
|---|---|---|
| saddle | 0 | 60 orders, 0 differ: PASS |
| saddle --mutate=residue | 1 | 60 orders, 1 differ: FAIL |
| fit | 0 | even powers t^0..t^6 at most 1.8e-28; PASS |
| fit --mutate=even | 1 | FAIL |
| parity | 0 | at r = infinity -0.5 pi; PASS |
| parity --mutate=axis | 1 | FAIL |
| check | 0 | number 200: Phi/pi is 4.1e-46 from 199; PASS |
| check --mutate=tip | 1 | number 200: 2.5e-09 from 199; FAIL |

Mine (`python3 solver/newmath/no_echo_formula_review.py PART`, logs ~/outformularev/final/):

| command | exit | decisive line |
|---|---|---|
| residues | 0 | 15 orders, 0 differ: PASS (residues 2, -2, 8, -40 ... 43818024960 = series of 2/t^2 - lam/2; slope of f-hat at infinity -t^2/4) |
| residues --mutate=residue / pole / slope | 1 / 1 / 1 | FAIL |
| fit | 0 | even t^0, t^2, t^4, t^6: -5e-26, -5e-22, -8e-19, -4e-16 (fit noise, grows with the power); planted 1e-9 t^2 found; PASS |
| fit --mutate=even / noplant | 1 / 1 | FAIL |
| phase | 0 | r = 8..16: r*x equals r*(-sum beta_k t^k / 2) to 1e-12 (r = 8) and 3e-16 (r = 16); gamma_1/pi = -0.9102696 from the last three, for -beta_1 = -0.9102722; PASS |
| phase --mutate=sign / lower | 1 / 1 | FAIL |

Also run from the root and exit 0: `wrap_prose.py --since 185e664b0`, `proof_status_lint.py`, `check_links.py`, `make_doc_index.py check`
(after `write`), `check_csv_makers.py`, and `check_la_sites.py` in solver/proof.

## What the error bars are

- gamma_1: -0.9102696 is an extrapolation in 1/r^2 (three terms, r = 12, 14, 16), so its error is the truncation of that extrapolation,
  3e-6 against beta_1. Not an enclosure.
- The agreement at r = 8..16 (1e-12 to 3e-16) is not an error bar of the theorem: it is the size of the beta series' stop (beta_1..beta_11)
  plus my f_1's start error (Im f_1 / |f_c - f_1| about 1e-15 at r = 8, 1e-22 at r = 10).
- The fit's even coefficients are the fit's resolution at each power (the planted term is a linear solve, so it shows the code path only).

## Not done

- No bound on truncations (numerical, as the note says). Did not recompute solution 100,000 or the accuracy table beyond
  solutions 3, 100, 200 (their rows agree).
- Did not test the parity at eta = 20 with my own integrators (the author's `parity` does, and the generic-r phase test above covers the
  consequence); did not prove finding 1.
- The data I fit (`no_echo_rates.csv`, `no_echo_beta.csv`) are the author's. Independent: the code. Shared with the author: python-flint, equation (1).

## Anything wrong in the notes

Nothing in the equations. The note's `parity`/`check` run times (1 to 3 minutes) differ from mine (12 s, 4 s on 8 idle cores).
The Theorem line "not yet read by anybody else" needs updating after this review.

## Proposed findings row (status: numerical evidence)

F13xx | 2026-12-26 | An independent review finds no wrong step in the by-hand proof that 4/t^2 + t^2/2 - 3/2 = 2(m + 2) + odd powers of t at D = infinity; the inner remainder (step 3) is only outlined. Integrating f_c and f_1 at r = 8 to 16 gives an angle equal to the beta series to 3e-16 at r = 16. | proved by hand (one step outlined); numerical evidence | D infinity | #1326

## Proposed issue comment (#1326)

Review of NO_ECHO_FORMULA.md (commit 185e664b0) by a reader who wrote none of it: no wrong step. Lemma 1 reproduced from (1) in exact
fractions (15 orders: G_k polynomial, M_k = O(1/zeta), residues sum to 2/t^2 - lam/2, f-hat leaves the rest point at slope -t^2/4). One gap:
step 3's uniform remainder of the inner expansion is outlined, not shown; the repair is the contraction argument of Theorem A step 2.
Five wording repairs. Direct test: f_c and f_1 integrated at r = 8 to 16, angle equals the beta series to 1e-12 (r = 8) and 3e-16
(r = 16), gamma_1/pi = -0.91027 (extrapolated, +-3e-6). Free-even fit of the stored rates: even coefficients at most 4e-16 (t^6), 5e-22 (t^2).
The note may say "proved by hand, read by one independent reader" if it adds that step 3's remainder is outlined. Files: notes/NO_ECHO_FORMULA_review.md,
solver/newmath/no_echo_formula_review.py.
