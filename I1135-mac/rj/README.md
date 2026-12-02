# I1135-mac/rj: route 3's interior r_j in Lean (row 21), its mpmath check and review logs

Machine: Nathan's Mac (Apple silicon), Mathlib v4.34.1, LEAN_NUM_THREADS=2, nice 10; mpmath, sympy and python-flint from
venv-314.

Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1135

Code: `lean/DSS/Route3Interior.lean`, `lean/review/Axioms1135w.lean` and `lean/review/MustFail1135w.lean` of
choptuik-large-d, branch wip/i1135-lean-paper: the Lean file at 58d8df11, the review files at 4c2c6c8d (rebased on main ce63264b;
before the rebase 8071ec91 and 968c37a9, the same files).

| file | command (from lean/ unless noted) | exit |
| --- | --- | --- |
| `check.log` | `python3 rj_check.py` (from `lean/scratch1135/rj/`): (1) `rint` against `route3_cancel.py`'s remainder, worst 8.92e-58 relative; (2) the bound `rint_le`, worst ratio 0.07098 | 0 |
| `mut_i2.log` | `python3 rj_check.py --mutate=i2` (interior sums from i = 2; (1) must fail, worst 1.05) | 1 |
| `mut_far.log` | `python3 rj_check.py --mutate=far` (no far-end middle; (1) must fail, worst 1.64) | 1 |
| `mut_P1.log` | `python3 rj_check.py --mutate=P1` (P = 1 for μ = ν + 2; (2) must fail, worst 353.9) | 1 |
| `mut_nu.log` | `python3 rj_check.py --mutate=nu` (factor ν/3 for ν): not a control, (2) passes at worst 0.2129, since the bound has a factor 14 to spare | 0 |
| `mut_j3.log` | `python3 rj_check.py --mutate=j3` (1/j³ for 1/j²; (2) must fail, worst 4.21) | 1 |
| `witnesses.log` | `python3 witnesses_rj.py` (from `lean/scratch1135/rj/`): the points at which the MustFail statements are false | 0 |
| `build.log` | `lake build DSS` | 0 |
| `axioms.log` | `lake env lean review/Axioms1135w.lean` (34 declarations, propext, Classical.choice, Quot.sound) | 0 |
| `mustfail.log` | `lake env lean review/MustFail1135w.lean` (33 errors, as required) | 1 |
| `perbreak.log` | `python3 scratch1135/rj/perbreak.py w` (each of 30 breaks has an error; none unknown-name or timeout) | 0 |
| `mustfail_drop.log` | `mustfail.log` without its first error line (control input) | |
| `perbreak_mut_drop.log` | `perbreak.py w scratch1135/rj/mustfail_drop.log` (the first break has no error; must fail) | 1 |
| `ci.log` | `python3 review/ci_review.py` (all review files and their controls; 1437 s wall, `ci.time`) | 0 |
| `cn.log` | `python3 check_numbers.py --selftest` (repository root; 2262 of 2262) | 0 |

`rj_check.py` imports `solver/proof/route3_cancel.py`, so it runs from `lean/scratch1135/rj/` of a checkout, or with
that path adjusted. It transcribes by hand the definitions of `rint` (lab, amp, deg, X, lapG, bI, trip, cj) and of
CrTot, PA, PB, PC and invk from `DSS/Route3Interior.lean`, `DSS/Route3Tail.lean` and `DSS/DarbouxSigmaB.lean`; it runs
no Lean. With `route3_cancel.py` it shares the inputs (labels +1, −1 with d₀ = −i, +i and one perturbation of label μ
with amplitude p) and the Pochhammer form of T^λ_l; the recursion `order3`, the de-mixing and ψ terms of `dr_builder`
and `tail`'s C_λ are used only on the model side.

The mutation `nu` was written as a control and did not fire: the worst ratio of (2) is 0.071, so the bound has a
factor 14 to spare at ν ≤ 8 and a factor 3 goes unseen. `j3` replaced it as the control of (2); `check.log` is the
rerun of the unmutated check after that change to the script (the same numbers as before it).

`mustfail.log` was made with the MustFail file's header at 0 errors, before `mkmustfail1135w.py 33` wrote the count;
the header is a comment, and `ci_review.py` runs the committed file.

`mkaxioms1135w.py` and `mkmustfail1135w.py` write the two review files (`python3 scratch1135/rj/mkmustfail1135w.py N`
from lean/, N the error count of its header). `runmut.sh` runs the first four mutations, `runmut2.sh` `j3` and
the unmutated check, `review.sh` the build and the two review files.
