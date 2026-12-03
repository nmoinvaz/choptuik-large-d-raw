# I1135-mac/b6p: Lemma B6′ in full in Lean (#1135, FORMAL.md row 15): review runs, numerical check, graphs, CI

Machine: Nathan's Mac (Apple M5, macOS 27.0.1), Mathlib v4.34.1, LEAN_NUM_THREADS=2, nice 10; Python 3.14.7 from
venv-314 with numpy 2.5.4, scipy 1.18.1 and mpmath 1.3.0.

Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1135 (scope: `scope.md`, posted as issuecomment-7378773079)

What it proves (`lemmaB6P_full` in `lean/DSS/LemmaB6PSolve.lean`). Take a finite-dimensional complex space V,
𝓣₀ = Σμᵢ Pᵢ with PᵢPⱼ = δᵢⱼPᵢ and ΣPᵢ = 1 (𝓣₀ diagonalizable), 0 ≤ a ≤ Re μᵢ ≤ a + ρ with ρ < 1, 0 < T < 1 and
B ≥ 0. Then there is one C such that, for every n ≥ 1, every 𝓣₁, 𝓠, 𝓡, 𝓢 continuous on [0, T] with norms at most B,
and every k, there are U, r and v with:

- U a fundamental solution of tU′ = (𝓣₀ + t𝓣₁)U on (0, T), invertible on (0, T], and ‖t^(−𝓣₀)U − 1‖ ≤ Ct^(1−ρ);
- a = e^(nψ)U(k + r) and v solving ta′ = (nℓ + 𝓣₀ + t𝓣₁)a + t𝓠v and v′ = 𝓡a + 𝓢v on (0, T), with
  ℓ = 1/((1 − t)(2 − t)) and ψ′ = ℓ/t;
- r continuous on [0, T], r(0) = 0, ‖r‖ ≤ C‖k‖/n, and ‖v‖ ≤ Ce^(nψ)t‖k‖/n.

