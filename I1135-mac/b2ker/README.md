# I1135-mac/b2ker: Lemma B2(M)'s kernel and eigenvectors on the real fields in Lean (row 11), its check and review logs

Machine: Nathan's Mac (Apple silicon), Mathlib v4.34.1, LEAN_NUM_THREADS=2, nice 10; Python 3.14.7 from venv-314 with
numpy 2.5.4.

Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1135 (scope: issuecomment-7363776598, `scope13.md`)

Code: `lean/DSS/FastEigenvaluesMRealKer.lean` at 1292d1ad, and `lean/review/Axioms1135zt.lean`, `MustFail1135zt.lean`,
`MustFail1135zu.lean`, proof/FORMAL.md and lean/README.md at ab1783ec, all of choptuik-large-d, branch
wip/i1135-lean-paper rebased on main b88ef02a (before the rebase 1106ef1f and aa33a17c; the rebase changed no file under
lean/ and not proof/FORMAL.md). The runs of `run_final.sh` and `run_check.sh` were at ecea3528, which adds
`DSS/Route3Ball.lean` on top of ab1783ec, so `import DSS` there also builds Route3Ball.

| file | command (from lean/ unless noted) | exit |
| --- | --- | --- |
| `dev.sh`, `dev.log`, `dev_*.log` | the development runs: the three review files with `import DSS.FastEigenvaluesMRealKer` in place of `import DSS`, before the module joined DSS.lean | 0, 1, 1 |
| `dev_zt_mapped.log` | `dev_MustFail1135zt.log` with the file name mapped to review/; perbreak on it first found 2 breaks without an error, because the dev copy differed from the review file from line 9 on, so its line numbers were shifted (not a missing error; see `perbreak_zt.log`) | |
| `run_final.sh`, `run_final.log` | the final runs at ecea3528, 2026-12-03 03:28–03:45 UTC | 0 |
| `build.log` | `lake build DSS` | 0 |
| `Axioms1135zt.log` | `lake env lean review/Axioms1135zt.lean` (40 declarations; 161 s) | 0 |
| `axcheck.log` | `python3 axcheck.py review/Axioms1135zt.lean Axioms1135zt.log` (40 #print lines, 40 with only propext, Classical.choice and Quot.sound, no errors) | 0 |
| `Axioms1135zt_ctl.log` | `Axioms1135zt.log` with sorryAx planted in the line of `eigenbasis_real` (control input) | |
| `axcheck_ctl.log` | `axcheck.py` on `Axioms1135zt_ctl.log` (names `eigenbasis_real`; must fail) | 1 |
| `MustFail1135zt.log` | `lake env lean review/MustFail1135zt.lean` (17 errors, as its header requires; 343 s) | 1 |
| `MustFail1135zu.log` | `lake env lean review/MustFail1135zu.lean` (22 errors, as required; 194 s) | 1 |
| `perbreak_zt.log`, `perbreak_zu.log` | `python3 perbreak.py zt MustFail1135zt.log`, the same for zu (16 and 21 breaks, each with an error; none with only name errors or a timeout; no error outside a break) | 0, 0 |
| `MustFail1135zt_drop.log`, `MustFail1135zu_drop.log` | the two logs without the error lines of the breaks `wrong_eig_real` (1 line) and `wrong_ker_jacR` (2 lines) (control inputs) | |
| `perbreak_zt_drop.log`, `perbreak_zu_drop.log` | `perbreak.py` on the control inputs (each names its break as without an error; must fail) | 1, 1 |
| `run_check.sh`, `run_check.out` | the independent check and its mutations at ecea3528 (from lean/, `python3 scratch1135/b2ker/check_b2ker.py --lean=.`) | |
| `check_b2ker.log` | `check_b2ker.py`: parts 1–4 at M = 1, 3, 5, 7, three random real (c, p, x) each; part 5 on the 37 breaks | 0 |
| `check_b2ker_gamma0.log` | `--mutate=gamma0` (c shifted so that one γᵢ = 0; (1) and (4) must fail): 24 failures, parts 1 and 4 | 1 |
| `check_b2ker_exchange.log` | `--mutate=exchange` ((δu, δv) = (x a, d a) in Y_u; (3) and (4) must fail): 24 failures, parts 3 and 4 | 1 |
| `check_b2ker_wit.log` | `--mutate=wit` (each mutated statement judged true; (5) must fail): 37 failures, part 5 | 1 |
| `check_b2ker_witname.log` | `--mutate=witname` (the witness of `meo1` dropped; (5) must fail): 1 failure, part 5 | 1 |
| `run_ci.sh`, `run_ci.out`, `ci_head.txt` | `ci_review.py` and `check_numbers.py --selftest` at ecea3528 (`ci_head.txt`: the head and the untracked paths under lean/ and proof/), 2026-12-03 03:46–06:03 UTC | 0 |
| `ci_review.log` | `LEAN_NUM_THREADS=2 nice -n 10 python3 review/ci_review.py` (every review file as required, every control caught) | 0 |
| `cn.log` | `python3 check_numbers.py --selftest` (2327 of 2327 checks pass, each rejects a value shifted by one unit) | 0 |

`mkaxioms1135zt.py` and `mkmustfail1135zt.py` wrote the review files (`python3 scratch1135/b2ker/mkmustfail1135zt.py 17
22`). `axcheck.py` is the copy of `I1135-mac/orders/`. `perbreak.py` is that copy with the review file's path as an
optional third argument, so that it can also map a development copy's log.

`check_b2ker.py` (numerical evidence, numpy, double precision) builds the Jacobian of def:Mmodel's order-n part at
(p, −p, 1, c) by the complex step from the equations themselves, with the fields as real cos/sin coefficients and every
product taken on a grid of angles and projected by discrete Fourier sums. Parts (1)–(4) check the real kernel and that of
J² (dimension #odd + #even by SVD, with δp + δm = 0 and δb = 0, spanned by (ν, −ν, 0, 0) and (0, 0, 0, κ)), that [c ·] is
symmetric on the real odd fields with the γᵢ as eigenvalues, the eigen-equations of Y_u, Y_b and ℓ, and that the
directions form a basis in which J is diagonal with numpy's eigenvalues as the list. Part (5) evaluates every statement
of the two MustFail files at the point its docstring names. Shared with the Lean: the truncation (odd |μ| ≤ M, even
|μ| ≤ M + 1), the projection of every product, the definitions of Y_u, Y_b, ℓ, Λ_u and λ_u (from the paper for (3) and
(4)), and for part (5) the Lean definitions transcribed on complex coefficients. Not shared: the linearization (the
complex step on def:Mmodel's equations, not the Lean `jac`), the real cos/sin representation on a grid, numpy's SVD and
eigen-decompositions, and every step of the proof (`Psi_inj`, `ker_jacR`, `eigenbasis_real`). The scope post said the
check would share none of the Lean definitions; part (5) does share their transcription, as above.

Results (numerical evidence, double precision; the largest over the 12 cases of `check_b2ker.log`, from
`python3 maxima.py`, exit 0, `maxima.log`):

| part | quantity | result |
| --- | --- | --- |
| 1 | null spaces of J and J² | dimension 4N + 1 (5, 9, 13, 17 at M = 1, 3, 5, 7) in every case; on the kernel \|δu\| ≤ 3.3e-15, \|δb\| ≤ 4.6e-16 |
| 2 | [c ·] on the real odd fields | \|C − Cᵀ\| ≤ 1.6e-16; eigenvalues against the γᵢ ≤ 1.6e-15 |
| 3 | eigen-equations of Y_u, Y_b; ℓ; eigenvalues of Λ_u against λ_u(γᵢ) | ≤ 8.5e-15; ℓ ≤ 5.8e-15; ≤ 7.7e-14 |
| 4 | basis; J diagonal; eig(J) against the list | condition numbers 5.4 to 2.0e2; off-diagonal ≤ 6.4e-15; eig(J) ≤ 9.0e-15 |
| 5 | the 37 mutated statements | false at their points; the tested names are exactly the files' 37 breaks |
