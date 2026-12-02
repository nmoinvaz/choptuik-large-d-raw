# I1135-mac/proj: def:Mmodel's per-product projection in Lean (row 6), its exact check and review logs

Machine: Nathan's Mac (Apple silicon), Mathlib v4.34.1, LEAN_NUM_THREADS=2, nice 10; Python from venv-314 (the check
uses only the standard library).

Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1135

Code: `lean/DSS/Proposition1Proj.lean` (and the header of `lean/DSS/Proposition1.lean`), `lean/review/Axioms1135y.lean`
and `lean/review/MustFail1135y.lean` of choptuik-large-d, branch wip/i1135-lean-paper: the Lean files at fe7ec3cd, the
review files at 7ea11036.

| file | command (from lean/ unless noted) | exit |
| --- | --- | --- |
| `check.log` | `python3 check_proj.py` (from `lean/scratch1135/proj/`): (1) for M = 1, 3, 5, three seeds each, random orders of definite parity: every bracketed product has its result's parity, the residuals with the per-product projection equal those with P_M on every product to order ε⁴, exactly, and are not zero; (2) the 31 MustFail statements are false at their docstrings' points | 0 |
| `mut_mixed.log` | `python3 check_proj.py --mutate=mixed` (an even harmonic e^{2iθ} added to S_1; (1a) and (1b) must fail) | 1 |
| `mut_swap.log` | `python3 check_proj.py --mutate=swap` (the odd projection on the even brackets and the even one on the odd; (1b) must fail) | 1 |
| `mut_edge.log` | `python3 check_proj.py --mutate=edge` (the even projection cut to \|μ\| ≤ M; (1b) must fail) | 1 |
| `mut_e0.log` | `python3 check_proj.py --mutate=e0` (every witness e^{iθ} replaced by 1; (2) must fail) | 1 |
| `build.log` | `lake build DSS` | 0 |
| `axioms.log` | `lake env lean review/Axioms1135y.lean` (34 declarations, propext, Classical.choice, Quot.sound) | 0 |
| `mustfail.log` | `lake env lean review/MustFail1135y.lean` (48 errors, as required) | 1 |
| `perbreak.log` | `python3 scratch1135/rj/perbreak.py y scratch1135/proj/mustfail.log` (each of 31 breaks has an error; none unknown-name or timeout) | 0 |
| `mustfail_drop.log` | `mustfail.log` without its first error line (control input) | |
| `perbreak_mut_drop.log` | `perbreak.py y scratch1135/proj/mustfail_drop.log` (the first break has no error; must fail) | 1 |
| `ci.log` | `python3 review/ci_review.py` at 2286b6f8, the same run as `I1135-mac/kappa/` (all review files and their controls; `ci.time`) | 0 |
| `cn.log` | `python3 check_numbers.py --selftest` (repository root) | 0 |

`check_proj.py` runs no Lean. It transcribes the four equations by hand from `Data.EqsPM` (which row 6 checked against
def:Mmodel) and places each bracket's parity as def:Mmodel does (`Data.EqsMM`). The projections, the products, the
series arithmetic and the parity test are written anew, as dicts of harmonics in exact Gaussian rationals. Shared with
the Lean proof: the transcribed equations and the parity of each bracket.

`mkaxioms1135y.py` and `mkmustfail1135y.py` write the two review files (`python3 scratch1135/proj/mkmustfail1135y.py N`
from lean/, N the error count of its header). The first MustFail run broke `solMM_iff` by exchanging P0 and P1, and that
break ended in a deterministic `whnf` timeout besides two type mismatches, which `perbreak.py` rejects. It now negates
the statement's last conjunct (¬EqsPM), false at the bare ansatz; that break fails by three type mismatches.
