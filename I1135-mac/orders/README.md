# I1135-mac/orders: Proposition 3 (iii) at every WKB order in Lean (row 7), its independent check and review logs

Machine: Nathan's Mac (Apple silicon), Mathlib v4.34.1, LEAN_NUM_THREADS=2, nice 10; Python 3.14.7 from venv-314 with
sympy 1.14.0.

Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1135 (scope: issuecomment-7359638597, `scope.md`)

Code: `lean/DSS/Proposition3Orders.lean` at 530a0207, and `lean/review/Axioms1135zr.lean`, `MustFail1135zr.lean`,
`MustFail1135zs.lean`, proof/FORMAL.md and lean/README.md at f4563ae3, all of choptuik-large-d, branch
wip/i1135-lean-paper rebased on main b88ef02a. Before the rebases the Lean file was at fe0a19e7, 00249ae0 and 37a6b5d6
and the review files at 9f327979, eeed12a6 and b1e85c1a; `git diff 9f327979 b1e85c1a -- lean proof` is empty, and the
last rebase changed no file under lean/ and not proof/FORMAL.md (`git diff b1e85c1a f4563ae3 -- lean proof/FORMAL.md`
is empty). The review files and `check_orders.py` ran (2026-12-02 22:41–23:24
UTC) on the files that were then committed unchanged; `lake build DSS` and `ci_review.py` ran at 9f327979.

