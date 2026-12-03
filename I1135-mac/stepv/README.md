# I1135-mac/stepv: Proposition 4 step (v) and eq:prop4 in Lean (#1135): review runs, mpmath check, graph, CI

Machine: Nathan's Mac (Apple M5, macOS 27.0.1), Mathlib v4.34.1, LEAN_NUM_THREADS=2, nice 10; Python 3.14.7 from
venv-314 with mpmath 1.3.0.

Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1135 (scope: `scope.md`, posted as issuecomment-7376042709)

What it proves (`lean/DSS/Proposition4Product.lean`), for 0 < x < 1, Im s ≠ 0, −1 < Re s < 1, α = (1 + s)/2,
β = (2 + s)/2, κ(ε) = (1 + 1/ε)/2 and y(ε) = x ₂F₁(α, β; κ(ε); x²) (`yfun`): y has an asymptotic series Σ y_kε^k as
ε → 0⁺ with y_k = K₀(c * a)_k, K₀ = x2^(−s/2)/Γ(β), c the series of Q(ε)(1 + ε)^β (Binet's series b of step (iv)
times the binomial series d) and a_m = H_mΓ(m + β), and its coefficients are unique (`y_asymp`, `y_unique`; step (v)).
For |Φ(x)| < (√3/2)π there is a C with ‖y_k − M_k‖ ≤ C‖M_k‖/k for every k ≥ 1, where M_k = T₀(k) + T₋₁(k) is
eq:prop4's two-term closed form (`eq_prop4`). The two terms cannot cancel: ‖T₋₁(k)‖ = W‖T₀(k)‖ with
W = e^(−2 Im s (π − arg τ₋₁)) ≠ 1 (`norm_T_neg_one`, `weight_ne_one`, `norm_Mk_ge`). Three controls, false statements
proved false: eq:prop4 without the ℓ = −1 term (`control_drop_neg_one`), K and K′ both multiplied by 2^(s/2)
(`control_K_scale`, at s = i), and the combining step at W = 1 (`control_combine`). Not proved here: the case
|Φ(x)| > (√3/2)π.

Code: that file and the review files `lean/review/Axioms1135pa.lean`, `MustFail1135pa.lean`, `MustFail1135pb.lean` and
`MustFail1135pc.lean`, at b0ff5ce7 of choptuik-large-d. Branch wip/i1135-stepv2, on main ba2c7340, has seven commits:
b3cc66a2 splits Lemma product's upper bound (`product_bound`) from its lower bound in `Proposition4.lean`; c25a7055,
cdd3b822, 75775987 and 48d25065 build `Proposition4Product.lean`; b0ff5ce7 adds the review files; and 2a20aaa1 changes
only proof/FORMAL.md row 8 and lean/README.md. The same seven commits rebased onto main b5a043ef are on
wip/i1135-stepv3, b6af4752 to f1ea228c, with the same files under lean/, proof/ and paper/ (main's ten commits between
touch none of them). a695b84b on top adds `product_bound` to row 8's review files (fix/ below).

## The mpmath check (independent; numerical evidence)

