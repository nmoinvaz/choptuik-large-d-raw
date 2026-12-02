# I1135-mac/darboux: Proposition 4's step (iii), Darboux's theorem, in Lean (row 8), its independent check and review logs

Machine: Nathan's Mac (Apple silicon), Mathlib v4.34.1, LEAN_NUM_THREADS=2, nice 10; Python 3.14.7 from venv-314 with
mpmath 1.3.0.

Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1135

Code: `lean/DSS/DarbouxCoeff.lean` at feb6e4f9 and `lean/DSS/DarbouxH.lean` at 4e1dd821, `lean/review/Axioms1135zp.lean`,
`MustFail1135zp.lean` and `MustFail1135zq.lean` at d126a6c4, proof/FORMAL.md, lean/README.md and the headers of
Proposition4.lean, Proposition4Euler.lean and Proposition4Watson.lean at dda30c06, the review list of lean/README.md at
c2ac9f19, all of choptuik-large-d, branch wip/i1135-lean-paper. The runs used the same files before two rebases: the
review files ran (2026-12-02 20:53–20:59 UTC) before they were committed and the branch moved from 9d119f0d onto
8d1ab79c, and `lake build DSS` and `ci_review.py` ran at 19dda095 (21:09–21:57 UTC) before the branch moved onto
5e761f4b. Neither rebase changed a file under lean/ or proof/ (`git diff 19dda095 c2ac9f19 -- lean proof` is empty).

