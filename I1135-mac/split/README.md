# I1135-mac/split: the one-step model's r_j is rint in Lean (row 21), its independent check and review logs

Machine: Nathan's Mac (Apple silicon), Mathlib v4.34.1, LEAN_NUM_THREADS=2, nice 10; Python 3.14.7 from venv-314 with
mpmath 1.3.0, sympy 1.14.0 and python-flint 0.9.0 (FLINT 3.6.0).

Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1135

Code: `lean/DSS/Route3Split.lean` of choptuik-large-d, branch wip/i1135-lean-paper, commits 28062c47, 1fddad15,
ae7aa07b, 319523d4 and 4b281add (on main 9e51c190); `lean/review/Axioms1135zc.lean` and `lean/review/MustFail1135zc.lean`
at 6884c8c7; proof/FORMAL.md and lean/README.md at a8d06962.

| file | command (from lean/ unless noted) | exit |
| --- | --- | --- |
| `check.log` | `python3 split_check.py` (from lean/scratch1135/split of the worktree): (1) the model's ΔR_j/K_ν against `route3_cancel.dr_builder`, 24 cases; (2) the four split forms against ΔR_j/K_ν, 24 cases; (3) Cg against `route3_cancel.tail()`, 24 cases; (4) hC, hW and the tail bound, 3 cases; (5) the 37 MustFail statements are false at their docstrings' points | 0 |
| `mut_far.log` | `python3 split_check.py --mutate=far` (split_terms without the far-end terms; (2) must fail) | 1 |
| `mut_ok.log` | `python3 split_check.py --mutate=ok` (every product kept; (1) must fail) | 1 |
| `mut_rint.log` | `python3 split_check.py --mutate=rint` (bI's interior sums from i = 4; (2) must fail) | 1 |
| `mut_cg.log` | `python3 split_check.py --mutate=cg` (Cg's near term grouped by the input p in place of r; (2) and (3) must fail) | 1 |
| `mut_wit_run1.log` | `python3 split_check.py --mutate=wit`, first run: `wrong_triple` passed (part 5 1/37) | 1 |
| `mut_wit.log` | `python3 split_check.py --mutate=wit` (the true statements in place of the mutated ones; (5) must fail, 0/37) | 1 |
| `build.log` | `lake build DSS` | 0 |
| `axioms.log` | `lake env lean review/Axioms1135zc.lean` (40 declarations, propext, Classical.choice, Quot.sound) | 0 |
| `mustfail.log` | `lake env lean review/MustFail1135zc.lean` (45 errors, as required) | 1 |
| `perbreak.log` | `python3 scratch1135/rj/perbreak.py zc scratch1135/split/mustfail.log` (each of 37 breaks has an error; none has only unknown-name errors or a timeout) | 0 |
| `mustfail_drop.log` | `mustfail.log` without the error line of its first break (control input) | |
| `perbreak_mut_drop.log` | `perbreak.py zc scratch1135/split/mustfail_drop.log` (the first break, `wrong_al_eq`, has no error; must fail) | 1 |
| `build_ci.log` | `lake build DSS` at a8d06962, before `ci_review.py` | 0 |
| `ci.log` | `python3 review/ci_review.py` at a8d06962 (65 review files pass, 128 controls caught; `ci.time`: 343 s) | 0 |
| `cn.log` | `python3 check_numbers.py --selftest` (repository root; 2262 of 2262) | 0 |

`split_check.py` runs no Lean. It transcribes the Lean model (the inputs M3 μ p with amplitudes −i, i, p; d3, Ss, Sd,
E, R, dpsi, ΔR_j/K_ν, rintM, Cg and the split forms) in mpmath at 60 digits. Part 1 compares the model's ΔR_j/K_ν with
`solver/proof/route3_cancel.py`'s `dr_builder` (its own order-3 recursion, python-flint balls at 256 bits) at ν = 3, 4,
5, 7, each μ ∈ {ν − 2, ν, ν + 2}, ω = ω_phys and 0.3 ω_phys, j = 2, 3, 4, 5, 7, 10, 17, 25, 40. Part 2 evaluates
split_terms, split_family, split_index and split_M3 (with Route3Interior's rint) at the same points against ΔR_j/K_ν.
Part 3 compares Cg per input with `route3_cancel.tail()`'s C_λ (sympy, ν symbolic, as `route3_bound.py`'s `families()`
calls it) and checks that the coefficients of Cg_minus and Cg_plus vanish. Part 4 evaluates hC (P6_route3.md 10.2's
S_λ), hW (B6's W at j₀) and |ΔR_j/K_ν| ≤ C_μ|p|ν/j² at ω_phys, odd ν = 3..11, j₀ = max(2ν, 10) ≤ j ≤ 80 (numerical
evidence at these points; the Lean derives the bound from hC and hW). Shared with the Lean proof: the model's
definitions as transcribed by hand from `DSS/Route3Split.lean`, `Route3Cancel.lean`, `Route3Interior.lean` and
`Route3Tail.lean`. Not shared: `order3` and `dr_builder` (part 1), `tail()` (part 3) and the S_λ of §10.2 (part 4),
which `route3_bound.py` certifies and the Lean takes as hypotheses.

Results: part 1's largest relative gap is 1.56e-55 (pass < 1e-30). Part 2's is the same 1.56e-55, and at most points
parts 1 and 2 show the same gap, so it lies in the 60-digit evaluation of ΔR_j/K_ν, the reference of both. Part 3's
largest gap is 3.68e-59, and the coefficients of Cg_minus and Cg_plus are exactly 0. Part 4's largest ratios over
μ = ν − 2, ν, ν + 2 are 0.97124 (|Cg|/hC), 0.99982 (ν‖ρ^{+1}‖/W) and 0.01619 (|ΔR_j/K_ν| over the bound). At j = 1,
outside the theorems' range, ΔR_j/K_ν and split_terms differ (printed, not tested).

Failures, in order. (1) The first transcription divided by zero at j = 1; it now divides as Lean does (x/0 = 0).
(2) The first `weight_pm` break, |s| ≤ 1 in place of |s| = 1, was not false at its witness (s = 0); the break is now
|s| = 2, false at ν = 3, j = 10, s = 2, where hW holds and 9‖ρ²₁₀‖ = 0.143641 exceeds 3W = 0.0014187. (3) Under
`--mutate=wit` the first run passed `wrong_triple` (`mut_wit_run1.log`), because `far()` returned a Python float that
hid the mutated sign; near, far and single now return mpc, and the rerun fails all 37 (`mut_wit.log`). No threshold
was changed.

`mkaxioms1135zc.py` and `mkmustfail1135zc.py` write the two review files (`python3 scratch1135/split/mkmustfail1135zc.py
45` from lean/).