`check_stepv_mp.py` computes y_k to k = 150 at 400 digits two ways: from the hypergeometric sum rearranged in powers of
ε (1/(κ)_n = (2ε)^n/Π_{i<n}(1 + (2i + 1)ε), as row 8's `loss_yk.py` does), and as K₀(c * a)_k, with c from DLMF 5.11.8
(the Bernoulli-polynomial series of ln Γ in 1/κ = 2ε/(1 + ε), exponentiated as a power series) times the binomial series
of (1 + ε)^β, and H's Taylor coefficients from power-series logarithms and exponentials. There is no Laplace integral,
no Watson's lemma and no Darboux step. M_k is eq:prop4's closed form with principal powers. mpmath supplies its
arithmetic, `gamma`, `bernpoly` and `hyp2f1`. The six points are x = 0.5, 0.8 and 0.9 with s = 0.5i and −0.3 − 0.8i.
The criteria were fixed before the first run on real data (the script's docstring). `run_mp.sh` ran it from
lean/scratch1135/stepv/ of the worktree, 2026-12-03 11:51:48–11:57:43 UTC (`mp/run_mp.log`).

| file | command | exit |
| --- | --- | --- |
| `mp/mp_coef.log` | `--part=coef`: \|y_k − K₀(c * a)_k\|/\|y_k\| < 1e-30 for k ≤ 150, and each side against its own run at 500 digits to 1e-30. Largest difference 1.92e-308 (x 0.9, s 0.5i), equal to the hypergeometric side's own error at 400 against 500 digits; K₀(c * a) agrees with its 500-digit run to at most 1.16e-398 | 0 |
| `mp/mp_coef_k2.log` | `--part=coef --mut=k2`, K₀ without 2^(−s/2) (must fail): 6 failures | 1 |
| `mp/mp_coef_d.log` | `--part=coef --mut=d`, c = b, the factor (1 + ε)^β left out (must fail): 6 failures | 1 |
| `mp/mp_coef_alpha.log` | `--part=coef --mut=alpha`, a_m = H_mΓ(m + α) (must fail): 6 failures | 1 |
| `mp/mp_fn.log` | `--part=fn`: for N = 1..8, r_N(ε) = (y(ε) − Σ_{k<N} y_kε^k)/ε^N, y(ε) from `hyp2f1` at 80 digits, tends to y_N at rate ε (the ratio of \|r_N − y_N\| at ε = 1e-4 and 2e-4 in [0.4, 0.6], and \|r_N − y_N\| below 1e-2(\|y_N\| + \|y_{N+1}\| + 1) at 1e-4; largest share of that bound 0.0088) | 0 |
| `mp/mp_fn_eps.log` | `--part=fn --mut=eps`, the sum multiplied by ε^β (ε^β left uncancelled, which no coefficient sequence can express; must fail): 48 failures | 1 |
| `mp/mp_fn_k2.log` | `--part=fn --mut=k2` (must fail): 48 failures | 1 |
| `mp/mp_growth.log` | `--part=growth --out=mp/growth_B.csv`: B(k) = k\|y_k/(K₀a_k) − 1\| stays bounded: the least-squares slope of log max B over the windows [51, 60], ..., [141, 150] against log k is at most 0.5 (bounded gives 0, a term of order 1 gives 1). Slopes −0.0119 to 0.0055; B at most 4.646 | 0 |
| `mp/mp_growth_alpha.log` | `--part=growth --mut=alpha` (must fail): slopes 1.458 to 1.5, 6 failures | 1 |
| `mp/mp_growth_k2.log` | `--part=growth --mut=k2` (must fail): slopes 0.988 to 1.029, 6 failures | 1 |
| `mp/mp_closed.log` | `--part=closed --out=mp/closed_C.csv`: C(k) = k\|y_k/M_k − 1\|, by the same slope criterion. Slopes −0.0252 to 0.0008; C at most 2.089 (x 0.5, s −0.3 − 0.8i, k 15) | 0 |
| `mp/mp_closed_drop.log` | `--part=closed --mut=drop --out=mp/closed_C_drop.csv`, M_k without its ℓ = −1 term, as `control_drop_neg_one` (must fail): slopes 0.892 to 0.968, 6 failures | 1 |
| `mp/mp_closed_k2.log` | `--part=closed --mut=k2` (must fail): slopes 0.916 to 0.986, 6 failures | 1 |
| `mp/mp_points.log` | `--part=points`: the 14 values that the review files' docstrings and the controls name, each making its mutated statement false | 0 |
| `mp/mp_points_true.log` | `--part=points --mutate=true` (must fail): 14 failures | 1 |

What it shares with the Lean proof: the definitions of y, K₀, a, c, T_ℓ, K_ℓ, M_k and W, transcribed by hand, and with
row 8's `loss_yk.py` the rearrangement of the hypergeometric sum. `--part=points` takes each mutated statement and its
point from the review files' docstrings, transcribed by hand. It shares no code with the proof, and none of the proof's
route: Binet's integral, Watson's lemma, Darboux's theorem, Lemma product.

`plot_stepv_closed.py` draws `mp/stepv_closed.svg`, the maxima of C(k) over windows of ten orders against k for the six
points, with the ℓ = −1 term dropped at x = 0.5, s = 0.5i for comparison (`python3 plot_stepv_closed.py <checkout>/hp -o
mp/stepv_closed.svg`, from this folder, with `hp/data_graphs.py`; table in `mp/plot_stepv_closed.log`).

## final/: the review runs at b0ff5ce7, ci_review and check_numbers

| file | command (from lean/) | exit |
| --- | --- | --- |
| `run_all.sh`, `run_all.log` | `run_final.sh`, then `ci_review.py`, then `check_numbers.py --selftest`, one Lean process at a time | 0 |
| `run_final.sh`, `run_final.log` | the runs below, 2026-12-03 11:47–11:48 UTC | 0 |
| `build.log` | `lake build DSS` | 0 |
| `Axioms1135pa.log` | `lake env lean review/Axioms1135pa.lean` (47 theorems; 6 s) | 0 |
| `axcheck.log` | `python3 axcheck.py review/Axioms1135pa.lean Axioms1135pa.log` (47 #print lines, each with only propext, Classical.choice and Quot.sound; no errors) | 0 |
| `Axioms1135pa_ctl.log`, `axcheck_ctl.log` | the log with sorryAx planted in the line of `eq_prop4` (control input), and `axcheck.py` on it (names `eq_prop4`; must fail) | 1 |
| `MustFail1135pa.log` | `lake env lean review/MustFail1135pa.lean` (14 breaks, 15 errors, as the header requires) | 1 |
| `MustFail1135pb.log` | `lake env lean review/MustFail1135pb.lean` (12 breaks, 17 errors) | 1 |
| `MustFail1135pc.log` | `lake env lean review/MustFail1135pc.lean` (18 breaks, 18 errors) | 1 |
| `perbreak_pa.log`, `perbreak_pb.log`, `perbreak_pc.log` | `python3 perbreak_zv.py <pa, pb, pc> MustFail1135<..>.log` (every break with an error; none with only name errors, only statement errors or a timeout; no error outside a break) | 0 |
| `MustFail1135pa_drop.log`, `perbreak_pa_drop.log` | the log without the error lines of `wrong_asymp_mul` (control input), and perbreak on it (must fail) | 1 |
| `MustFail1135pb_drop.log`, `perbreak_pb_drop.log` | the same without `wrong_y_asymp` (must fail) | 1 |
| `MustFail1135pc_drop.log`, `perbreak_pc_drop.log` | the same without `wrong_error_at` (must fail) | 1 |
| `MustFail1135pc_stmt.log`, `perbreak_pc_stmt.log` | the log with the error of `wrong_eq_prop4` moved into its statement (control input), and perbreak on it (names it as with only statement errors; must fail) | 1 |
| `ci_review.log` | `LEAN_NUM_THREADS=2 nice -n 10 python3 review/ci_review.py`, 2026-12-03 11:48–12:09 UTC: 113 review files pass and 239 controls are caught | 0 |
| `check_numbers.log` | `python3 check_numbers.py --selftest`, from the worktree root, 2026-12-03 12:09 UTC: 2364 of 2364 checks pass, and the selftest rejects each value shifted by one unit | 0 |

The 44 breaks cover the 47 theorems other than the three controls. `axcheck.py` and `perbreak_zv.py` are the copies of
`I1135-mac/head/final/`.

## review/: the generator and the runs before the commit

| file | what | exit |
| --- | --- | --- |
| `mkreview1135pa.py`, `zvlib.py`, `stmts.txt` | `python3 scratch1135/stepv/review/mkreview1135pa.py pa=15 pb=17 pc=18`, from lean/, wrote the four review files (`zvlib.py` parses the module's statements, listed in `stmts.txt`); `--dev` writes `dev_*` with `import DSS.Proposition4Product` | 0 |
| `run_dev.sh`, `run_dev.log`, `dev_*.lean`, `dev_*.log` | the dev review files and their runs before the commit, 2026-12-03 11:42 UTC (errors 0, 15, 17 and 18), and perbreak on each (`dev_perbreak_*.log`) | 0, 1, 1, 1 |

## fix/: `product_bound` in row 8's review files

`product_bound`, split out of `product_lemma` in b3cc66a2, had no line in `review/Axioms1135t.lean` and no break in
`review/MustFail1135t.lean`, and `wrong_product_lemma` there still ran `product_lemma`'s proof script from before the
split. ci_review.py checks each review file's error count and its controls, not which theorems a file covers, so it
passed both. a695b84b regenerates both files with `mkmustfail1135t.py` (the copy here, with the `product_bound` entry
added; the copy in `I1135-mac/row8/` is the earlier one) and row 8's `mkaxioms1135t.py`: `Axioms1135t` has 68 theorems
and `MustFail1135t` 64 breaks and 81 errors (from 63 and 80). `wrong_product_bound` takes ρ_A ≤ ρ for ρ_A < ρ, false at
the point of `control_product`.

| file | command (from lean/) | exit |
| --- | --- | --- |
| `run_fix.sh`, `run_fix.log` | at f1ea228c with the edits uncommitted, 2026-12-03 12:11–12:13 UTC: the runs below | 0 |
| `build.log` | `lake build DSS` | 0 |
| | `mkaxioms1135t.py`; `mkmustfail1135t.py 0` (64 mutations, 4 controls skipped, none not covered) | 0, 0 |
| `Axioms1135t.log`, `axcheck.log` | `lake env lean review/Axioms1135t.lean` (68 #print lines), `axcheck.py` on it | 0, 0 |
| `MustFail1135t.log`, `perbreak_t.log` | `lake env lean review/MustFail1135t.lean` (81 errors), `perbreak_zv.py t` on it | 1, 0 |
| `run_ci.sh`, `run_ci.log` | at the commit a695b84b, after `mkmustfail1135t.py 81`, 2026-12-03 12:14 UTC: the runs below | 0 |
| `Axioms1135t_ci.log`, `axcheck_ci.log` | the axioms file again, and `axcheck.py` on it | 0, 0 |
| `Axioms1135t_ctl.log`, `axcheck_ctl.log` | sorryAx planted in `product_bound`'s line (control input), and `axcheck.py` on it (names it; must fail) | 1 |
| `MustFail1135t_ci.log`, `perbreak_t_ci.log` | the must-fail file again (81 errors, as its header now requires), and `perbreak_zv.py t` on it | 1, 0 |
| `MustFail1135t_drop.log`, `perbreak_t_drop.log` | the log without `wrong_product_bound`'s two errors (control input), and perbreak on it (must fail) | 1 |
| `MustFail1135t_stmt.log`, `perbreak_t_stmt.log` | the log with those errors moved into its statement (control input), and perbreak on it (must fail) | 1 |
| `ci_review.log` | `LEAN_NUM_THREADS=2 nice -n 10 python3 review/ci_review.py`, 2026-12-03 12:14–12:34 UTC: 113 review files pass and 239 controls are caught | 0 |
| `check_numbers.log` | `python3 check_numbers.py --selftest`, from the worktree root, 2026-12-03 12:34 UTC: 2364 of 2364 checks pass, and the selftest rejects each value shifted by one unit | 0 |