| file | command (from lean/ unless noted) | exit |
| --- | --- | --- |
| `check_darboux.log` | `python3 check_darboux.py --lean=<checkout>/lean` (from this folder, 90 digits; `run_check.sh`): (1) `darboux` planted; (2) the constants `hcl` against Hg((1 − ε)τ_ℓ)ε^α; (3) `step_iii`, H_m to m = 200 at 90 and 110 digits; (4) `step_iii_paper`; (5) the 76 MustFail statements are false at their docstrings' points (`check_darboux.time`: 8.74 s) | 0 |
| `check_darboux_drop.log` | `--mutate=drop` (the ℓ = −1 term, and b's term in (1), left out; (1), (3), (4) must fail): 15 failures, parts 1, 3, 4, 5 | 1 |
| `check_darboux_shift.log` | `--mutate=shift` (Ring.choose(α + m, m) in place of Ring.choose(α + m − 1, m); (1), (3), (4) must fail): 17 failures, parts 1, 3, 4, 5 | 1 |
| `check_darboux_branch.log` | `--mutate=branch` (e^(2πiα)h₀ in place of h₀; (1)–(4) must fail): 22 failures, parts 1–5 | 1 |
| `check_darboux_wit.log` | `--mutate=wit` (each mutated statement judged by its true statement's test; (5) must fail): 76 failures, part 5 | 1 |
| `run_check.log` | the five exits above, from `run_check.sh` | |
| `build_dss.log` | `lake build DSS` with the files of b8dc99cb, before the review files (`run_review.sh`, `run_review.log`) | 0 |
| `Axioms1135zp.log` | `lake env lean review/Axioms1135zp.lean` (79 declarations, propext, Classical.choice, Quot.sound; `Axioms1135zp.time`: 96 s) | 0 |
| `axcheck.log` | `python3 scratch1135/darboux/axcheck.py review/Axioms1135zp.lean Axioms1135zp.log` (79 #print lines, 79 with the three axioms, none outside them, no errors) | 0 |
| `Axioms1135zp_ctl.log` | `Axioms1135zp.log` with sorryAx planted in the line of `norm_A_eq` (control input) | |
| `axcheck_ctl.log` | `axcheck.py` on `Axioms1135zp_ctl.log` (names `norm_A_eq`; must fail) | 1 |
| `MustFail1135zp.log` | `lake env lean review/MustFail1135zp.lean` (52 errors, as required; `run_mf2.sh`, `run_mf2.log`) | 1 |
| `MustFail1135zq.log` | `lake env lean review/MustFail1135zq.lean` (31 errors, as required) | 1 |
| `perbreak_zp.log` | `python3 scratch1135/darboux/perbreak.py zp MustFail1135zp.log` (each of 47 breaks has an error; none has only name errors or a timeout; no error outside a break) | 0 |
| `perbreak_zq.log` | `perbreak.py zq MustFail1135zq.log` (each of 29 breaks has an error, as above) | 0 |
| `MustFail1135zp_drop.log`, `MustFail1135zq_drop.log` | the two logs without the error line of the breaks `Dec.wrong_bin` and `wrong_uniq` (control inputs) | |
| `perbreak_zp_drop.log`, `perbreak_zq_drop.log` | `perbreak.py` on the two control inputs (each names its break as without an error; must fail) | 1, 1 |
| `build.log` | `lake build DSS` at 19dda095, before `ci_review.py` (`run_ci.sh`, `run_ci.log`) | 0 |
| `ci_review.log` | `python3 review/ci_review.py` at 19dda095 (88 review files pass, 179 controls caught: "all review files pass and every control is caught") | 0 |
| `cn.log` | `python3 check_numbers.py --selftest` (repository root; 2262 of 2262 checks pass, and the selftest rejects every shifted value) | 0 |

`mkaxioms1135zp.py` and `mkmustfail1135zp.py` wrote the review files. The MustFail logs are from `run_mf2.sh`, a rerun
after the files were regenerated, so the review's first timings (`run_review.sh`) are not kept for them.

`check_darboux.py` runs no Lean; it reads the two MustFail files only to match its witnesses to their breaks. In (1)
the coefficients come from Cauchy products of the three series; in (3) the H_m come from series arithmetic at 90 and
110 digits (e^(−2t), q, w, their logarithms by ∫f′/f, then exp), not from Mathlib's power series. Γ is mpmath's
`gamma`. Shared with the Lean proof: the definitions of Hg, `hcl`, τ, Φ, w, q, `dslope` and `wq` as transcribed, and
the principal branches of log and powers (mpmath's arg in (−π, π], as Mathlib's). Not shared: the series arithmetic,
mpmath's Γ, and every step of the proof (the λ, μ identity, the decay classes, the boundary sums).

Results (numerical evidence). The criterion of (1), (3) and (4), fixed before the run: max ρ over m ∈ [100, 200] is
less than 2 max ρ over m ∈ [25, 50], where ρ_m is the remainder times R^m m^(2 − Re α). A remainder of the stated order
keeps ρ bounded, and one larger by a factor m grows by about 4 between the windows.

| part 1, E = e^(t/3)/(1 − t/3) | max ρ on [100, 200] | on [25, 50] |
| --- | --- | --- |
| a = 1, b = i, α = 0.5 | 0.504461 | 0.511926 |
| a = 1, b = i, α = 0.3 + 0.4i | 1.41097 | 1.4546 |
| a = 2e^(0.3i), b = 2e^(2.5i), α = 0.5 | 2.02998 | 2.1373 |
| a = 2e^(0.3i), b = 2e^(2.5i), α = 0.3 + 0.4i | 4.91382 | 5.34108 |

Part 2: `hcl` against Hg((1 − ε)τ_ℓ)ε^α at ε = 10⁻³⁵, relative gaps 8.98e-35 at most (10 cases).

| part 3, step_iii | 90 against 110 digits | max ρ on [100, 200] | on [25, 50] | \|τ₀\| | \|h₋₁/h₀\| | ℓ = −1 term at m = 200, ρ units |
| --- | --- | --- | --- | --- | --- | --- |
| x = 0.5, s = iω∞ | 1.13e-89 | 4375.03 | 4012.76 | 1.66407 | 7.98e-5 | 5.19 |
| x = 0.5, s = −0.5 + 0.7i | 1.1e-89 | 1.33803 | 1.34881 | 1.66407 | 0.178 | 20.8 |
| x = 0.9, s = iω∞ | 1.34e-88 | 805148 | 891872 | 1.73004 | 2.24e-7 | 1.91 |
| x = 0.9, s = −0.5 + 0.7i | 1.45e-88 | 7.98153 | 8.55321 | 1.73004 | 0.0605 | 43.5 |
| x = 0.5, s = 0 | 1.14e-88 | 0.514018 | 0.511831 | 1.66407 | 1.0 | 41.2 |

The largest ratio of the two windows is 1.09. At s = iω∞ the remainder's constant is large (ρ about 4.4e3 and 8.1e5),
and the ℓ = −1 term is smaller than it until past m = 200, so there the drop mutation is invisible in (3); the other
points and (1) catch it.

| part 4, step_iii_paper | Γ form | identity | max m\|δ\| on [100, 200] | on [25, 50] |
| --- | --- | --- | --- | --- |
| x = 0.5, s = iω∞ | 1.75e-90 | 4.46e-90 | 84287.6 | 79603.4 |
| x = 0.5, s = −0.5 + 0.7i | 1.46e-90 | 1.66e-90 | 6.42175 | 6.50603 |
| x = 0.9, s = iω∞ | 1.75e-90 | 1.02e-88 | 4.24577e7 | 4.97951e7 |
| x = 0.9, s = −0.5 + 0.7i | 1.46e-90 | 1.33e-90 | 18.3509 | 19.7513 |
| x = 0.5, s = 0 | 1.4e-90 | 5.58e-90 | 1.24741 | 1.24472 |

Part 5: all 76 mutated statements are false at their points and the tested names are exactly the files' 76 breaks.

Failures on the way: `axcheck.py`'s first regex missed primed names (`mk_coeff'`), so its count fell short of the
#print lines; it now reads one name per line. `perbreak.py` first keyed breaks by their short names, and
`Dec.wrong_bin` and `Ser.wrong_bin` collided; it now keys them by line, with the namespace. The part-5 witnesses
first held placeholders; they were replaced by literal evaluations at the docstrings' points before the run of record.
