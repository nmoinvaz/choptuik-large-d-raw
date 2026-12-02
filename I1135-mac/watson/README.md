# I1135-mac/watson: Proposition 4's step (ii), Watson's lemma, in Lean (row 8), its independent check and review logs

Machine: Nathan's Mac (Apple silicon), Mathlib v4.34.1, LEAN_NUM_THREADS=2, nice 10; Python 3.14.7 from venv-314 with
mpmath 1.3.0.

Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1135

Code: `lean/DSS/Proposition4Watson.lean` (and the headers of Proposition4.lean, Proposition4Euler.lean and
Proposition4Rate.lean) at 17777869, `lean/review/Axioms1135zf.lean` and `lean/review/MustFail1135zf.lean` at bbb0cc52,
proof/FORMAL.md and lean/README.md at 812fb888, all of choptuik-large-d, branch wip/i1135-lean-paper.

| file | command (from lean/ unless noted) | exit |
| --- | --- | --- |
| `build.log` | `lake build DSS` with Proposition4Watson.lean, before the three headers changed | 0 |
| `build2.log` | `lake build DSS` at 17777869 (the headers changed) | 0 |
| `check.log` | `python3 check_watson.py` (from this folder, 40 digits): (1) `laplace_cpow`, `laplace_rpow`; (2) H's Taylor coefficients on two radii, H_0 = 2^(s/2), Σ H_m t^m = H(t); (3) `watson`, `step_ii` by quadrature; (4) `y_watson` from mpmath's `hyp2f1`; (5) the 22 MustFail statements are false at their docstrings' points (`check.time`: 4.85 s) | 0 |
| `check_first.log` | the first run, with a criterion replaced since (see below) | 1 |
| `check_gamma.log` | `python3 check_watson.py --mutate=gamma` (Γ(m + β + 1) in place of Γ(m + β); (1), (3), (4) must fail) | 1 |
| `check_pow.log` | `python3 check_watson.py --mutate=pow` (ε^(m+β−1) in place of ε^(m+β); (1), (3), (4) must fail) | 1 |
| `check_two.log` | `python3 check_watson.py --mutate=two` (the sum without its factor 2; (3) and (4) must fail) | 1 |
| `check_wit.log` | `python3 check_watson.py --mutate=wit` (each mutated statement judged by its true statement's test; (5) must fail, all 22) | 1 |
| `diag_margin.log` | `python3 diag_margin.py` (from this folder): the tightest margin of (3), at s = −0.5 + 0.7i, N = 3, against its second-order prediction, at ε = 0.005, 0.0025, 0.00125; and r and d at s = 1.3i, N = 4, the first criterion's failure, at ε = 0.02 to 0.0025 | 0 |
| `axioms.log` | `lake env lean review/Axioms1135zf.lean` (25 declarations, propext, Classical.choice, Quot.sound) | 0 |
| `mustfail.log` | `lake env lean review/MustFail1135zf.lean` (26 errors, as required) | 1 |
| `perbreak.log` | `python3 scratch1135/rj/perbreak.py zf scratch1135/watson/mustfail.log` (each of 22 breaks has an error; none has only name errors or a timeout) | 0 |
| `mustfail_drop.log` | `mustfail.log` without the error lines of the break `wrong_re_beta` (control input) | |
| `perbreak_mut_drop.log` | `perbreak.py zf scratch1135/watson/mustfail_drop.log` (that break has no error; must fail) | 1 |
| `build_ci.log` | `lake build DSS` at 812fb888, before `ci_review.py` | 0 |
| `ci.log` | `python3 review/ci_review.py` at 812fb888 (71 review files pass, 139 controls caught; `ci.time`: 355 s, 2026-12-02 13:32 UTC) | 0 |
| `cn.log` | `python3 check_numbers.py --selftest` (repository root; 2262 of 2262 checks pass, and the selftest rejects every shifted value) | 0 |

`check_watson.py` runs no Lean. The H_m are trapezoidal Cauchy integrals on |t| = 0.4 and 0.6, not a power series from
Mathlib's analyticity; every integral is a tanh-sinh quadrature at 40 digits, with no split at a radius δ and no
dominated convergence; ₂F₁ is mpmath's `hyp2f1` and Γ is mpmath's `gamma`. Shared with the Lean proof: the definitions
of G, H, q, w, κ(ε), P and the τ integrand, and the principal branch of every power and logarithm.

Results (numerical evidence). Part 1: largest relative difference 2.61e-41 (15 points). Part 2: the two radii agree to
9.43e-31 (|ΔH_m| 0.6^m, m < 60), and Σ H_m t^m matches H(t) to 2.23e-41. Parts 3 and 4, for N = 0..5 at s = 1.3i,
−0.5 + 0.7i and iω_∞ (ω_∞ = 3.82213590), x = 0.6: the remainder over ε^(N+β) is 2H_NΓ(N + β) to a relative 0.05418
at most at ε = 0.005, and that deviation is the next term's share |L_(N+1)/L_N|ε to 5% (largest ratio less 1: 0.0499,
from the printed digits; 0.0494015 in `diag_margin.log`). The two forms of the integral, by quadrature and from hyp2f1,
agree to 2.74e-41. The thresholds are 1e-20 (1e-18 for the series sum) and the stated 0.1 and 5%.

The tightest margin, 0.0494 against 5% at s = −0.5 + 0.7i, N = 3, is the second-order term: there |L_5/L_4| is large
(|L_4| = 0.248 against |L_5| = 2.71), and d/pred − 1 follows Re(L_5/L_4)ε, 0.0499888, 0.0249944 and 0.0124972 at
ε = 0.005, 0.0025 and 0.00125, against 0.0494015, 0.0248487 and 0.0124609 measured (`diag_margin.log`). The check's
thresholds were not changed.

`mkaxioms1135zf.py` and `mkmustfail1135zf.py` write the two review files (`python3 scratch1135/watson/mkmustfail1135zf.py
26` from lean/). Failures on the way: the first criterion of parts 3 and 4, that r_N/|L_N| is closer to 1 at ε = 0.005
than at 0.02, failed at s = 1.3i, N = 4 (r = 5.80008, 5.79324, 5.79647 against |L| = 5.80414; `check_first.log`).
The next term turns with the phase ε^(i Im β) against L_N, so |c_N| − |L_N| need not shrink monotonically while the
complex deviation d_N halves with ε (0.03731, 0.01869, 0.009346, 0.004673 there at ε = 0.02 to 0.0025, against
the next term's share 0.03738, 0.01869, 0.009345, 0.004673; `diag_margin.log`). It was replaced by the complex
criterion above, which is stricter. The witness label of the first log range, (10⁻ᵏ, 1), did not match its first
range, (10⁻⁵, 10⁻⁴); the ranges now run from 10⁻ᵏ to 1.
