# I1135-mac/kappa: Lemma B5.1 (3)–(4) and the matching factor κ in Lean (row 13), its independent check and review logs

Machine: Nathan's Mac (Apple silicon), Mathlib v4.34.1, LEAN_NUM_THREADS=2, nice 10; Python 3.14.7 from venv-314 with
mpmath 1.3.0.

Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1135

Code: `lean/DSS/LemmaB51Kappa.lean` (and the header of `lean/DSS/LemmaB51.lean`), `lean/review/Axioms1135z.lean` and
`lean/review/MustFail1135z.lean` of choptuik-large-d, branch wip/i1135-lean-paper: the Lean file at 2e100ae1, the
review files at 68a4bc91, proof/FORMAL.md and lean/README.md at 2286b6f8.

| file | command (from lean/ unless noted) | exit |
| --- | --- | --- |
| `check.log` | `python3 check_kappa.py` (from `lean/scratch1135/kappa/`): (1) eq:transportsol's integral against its closed form at 12 points; (2) the fast mode continued by quadrature along polygonal paths to x = √n ξ, both half planes, 48 points, against Y_in κ^± with the Lean bound on r; (3) the 38 MustFail statements are false at their docstrings' points; (4) \|ξ\| > 1, numerical evidence only | 0 |
| `mut_stokes.log` | `python3 check_kappa.py --mutate=stokes` (κ without e^{∓πμω}; (2) must fail) | 1 |
| `mut_grav.log` | `python3 check_kappa.py --mutate=grav` (e^{±iπ⟨F²⟩} in place of e^{∓iπ⟨F²⟩}; (2) must fail) | 1 |
| `mut_nexp.log` | `python3 check_kappa.py --mutate=nexp` (n^{⟨F²⟩ + iμω}; (2) must fail) | 1 |
| `mut_half.log` | `python3 check_kappa.py --mutate=half` (κ without e^{∓inπ/2}; (2) must fail) | 1 |
| `mut_gauge.log` | `python3 check_kappa.py --mutate=gauge` (Π with the opposite sign; (1) must fail) | 1 |
| `mut_wit.log` | `python3 check_kappa.py --mutate=wit` (the true statements in place of the mutated ones; (3) must fail) | 1 |
| `build_mod.log` | `lake build DSS.LemmaB51Kappa` | 0 |
| `build.log` | `lake build DSS` | 0 |
| `axioms.log` | `lake env lean review/Axioms1135z.lean` (44 declarations, propext, Classical.choice, Quot.sound) | 0 |
| `mustfail.log` | `lake env lean review/MustFail1135z.lean` (45 errors, as required) | 1 |
| `perbreak.log` | `python3 scratch1135/rj/perbreak.py z scratch1135/kappa/mustfail.log` (each of 38 breaks has an error; none unknown-name or timeout) | 0 |
| `mustfail_drop.log` | `mustfail.log` without the error lines of its first break (control input) | |
| `perbreak_mut_drop.log` | `perbreak.py z scratch1135/kappa/mustfail_drop.log` (the first break has no error; must fail) | 1 |
| `ci.log` | `python3 review/ci_review.py` (all review files and their controls; `ci.time`) | 0 |
| `cn.log` | `python3 check_numbers.py --selftest` (repository root) | 0 |

`check_kappa.py` runs no Lean. Shared with the Lean proof: the paper's formulas (eq:Phi, eq:transportsol, δm/δp,
eq:kappa, eq:label) and the bound's form. The continuation is done by quadrature of Φ′, of (ln(1 − x²))′ and of
eq:transportsol's integrand along each path, not by the closed forms `Gy`, `Gs` of the Lean file; the test field is
F = 2.72 sin φ + 0.22 sin 3φ. Part 2's largest |r| / bound is 0.4005. `witnesses_kappa.py` (part 3) and
`large_xi_kappa.py` (part 4) are run by `check_kappa.py`. Part 3 evaluates each mutated statement at 40 digits and
passes when its hypotheses hold and its conclusion fails.

Part 4, at n = 1001.5, μ = 1, ω = 3.82, arg ξ = 0.7, |c| = 4.69141: |r|·n|z| falls from 8.985 at |ξ| = 0.25 to 4.692 at
|ξ| = 16, while |r|·n|z|² grows from 0.5616 to 1201. So eq:kappa's O(1/(n|z|²)) holds for |z| ≲ 1 and the error is
O(1/(n|z|)) past it; the leading part −c/(nz) − 1/(4nz²) carries r to a relative 8.17e-6 at |ξ| = 16.

`mkaxioms1135z.py` and `mkmustfail1135z.py` write the two review files (`python3 scratch1135/kappa/mkmustfail1135z.py N`
from lean/, N the error count of its header). Part 3 found two wrong docstrings in the first MustFail file (the bound
named for `kappa_core`, and the formula of `Gs` at n = 1); both were corrected before the counts were taken.
