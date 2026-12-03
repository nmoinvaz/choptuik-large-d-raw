# I1135-mac/binet: Proposition 4 step (iv) in Lean (#1135): Binet's series of the prefactor, review and mpmath check

Machine: Nathan's Mac (Apple M5, macOS 27.0.1), Mathlib v4.34.1, LEAN_NUM_THREADS=2, nice 10; Python 3.14.7 from
venv-314 with mpmath 1.3.0.

Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1135 (scope: `scope.md`, posted as issuecomment-7374399253)

What it proves (`lean/DSS/Proposition4Binet.lean`), for Im β ≠ 0, κ = (1 + 1/ε)/2 and the prefactor
Q(ε) = P(κ)(2ε)^β(1 + ε)^(−β)Γ(β) of `Proposition4Rate.lean`: Binet's representation g(κ) = exp(−∫₀^∞ e^(−κt)F(t) dt)
for real κ > ‖β‖ + 2 (`g_eq`, through Frullani's integral, `frullani`); Q(ε) = Σ_{j<N} b_j ε^j + O(ε^N) as ε → 0⁺ for
every N, with b₀ = 1, b₁ = −β(β + 1), and for every 0 < r < π a D with ‖b_j‖ ≤ D j!/r^j (`binet`). The series comes
from Watson's lemma (`Proposition4Watson.lean`) on H(τ) = e^(−τ/2)F(τ), the bound from Cauchy's estimate for H on a
circle of radius below 2π, and b is the formal exponential of the log series (`pexp_bound`, `exp_asymp`). Four
controls, false statements proved false: b₁ = −β(β + 1)/2 (`control_b1`), Frullani's integral with the opposite sign
(`control_frullani_sign`), the step of I without F's term β(1 − e^(−t)) (`control_step_term`), and F analytic at 2πi
(`control_F_analytic`). Not proved here: step (v), and that π is the exact radius of Σ b_jτ^j/j! (the bound gives at
least π).

Code: that file, the review files `lean/review/Axioms1135bi.lean`, `MustFail1135bi.lean`, `MustFail1135bj.lean` and
`MustFail1135bk.lean` at 8d75c7e0 of choptuik-large-d (branch wip/i1135-binet on main f57f3636), and proof/FORMAL.md
row 8 and lean/README.md at 820c447c. 820c447c changes only those two Markdown files.

## The mpmath check (independent; numerical evidence)

`check_binet_mp.py` builds Q's series from DLMF 5.11.8, the Bernoulli-polynomial series of ln Γ(z + h) in 1/κ, composed
with 1/κ = 2ε/(1 + ε) and exponentiated as power series, with no Laplace integral, no density F and no Watson's lemma.
It checks that series against Q(ε) from mpmath's `gamma`. mpmath supplies its arithmetic, `gamma`, `bernpoly`, `quad`
and `diff`, at 50 digits. `run_mp.sh` ran it from lean/scratch1135/binet/ of the worktree, 2026-12-03 10:36:25–10:36:32
UTC (`run_mp.log`). The five β are i, 0.3 + 0.7i, −1.2 + 2i, 2.5 − 0.4i and 0.05 − 1.5i.

| file | command | exit |
| --- | --- | --- |
| `mp_series.log` | `--part=series`: at the five β, p₀ = 1 and p₁ = −β(β + 1); for N = 1..8, r_N(ε) = (Q(ε) − Σ_{j<N} p_jε^j)/ε^N tends to p_N at rate ε (the ratio of \|r_N − p_N\| at ε = 1e-4 and 2e-4 in [0.4, 0.6], and \|r_N − p_N\| below 1e-2(\|p_N\| + \|p_{N+1}\| + 1) at 1e-4; largest share of that bound 0.008024) | 0 |
| `mp_series_eps.log` | `--part=series --mut=eps`, ε read in place of 1/κ (must fail): 45 failures | 1 |
| `mp_series_bpos.log` | `--part=series --mut=bpos`, B_k(β) in place of B_k(−β) (must fail): 45 failures | 1 |
| `mp_growth.log` | `--part=growth`: p_j to j = 60 at 50 digits against 100 digits (at most 3.49e-44 relative); the estimate π((\|p₆₀\|/59!)/(\|p₄₅\|/44!))^(1/15), free of the constant C of \|p_j\| ~ C(j − 1)!/π^j, in [0.97, 1.03] (0.9946 to 1.0021 of π); \|p_j\|r^j/j! falls for r = 0.9π and grows for r = 1.1π between j = 40 and 60 | 0 |
| `mp_growth_eps.log` | `--part=growth --mut=eps` (must fail): 5 failures | 1 |
| `mp_rep.log` | `--part=rep`: exp(−I(κ)), I by quadrature of e^(−κt)F(t), against Γ(κ)/(Γ(κ − β)κ^β) at three β and two κ (relative at most 2.67e-51) | 0 |
| `mp_rep_sign.log` | `--part=rep --mut=sign`, F without β(1 − e^(−t)) (must fail): 6 failures | 1 |
| `mp_points.log` | `--part=points`: the 12 values that the review files' docstrings and the controls name, each making its mutated statement false | 0 |
| `mp_points_true.log` | `--part=points --mutate=true` (must fail): 12 failures | 1 |

What it shares with the Lean proof: Q's definition, from `Proposition4Rate.Q`, transcribed by hand. `--part=rep`
shares F's formula with the Lean definition. `--part=points` takes each mutated statement and its point from the review
files' docstrings, transcribed by hand. The series and growth parts share no formula with the proof's route
(Binet's integral, Watson's lemma, Cauchy's estimate) and no code.

`plot_binet_growth.py` draws `binet_growth.svg`, \|p_j\|π^j/(j − 1)! against j for the five β from `check_binet_mp.py`'s
`pcoef` (`python3 plot_binet_growth.py <checkout>/hp -o binet_growth.svg`, with `hp/data_graphs.py`; table in
`plot_binet_growth.log`).

## final/: the review runs at 8d75c7e0, ci_review and check_numbers

| file | command (from lean/) | exit |
| --- | --- | --- |
| `run_all.sh`, `run_all.log` | `run_final.sh`, then `ci_review.py`, then `check_numbers.py --selftest`, one Lean process at a time (exits 0, 0, 0) | 0 |
| `run_final.sh`, `run_final.log` | the runs below, 2026-12-03 10:34–10:35 UTC | |
| `build.log` | `lake build DSS` | 0 |
| `Axioms1135bi.log` | `lake env lean review/Axioms1135bi.lean` (73 theorems; 6 s) | 0 |
| `axcheck.log` | `python3 axcheck.py review/Axioms1135bi.lean Axioms1135bi.log` (73 #print lines, each with only propext, Classical.choice and Quot.sound; no errors) | 0 |
| `Axioms1135bi_ctl.log`, `axcheck_ctl.log` | the log with sorryAx planted in the line of `binet` (control input), and `axcheck.py` on it (names `binet`; must fail) | 1 |
| `MustFail1135bi.log` | `lake env lean review/MustFail1135bi.lean` (16 breaks, 19 errors, as the header requires) | 1 |
| `MustFail1135bj.log` | `lake env lean review/MustFail1135bj.lean` (27 breaks, 29 errors) | 1 |
| `MustFail1135bk.log` | `lake env lean review/MustFail1135bk.lean` (26 breaks, 27 errors) | 1 |
| `perbreak_bi.log`, `perbreak_bj.log`, `perbreak_bk.log` | `python3 perbreak_zv.py <bi, bj, bk> MustFail1135<..>.log` (every break with an error; none with only name errors, only statement errors or a timeout; no error outside a break) | 0 |
| `MustFail1135bi_drop.log`, `perbreak_bi_drop.log` | the log without the error lines of `wrong_pexp_bound` (control input), and perbreak on it (must fail) | 1 |
| `MustFail1135bj_drop.log`, `perbreak_bj_drop.log` | the same without `wrong_norm_F_le` (must fail) | 1 |
| `MustFail1135bk_drop.log`, `perbreak_bk_drop.log` | the same without `wrong_frullani` (must fail) | 1 |
| `MustFail1135bk_stmt.log`, `perbreak_bk_stmt.log` | the log with the error of `wrong_binet` moved into its statement (control input), and perbreak on it (names it as with only statement errors; must fail) | 1 |
| `ci_review.log` | `LEAN_NUM_THREADS=2 nice -n 10 python3 review/ci_review.py`, at 8d75c7e0, 10:35–10:57 UTC (109 review files pass, 229 controls caught) | 0 |
| `check_numbers.log` | `python3 check_numbers.py --selftest`, from the worktree root, 10:57 UTC (2364 of 2364 checks pass; the selftest rejects each shifted value) | 0 |

`axcheck.py` and `perbreak_zv.py` are the copies of `I1135-mac/head/final/`.

## review/: the generator and the runs before the commit

| file | what | exit |
| --- | --- | --- |
| `mkreview1135bi.py`, `zvlib.py`, `stmts.txt` | `python3 scratch1135/binet/review/mkreview1135bi.py bi=19 bj=29 bk=27`, from lean/, wrote the four review files (`zvlib.py` parses the module's 73 statements, listed in `stmts.txt`); `--dev` writes `dev_*` with `import DSS.Proposition4Binet` | 0 |
| `run_dev.sh`, `run_dev.log`, `dev_*.lean`, `dev_*.log` | the dev review files and their runs before the commit, 2026-12-03 10:30 UTC (errors 0, 19, 29 and 27) | 0, 1, 1, 1 |
