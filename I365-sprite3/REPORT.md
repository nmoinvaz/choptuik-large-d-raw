# REPORT: review of P6_scope.md §9.3 (#365), branch wip/i365-review93
Start 2026-12-22 02:16 UTC, end 02:32 UTC (clock reading).

## Verdict
§9.3 is not yet precise and complete enough to close #365 as "a precise reduction to named open problems". The chain
B1–B7 and the obstacles (items 3, 4, 7) are right. Wrong or undefined as written: (1) the Target says "exactly when S
vanishes" (finite n needs S + R_n = 0); (2) the multiplier space is undefined, and "its dual" cannot be the target of
an isomorphism from the separable X_σ × R; (3) item 7's "1/n correction small in operator norm" is false at the same σ
(relative size O(mu²ω²/n); the outer series carries 2 θ-derivatives per order), a fourth open problem; "item 7 is (★)"
is wrong, (★) is item 8's input; (4) item 4's label shift is πω on the Stokes line, not πω/2, and B8 does not pay it as
a strip; (5) Lemmas L and P, (H8) and the exact transport are used but not listed. Item 8 is stale (A(7) is certified).
No circular dependence found. With the corrected sentences in notes/P6_REVIEW_93.md the reduction can close #365.

## Commits (git format-patch in ~/out365r/patches/)
- b0a0770d review_365: count theta-derivatives per order of the outer expansion
- 12a85bb1 review_365: check Lemma B2 without the truncation, and the arc weights
- (amended) notes: review the reduction in P6_scope.md section 9.3  (note, SOFTWARE.md and notes/README.md index)

## Commands (exit; decisive line)
- largeD_expand.py 4: 0 (129 s)
- outer_derivatives.py --order 4: 0; "all checks hold", D_k 2k, S_k 2k-1 derivatives to k = 4
- outer_derivatives.py --order 3 --mutate=w0: 1 (13 FAIL); --mutate=claim: 1 (7 FAIL)
- b2_untruncated.py: 0; M = 3 spectrum 18 = 4+5+9 matches, dev 4.4e-30; strip spectral radius 0.3806 vs 0.1 cosh 2 = 0.3762
- b2_untruncated.py --mutate=theta_n / sign / realline: 1, 1, 1
- arc_weight.py: 0; anti-Stokes pi/4, Im label -6.0038; outer label 12.008 on the Stokes line
- arc_weight.py --mutate=anti / label: 1, 1
- wrap_prose.py --since origin/main: 0; proof_status_lint.py: 0; check_links.py: 0 (1628 links); make_doc_index.py check: 0;
  solver/proof/check_la_sites.py: 0 (after rewriting the scripts without numpy)

## Not done
- Neither Xie-Tanveer paper opened (no copy found). Statements about ARMA/CPAM are LIT_REVIEW.md §6.2's, unchecked.
- No SVG of the dependency diagram (ASCII only; headless agent, nothing to open).
- Whether B8's kernel localisation avoids the strip cost; whether the full outer series is Gevrey-1 in X_σ'. Open.
- Lean files and the Krawczyk certificates were not re-run.

## Wrong or stale in the notes (reported, not fixed)
- P6_scope.md lines 85-86 and 932: A(M=7) shown as not done / absent; it is certified (§8, F810).
- P6_scope.md line 53 "multipliers in its dual" vs B_tail.md line 275 "dual weights e^{-π|ν|ω/2}": different spaces.
- P6_scope.md lines 919-920 understate untruncated non-resonance (C_selection.md §12 proves it at leading order).
- PROOF.md B.6 quotients two symmetries, C_selection.md counts one.

## Proposed findings row
| F8xx | 2026-12-22 | #365: review of P6_scope §9.3 finds the Target misstated (S + R_n, not S), the multiplier space undefined, item 7's smallness claim false in X_σ (2 θ-derivatives per order of the outer series, checked to order 4), and item 4's label shift πω, not πω/2, on the Stokes line; Lemma B2 does not use the truncation. | conjecture | review, sympy | #365 |
(Status word: the review's own claims are *checked symbolically* for the derivative count and B2; the reduction stays a *conjecture*.)

## Proposed issue comment
Review of P6_scope.md §9.3 is in notes/P6_REVIEW_93.md (branch wip/i365-review93). Verdict: not yet closable as
written. The chain and the open problems 3, 4, 7 stand, but (1) the Target should read S + R_n = 0, (2) the multiplier
space W_σ must be defined (weighted ℓ¹ after the Γ-normalisation, not the dual of X_σ), (3) item 7's 1/n correction is
not small in operator norm at fixed σ (two θ-derivatives per order, `outer_derivatives.py`, to order 4), which adds a
fourth open problem, (4) item 4's shift is πω on the Stokes line, (5) Lemmas L, P, (H8) and the exact transport are
unlisted, (6) item 8 omits A(7). Settled: each order costs two θ-derivatives; Lemma B2 does not use the truncation
(`b2_untruncated.py`). §9.1's weight πω/2 = 6.004 checks (`arc_weight.py`). Neither Xie-Tanveer paper could be opened.