| file | command (from lean/ unless noted) | exit |
| --- | --- | --- |
| `build1.log` | `lake build DSS` with Proposition3Orders.lean, before the review files | 0 |
| `run_review.log` | `run_review.sh`: the first run of `Axioms1135zr` (99 s) and of the two MustFail files. Its zs log had a break that failed only by a heartbeat timeout; that log is not kept, and the MustFail logs below are from `run_mf2.sh` after the fix | |
| `Axioms1135zr.log` | `lake env lean review/Axioms1135zr.lean` (57 declarations, propext, Classical.choice, Quot.sound) | 0 |
| `axcheck.log` | `python3 axcheck.py review/Axioms1135zr.lean Axioms1135zr.log` (57 #print lines, 57 with the three axioms, none outside them, no errors) | 0 |
| `Axioms1135zr_ctl.log` | `Axioms1135zr.log` with sorryAx planted in the line of `lowest` (control input) | |
| `axcheck_ctl.log` | `axcheck.py` on `Axioms1135zr_ctl.log` (names `lowest`; must fail) | 1 |
| `MustFail1135zr.log` | `lake env lean review/MustFail1135zr.lean` (26 errors, as required; 294 s; `run_mf2.sh`, `run_mf2.log`) | 1 |
| `MustFail1135zs.log` | `lake env lean review/MustFail1135zs.lean` (34 errors, as required; 284 s) | 1 |
| `perbreak_zr.log` | `python3 perbreak.py zr MustFail1135zr.log` (each of 25 breaks has an error; none has only name errors or a timeout; no error outside a break; `run_pb.sh`) | 0 |
| `perbreak_zs.log` | `perbreak.py zs MustFail1135zs.log` (each of 28 breaks has an error, as above) | 0 |
| `MustFail1135zr_drop.log`, `MustFail1135zs_drop.log` | the two logs without the error lines of the breaks `wrong_coeffS2` (2 lines) and `wrong_lowest` (1 line) (control inputs, `run_pb.sh`) | |
| `perbreak_zr_drop.log`, `perbreak_zs_drop.log` | `perbreak.py` on the two control inputs (each names its break as without an error; must fail) | 1, 1 |
| `check_orders.log` | `python3 check_orders.py --lean=<checkout>/lean` (from this folder, K = 6; `run_check.sh`, `run_check.log`): (1) the derivation, (2) the free waves, (3) the controls on the derivation, (4) the Lean definitions against the derivation, (5) the 53 MustFail statements are false at their docstrings' points; 130 s | 0 |
| `check_orders_e3.log` | `--mutate=e3` (+cp in place of −cp in eq:E3; (1), (2), (4) must fail): 8 failures, parts 1–4 | 1 |
| `check_orders_order.log` | `--mutate=order` (the gravity term of c at order h in place of h²; (1) must fail): 6 failures, parts 1, 3, 4 | 1 |
| `check_orders_phi.log` | `--mutate=phi` (Φ = ln x + ½ ln(1 − x²); (1), (2), (4) must fail): 12 failures, parts 1–4 | 1 |
| `check_orders_wit.log` | `--mutate=wit` (each mutated statement judged by its true statement's test; (5) must fail): 53 failures, part 5 | 1 |
| `build.log` | `lake build DSS` at 9f327979, before `ci_review.py` (`run_ci.sh`, `run_ci.log`, `ci_head.txt`) | 0 |
| `ci_review.log` | `python3 review/ci_review.py` at 9f327979, 2026-12-02 23:12 to 2026-12-03 03:25 UTC (91 review files pass, and 186 of 186 controls are caught) | 0 |
| `cn.log` | `python3 check_numbers.py --selftest` (repository root, at 9f327979; 2293 of 2293 checks pass, and the selftest rejects every shifted value) | 0 |
| `cn2.log` | the same at ecea3528 after the rebase onto main b88ef02a, which changed `check_numbers.py` (`cn2_head.txt`; 2327 of 2327 pass and reject a shifted value) | 0 |

`mkaxioms1135zr.py` and `mkmustfail1135zr.py` wrote the review files (`python3 scratch1135/orders/mkmustfail1135zr.py 26
34`). `axcheck.py` and `perbreak.py` are the copies of `I1135-mac/darboux/` used here. The break of `wave_solves` ends its
proof script with `convert … using 2` in place of the true script's last term, so that the mismatch is reported as
unsolved goals rather than as a heartbeat timeout of the unifier on real quotients; its docstring and the zs header say so.

`check_orders.py` runs no Lean; it reads the two MustFail files only to match its witnesses to their breaks. Parts
(1)–(3) take eq:E12, eq:E3 and eq:E4 as the paper writes them (paper/math/main.tex), linearize them by sympy's
derivative along the background plus t times the perturbation, insert sums truncated at order K = 6 with generic
coefficient functions of (x, θ), expand in h = n^(−1/2), and solve order by order at j₀ = 0 and 1. Shared with the Lean
proof: the transcription of eq:E12–eq:E4, eq:Phi and eq:transport from the paper; part (4) checks the transcribed Lean
definitions (E_i, lin_i, S_i, pert12, pert34, dP, T30–T41) against (1), and part (5) evaluates them at the witnesses.
Not shared: the linearization (sympy's derivative, not lin_i), the expansion in h (sympy, not Mathlib's power series),
the solution order by order, and every step of the proof (the induction on the order, `leading_B`, `solv_identity`,
`consequence_iii`).

Results (exact arithmetic, *checked symbolically*):

| part | quantity | result |
| --- | --- | --- |
| 1 (a) | B_k, C_k for k ≤ j₀ + 2, j₀ = 0, 1 | 0 (non-zero determinant, no source) |
| 1 (a) | B_{j₀+3} | 2(x² − 1)(P₁U_{j₀} + M₁V_{j₀})/x², not 0 |
| 1 (b) | order-j₀ matrix of (U_{j₀}, V_{j₀}) | [(1 − x)/(2x + 2), −1/2; 1/2, (x + 1)/(2x − 2)], determinant 0, null vector (1, (1 − x)/(1 + x)) |
| 1 (c) | order j₀ + 1 | the same matrix, source 0 |
| 1 (d) | (1 + x)δE3 − (1 − x)δE4 at order j₀ + 2, plus 2/(1 + x) times eq:transport's defect | 0, with no U, V of orders j₀ + 1, j₀ + 2 |
| 2 | the free wave U_{k0} = x/(1 − x), V_{k0} = x/(1 + x) at F = 0, ω = 0, k0 = 0, 1 | every order 0; e^(−2Φ)(U − V) = 2; at n = 3, 2√(1 − x²)/x |
| 3 | `control_b2`: (1d) with b = 1 + h²β₂ + … | moves by −2U₀β₂(x² + 1)/(x + 1) |
| 3 | `control_p0`: B_2 with p, m of order h⁰ | 2(x − 1)(x + 1)(P₀U₀ + M₀V₀)/x² |
| 4 | dP, E1–E4, lin_i, S_i links, S3/S4_expand, S_i on the series to order 6, coeffS1/S2 (k ≤ 6), coeffS3/S4 (j = 0, 1, 2) | all hold |
| 5 | the 53 mutated statements | false at their points; the tested names are exactly the files' 53 breaks |

The mutations also fail parts beyond the required ones: e3 and phi fail part 3 (the control's difference changes), and order
fails parts 3 and 4 (coeffS3 and coeffS4 assume the order-1 term of c is 0).

Failures on the way: the first MustFail1135zs run had `wrong_wave_solves` failing only by a heartbeat timeout (`(deterministic)
timeout at whnf`), which the review rules forbid; its last step was changed to `convert … using 2` as above. sympy's
`expand` first put h into denominators, so that the wave seemed not to solve order 0; the check now writes n as its own
symbol and splits each term by its powers of h and n. T30–T41 first divided Python integers and gave floats; they use
sympy's Rational. Part 4's first transcription of E1–E4 was a second copy of the paper's equations, which the e3
mutation could not reach; it is now built from the same `eqs()` as part 1.