Three controls, false statements proved false: the Volterra bound without its weight (`control_unweighted`),
s^(−ρ) integrability at ρ = 1 (`control_rho_one`), and U = t^(𝓣₀)(I + O(t)) for 0 < ρ < 1 (`control_frobenius_order`,
the paper's step (3); `frobenius_order_attained` shows the order t^(1−ρ) is attained). Not proved here: the split
into fast and slow components that puts the M-harmonic model in this form, and Lemma B6(M).

Code: `lean/DSS/LemmaB6PVolterra.lean`, `LemmaB6PTransport.lean`, `LemmaB6PPower.lean`, `LemmaB6PSolve.lean`, with
`LemmaB6P.lean`'s header, and the review files `lean/review/Axioms1135ba.lean`, `MustFail1135ba.lean`,
`MustFail1135bb.lean`, `MustFail1135bc.lean` and `MustFail1135bd.lean`. Branch wip/i1135-b6p2 has nine commits on main
7b5d46d5, a2a4338e to c5c300e2. The same commits rebased onto main 023a0574 are on wip/i1135-b6p3, with the review
files and the rows of proof/FORMAL.md and lean/README.md on top (main's ten commits between touch only `findings.csv`
and `hp/`). On wip/i1135-b6p3, 1841469e to
f5f6f7d3 are the nine code commits, 8f0befc3 adds the review files and 9ade7b31 the rows of proof/FORMAL.md and
lean/README.md.

## Review runs (`final/`)

`final/run_final.sh` ran from `lean/` of the worktree at c5c300e2, with the review files that 8f0befc3 commits (then
untracked), 2026-12-03 13:51–14:14 UTC (`final/run_final.log`). MustFail1135bd's docstring for `wrong_integral_G` was
corrected after this run (`review/` below); its statement and proof script did not change.

| file | command | exit |
| --- | --- | --- |
| `final/build.log` | `lake build DSS` | 0 |
| `final/Axioms1135ba.log` | `lake env lean review/Axioms1135ba.lean`: 33 theorems, 3 of them controls | 0 |
| `final/axcheck.log` | `axcheck.py`: every one of the 33 `#print axioms` lines shows only propext, Classical.choice and Quot.sound | 0 |
| `final/axcheck_ctl.log` | the same on a copy of the log with sorryAx planted in `lemmaB6P_full`'s line (must fail) | 1 |
| `final/MustFail1135ba.log` | the Volterra equation, 10 mutated statements (must fail): 10 errors | 1 |
| `final/MustFail1135bb.log` | the transport's U, 6 mutated statements (must fail): 7 errors | 1 |
| `final/MustFail1135bc.log` | t^(𝓣₀) for a diagonalizable 𝓣₀, 8 mutated statements (must fail): 8 errors | 1 |
| `final/MustFail1135bd.log` | the solution and its bounds, 6 mutated statements (must fail): 8 errors | 1 |
| `final/perbreak_b?.log` | `perbreak_zv.py`: each break has an error, none only on an unknown name, only in its statement, or only on a timeout | 0 |
| `final/perbreak_b?_drop.log` | the same on each log with one break's errors dropped (must fail) | 1 |
| `final/perbreak_bd_stmt.log` | the same on MustFail1135bd's log with `wrong_lemmaB6P_full`'s errors moved into its statement (must fail) | 1 |
| `final/ci_review.log` | main's `lean/review/ci_review.py` over every review file: 118 files pass and 252 controls are caught | 0 |
| `final/check_numbers.log` | `python3 check_numbers.py --selftest` from the worktree's root: 2364 of 2364 checks pass and the selftest rejects each shifted value | 0 |
| `final/check_numbers_b6p3.log` | the same on wip/i1135-b6p3 at 9ade7b31, after the rebase onto main 023a0574: 2364 of 2364, 14:15 | 0 |

The 30 theorems that are not controls are each broken once in MustFail1135ba–bd. The breaks change only the statement
under the true theorem's proof script, and each docstring says where the mutated statement is false
(`--part=docs` below evaluates the cases that need a number). `review/mkreview1135b6.py` wrote those files; `review/` also holds the runs
against `import DSS.LemmaB6PSolve` made while the files were written (`review/run_dev.sh`, `review/run_dev.log`), and
`review/dev_MustFail1135bd.log` and `dev_perbreak_bd.log` rerun MustFail1135bd after its docstring for
`wrong_integral_G` was corrected (exit 1 with 8 errors; perbreak exit 0).

## The numerical check (independent; numerical evidence)

`check_b6p_full.py` integrates the lemma's system for two fast and two slow components, with a fixed non-normal
diagonalizable 𝓣₀ of eigenvalues 0.5 + 0.7i and 0.8 − 0.2i (a = 0.5, ρ = 0.3, a larger ρ than the paper's so that the
effect shows) and 𝓣₁, 𝓠, 𝓡, 𝓢 smooth on [0, ½], drawn once from a seeded generator. It solves the ODEs in u = ln t for
D = W − I, c = b − k and z = w/t (b = e^(−nψ)t^(−𝓣₀)a, w = e^(−nψ)v) with scipy's DOP853 from t₀ = 1e-30. The criteria
were fixed before the first run on real data (the script's docstring). `run_check.sh` ran it from
lean/scratch1135/b6p/ of the worktree, 2026-12-03 14:07–14:09 UTC (`run_check.log`).

| file | command | exit |
| --- | --- | --- |
| `check_docs.log` | `--part=docs`: 18 rows at the points that the review files' docstrings name, each mutated statement false and the true theorem holding there | 0 |
| `check_docs_input.log` | `--part=docs --mut=input`, one input of each row broken (must fail): 18 failures | 1 |
| `check_order.log` | `--part=order --out=order.csv`: P1, W → I (‖W − I‖ = 1.719e-14 at t = 1e-20; W from t₀ = 1e-30 and 1e-40 agree to 5.117e-14); P2, ‖W − I‖/t^(1−ρ) has max/min 1.1865 on [1e-20, 1e-4]; P3, ‖W − I‖/t grows by 5.275e4 from t = 1e-4 down to 1e-20, while at ρ = 0 its max/min is 2.9442 | 0 |
| `check_order_rho1.log` | `--part=order --mut=rho1`, ρ = 1 (must fail): P1 and P2 fail | 1 |
| `check_uniform.log` | `--part=uniform --out=uniform.csv`: P4, q_r(n) = n sup‖r‖/‖k‖ and q_v(n) = n sup‖v‖/(e^(nψ)t‖k‖) for n = 4, 16, 64, 256, 1024 settle (q(1024)/q(256) = 0.9998 and 1.0016; max over n at most 1.0004 q(1024)); planted 𝓠 = 0 gives sup‖r‖ = 4.751e-15; q at rtol 1e-9 against 1e-11 agree to 1.280e-11 | 0 |
| `check_uniform_weight.log` | `--mut=weight`, r read off without e^(−nψ) (must fail): q_r overflows, P4 fails | 1 |
| `check_uniform_ell.log` | `--mut=ell`, ψ from ℓ + ½ (must fail): q_r is nan, P4 fails | 1 |
| `check_uniform_loose.log` | `--mut=loose`, rtol 1e-4 (must fail): the accuracy row fails at 5.240e-05 | 1 |
| `check_direct.log` | `--part=direct`: P5, for n = 16 the original (a, v) system integrated in t from 1e-2 to ½ ends within 2.548e-11 (a) and 2.567e-11 (v) of the scaled solution | 0 |
| `check_direct_bsign.log` | `--mut=bsign`, 𝓠's sign flipped in dc/du (must fail): 5.636e-02 and 4.954e-02 | 1 |

What it shares with the Lean proof: the statement (the system, ℓ, ψ and the form a = e^(nψ)U(k + r)), transcribed by
hand, and in `--part=docs` the mutated statements and their points, taken from the review files' docstrings by hand.
It uses no Volterra map, no Bielecki weight and no fixed point; mpmath supplies the quadrature of `--part=docs`.

## Graphs

`plot_b6p.py --hp=<choptuik-large-d>/hp` draws `order.svg` (P1–P3 from `order.csv`) and `uniform.svg` (P4 from
`uniform.csv`) with the repository's `hp/data_graphs.py`.
