# #424 report: the RT centre ξ = 0 (task agent of t5, Fly sprite, 2026-12-03)

**Verdict: the acceptance fails on both families, and the control fires.** Centre Taylor rows (`--centre 1`) move
each D 50.007491 root by 2.2–2.9×10⁻¹⁴ and leave it non-unique.

- 32x121 lands −2.875×10⁻¹² and −2.871×10⁻¹² from hp from the two starts.
- 32x123 lands −5.710×10⁻¹² and −5.702×10⁻¹².

The acceptance needs 10⁻¹⁴ from hp and 10⁻¹⁸ between the starts. The analysis predicted this failure before the runs
(prediction P1 in README.md). The centre has no bounded singular branch: every Frobenius exponent there has Re r < 0,
so a polynomial basis already excludes all of them, and rows at ξ = 0 add no condition the collocation lacks.

The proposed notes section is `RT_FORMULATION_s15_draft.md` (for notes/RT_FORMULATION.md §15). The criteria, written
before the planted check and the solves, and the results appended after them are in `README.md`.

## What changed (worktree ~/w424, main b88ef02a, uncommitted; `w424.diff` holds the diff of the tracked files)

| file | change |
|---|---|
| `solver/rt/rt_centre.py` (new) | `symbolic [STATE] [--mutate=coef\|omega4]`: the sympy analysis at ξ = 0 (A: the 1/ξ terms by parity; B: the Frobenius determinant; C: the Taylor recursion to order 6; D: rt_model's centre series against sympy for t-dependent coefficients; E: the Ω₅ centre identity and the exponent table on a state). `exponents STATE...`. `planted --raw RAW [--Kc] [--mutate=taylor\|forcing] [--out]`: planted checks (a) to (c). |
| `solver/rt/rt_model.py` | `RT(..., centre=Kc, centre_mut=1.0)`. With Kc ≥ 1 the collocated rows of Ω₂,₃,₄⁺/ξ at the 2Kc points nearest ξ = 0 are replaced by their Taylor coefficients of orders 0 to 2Kc − 1 at ξ = 0, and the rows of (1 + P)Ω₁⁺/ξ at the Kc points of ξ > 0 nearest 0 by its odd orders 1, 3, …, 2Kc − 1. The division by ξ is done exactly, as a shift of the series. New `xshift`, `centre_series`, `RT._centre_setup`, `RT.centre_rows`. Kc = 0, the default, is main's residual bit for bit. |
| `solver/rt/rt_mp.py` | The same rows in arb (`RTmp(..., centre=Kc)`, `centre_rows_m`). Their Taylor rows come from the barycentric row to 0 and Dx. |
| `solver/rt/rt_run.py` | `--centre Kc` (default 0), `--mutate=nocentre` (drops the rows: Kc = 0), and `centre` in the records and states. |
| `solver/rt/rt_roots.py` | Reads Kc from the states and refuses a pair with different Kc. |
| `solver/rt/rt_mpsolve.py` | A fallback for `multidouble._dd_dot` (discrepancy 1 below). |

A factored basis (o_j = ξq_j) spans the same polynomials at the same points, so it cannot change a root. It was not
run.

Helper scripts in `scripts/`:

- `check_kc0_identical.py`: Kc = 0 against main's rt_model and rt_mp, copied to `scripts/main_rt/`.
- `omega5_where.py`: where Ω₅⁺ peaks on a state.
- `rt_centre.py.copy`: a copy of the new file, which `w424.diff` lacks because it is untracked.

## Commands, exit codes and wall times

Environment for every command: `cd ~/w424; export MULTIDOUBLE_SITE=~/out424/mdsite`. Every command ran under
`nice -n 10 ~/venv/bin/python`, with at most 4 processes at once. RAW = ~/raw, a sparse clone of the raw-data repository
at 94cfb5e5, with I145-mac and I163-mac added to its sparse set (nothing written there).

| command | log | exit | wall |
|---|---|---|---|
| `solver/rt/rt_mpsolve.py --selftest` (the multidouble path, after the fallback) | `env_mpsolve_selftest.log` | 0 | 4 s |
| `rt_centre.py symbolic RAW/I145-mac/cont/cont_32x101_D50.0075_32x101.npz` | `checks/symbolic.log` | 0 | 3 s |
| the same with `--mutate=coef` (control) | `checks/symbolic_mutate_coef.log` | 1 (D fails, 2.8×10⁻³) | 3 s |
| the same with `--mutate=omega4` (control) | `checks/symbolic_mutate_omega4.log` | 1 (A to D fail) | 4 s |
| `rt_centre.py exponents` on #145's 32x101 states at D 30, 40.02, 50.007, 55.00, 60.00 and the 32x121 state at D 30 | `checks/exponents_D30_60.log` | 0 | 1 s |
| `scripts/check_kc0_identical.py ~/w424 scripts/main_rt STATE` (Kc = 0 against main, f64 and arb, K = 0 and 7) | `checks/kc0_identical.log` | 0 (0 of 11425 differ) | 4 s |
| the same with `--mutate=centre1` (control) | `checks/kc0_identical_mutate_centre1.log` | 1 (224 differ) | 4 s |
| `rt_centre.py planted --raw RAW --Kc 1` | `checks/planted_Kc1.log` | 0 | 66 s |
| `rt_centre.py planted --raw RAW --Kc 3` | `checks/planted_Kc3.log` | 0 | 72 s |
| `planted --Kc 1 --mutate=taylor`, `--Kc 3 --mutate=taylor` (controls of (a), (c)) | `checks/planted_Kc{1,3}_mutate_taylor.log` | 1, 1 | 48 s, 40 s |
| `planted --Kc 1 --mutate=forcing` (control of (b), added after the runs) | `checks/planted_Kc1_mutate_forcing.log` | 1 ((b) fails) | 570 s |
| `planted --Kc 1`, rerun after that change | `checks/planted_Kc1_rerun.log` | 0 (the same numbers) | 73 s |
| `scripts/omega5_where.py` on start a | `checks/omega5_where.log` | 0 | — |
| 10 solves: `run_one.sh acc TAG START GRID KC [--mutate=nocentre]` (rt_run.py with #163's options, below) | `acc/*.log`, `worker_*.stdout` | 1 each (rt_run's hp check at 1e-12, as in #163) | 427–487 s each |
| `run_verdicts.sh` (rt_grids.py for criteria 1–3, P2 and P3; rt_roots.py on each pair) | `fit/*.log` | below | 29 s in all |

The rt_run.py options are #163's: `--solver mp --tol 1e-12 --max_products 250 --refresh_dz 1e-5 --patient --it_max 20
--full_below 1e-4 --newton_tol 1e-40 --resample_mp`, horizon rows off. The starts are:

- a: `RAW/I145-mac/cont/cont_32x101_D50.0075_32x101.npz`;
- b: `RAW/I145-mac/fol/fol_32x141_D50.0075_32x141.npz`.

Both are resampled exactly to the grid. Wall times per solve (`== ... exit 1 TAG, wall` in `worker_*.stdout` and
`acc_b_32x123.stdout`):

| solve | 32x121 | 32x123 |
|---|---|---|
| a, Kc = 1 | 451 s | 456 s |
| b, Kc = 1 | 427 s | 470 s (the pilot) |
| a, nocentre | 427 s | 439 s |
| b, nocentre | 454 s | 466 s |
| a, Kc = 3 (outside the criteria) | 481 s | 487 s |

Each solve took 3 Newton steps to a final max|F| of 1.6×10⁻⁴¹ to 1.3×10⁻⁴⁸, with 58 to 79 products per step and a peak
of 1.72 to 1.77 GB. The pilot (b, 32x123, Kc = 1) ran first, under the 2 h cap. Worker A (32x121) started once the
pilot's first Newton step had taken 144 s, and worker B (32x123) when the pilot ended at 470 s.

Exit codes of `run_verdicts.sh`, from `fit/`:

- `acc_32x121`, `acc_32x123`: 1 (criteria 1 and 3 fail).
- `acc_32x121_nocentre`, `acc_32x123_nocentre`: 1 (the control fires).
- `p2_*`: 0.
- `p3_*`: 1, only because rt_grids also checks against hp at 1e-14. P3 itself is read from their A − B column.
- `roots_*`: 0.

## Acceptance (Δ − Δ_hp at D 50.007491)

hp is line 520 of `hp/data/delta_all.csv`: D 50.007491, Δ 1.841631133202264441563002295340001, kind dd, err 2×10⁻¹⁵
(a check), source data/delta_dd.csv:up8. The column a − b comes from the 30-digit Δ strings.

| grid | rows | start a | start b | a − b | verdict |
|---|---|---|---|---|---|
| 32x121 | Kc = 1 | −2.875×10⁻¹² | −2.871×10⁻¹² | −3.92×10⁻¹⁵ | criterion 1 fails |
| 32x121 | none (`--mutate=nocentre`) | −2.898×10⁻¹² | −2.898×10⁻¹² | +3.96×10⁻¹⁶ | control fires (> 10⁻¹²) |
| 32x123 | Kc = 1 | −5.710×10⁻¹² | −5.702×10⁻¹² | −8.76×10⁻¹⁵ | criterion 3 fails |
| 32x123 | none | −5.733×10⁻¹² | −5.730×10⁻¹² | −2.62×10⁻¹⁵ | control fires |
| 32x121 | Kc = 3 (outside the criteria) | −2.84×10⁻¹² | | | |
| 32x123 | Kc = 3 (outside the criteria) | −5.80×10⁻¹² | | | |

The predictions written before the runs:

- **P1 holds:** both families fail.
- **P2 holds:** each Kc = 1 root lies 2.24 to 2.85×10⁻¹⁴ from the control root from the same start (written: within
  10⁻¹¹).
- **P3 holds:** the controls lie 5.6×10⁻¹⁶ to 6.7×10⁻¹⁵ from #163's norows roots (`RAW/I163-mac/acc/*_mutnorows.jsonl`;
  written: within 10⁻¹⁴).

Every number above is a difference between two computed roots, or between a root and hp's value. None is an error
bar.

Diagnostics, outside the criteria:

- The jump happens at the second Newton step (`it 1` in the logs): 2.2×10⁻¹³ to 3.1×10⁻¹² from a residual of 2×10⁻³⁵ to
  9×10⁻³⁴. It is the same with and without the centre rows (start a on 32x121: 2.2 against 2.3×10⁻¹³; start b:
  3.1×10⁻¹² in both).
- `rt_roots.py` finds every pair hidden by the residual floor. max|z₂ − z₁| is:
  - 2.75×10⁻¹⁶ (121, Kc = 1), against 5.2×10⁻¹⁷ without the rows;
  - 8.40×10⁻¹⁶ (123, Kc = 1), against 2.3×10⁻¹⁶ without the rows.

  Every pair differs along μ, which carries max|e|, with harmonic 0 of every field leading, as in #145 and #163. The
  centre rows widen the spread between the starts, as #163's horizon rows did.

## Planted checks (criterion 0, before the acceptance runs)

`rt_centre.py planted`, exit 0 at Kc = 1 and at Kc = 3:

- (a) On a manufactured analytic state on 16x41, the rows equal sympy's Taylor coefficients: 2.6×10⁻⁵⁴ and 2.1×10⁻⁵⁰
  in arb, and 6.4 and 7.1×10⁻¹⁶ of N in f64 (written: < 10⁻³⁰ and < 10⁻¹²).
- (b) The forced system F_c(z) − F_c(z*) on 32x41 at D 50.007491, through newton_mp with the LUdd preconditioner,
  returns z* to 2.4×10⁻⁴² and 1.0×10⁻⁴¹ in 5 steps (written: < 10⁻³⁰ within 10).
- (c) The rows equal the Taylor coefficients of the collocated rows' polynomial: 2.9×10⁻⁵⁴ and 1.6×10⁻⁴⁹.

The controls:

- `--mutate=taylor` gives 3.4×10⁻⁴ to 1.1×10⁻³ in (a) and (c), and the script exits 1. (b) passes under it, as it must:
  the forced system of the mutated rows still has the root z*.
- (b) had no control of its own in the first runs. `--mutate=forcing`, added at the end, forms F_c(z*) without the
  centre rows. The forced system then has no root at z*, and
  Newton does not converge: max|F| goes from 5.6×10⁻⁴ to 1.0 in 10 damped steps, and max|z − z*| is 2.0×10⁻⁶. (b) fails
  and the script exits 1 (570 s), while (a) and (c) pass, as they must. The rerun of `planted --Kc 1` after the change
  repeats its first run's numbers.

## Symbolic results (detail in the draft §15.1)

- **The singular terms.** Every 1/ξ term acts on an odd combination:
  - μ((D − 3)ω₁ + 2o₂) in Ω₂⁺;
  - −μ(D − 3)(D − 2)ω₁/2 in Ω₃⁺;
  - μ(D − 2)o₄ in Ω₄⁺;
  - none in (1 + P)Ω₁⁺, where ω₁′ has the factor 2μξ.

  So for polynomials the division is exact.
- **The exponents.** The determinant is 2μ³(r + 2)(r + D − 2)(μr² + (μ + ik + ε₂ − ε₃)r − ε₂(D − 3)(D − 2)), with
  ε_j = ω_j⁻(t, 0). The even parts have the exponent 0: they are the free data.
- **The values on #145's states.** ⟨ε₂⟩/μ runs from −0.21 to −0.11 at D 30 to 60, so every exponent has Re r < 0: −2,
  −(D − 2), and the quadratic's roots between −1 and −0.011. At D 50.007491 the k = 0 roots are −½ ± 17.41i, and the
  largest Re r is −0.021, at k = 15.
- **No resonance.** A smooth solution is fixed order by order by ε_j(t).
- **The Ω₅ constraint.** Ω₅⁺(t, 0) = −2μ(ε₂ − ε₃). On start a, 2μ max_t|ε₂ − ε₃| = 3.1×10⁻¹². Over ξ, |Ω₅⁺| runs
  from 2.7×10⁻¹² at ξ = 1 to 3.4×10⁻¹² at ξ = −1, so the constraint's residual is not concentrated at the centre.

## Discrepancies (reported, not fixed except where noted)

1. **rt_mpsolve and the multidouble package.** `solver/rt/rt_mpsolve.py` (main) calls `md._dd_dot`. The multidouble
   Python package at the commit hp/pyproject.toml names (372709037a16, version 6.4.0) exports only `dd_dot`, whose Rust
   function `_md.dd_dot` is the unchecked one. So main's mp solver does not run with that package. I added a fallback
   in `_multidouble()` (4 lines) and ran `rt_mpsolve.py --selftest` (exit 0, error 1.97×10⁻⁴⁰). Someone should confirm
   that `_md.dd_dot` is the function the Mac runs of #145 and #163 used.
2. **notes/P7_scope.md §3.2, row 3** (a hand reading) lists the 1/ξ terms of Ω₂ and Ω₄ only.
   - Ω₃'s −μ(D − 3)(D − 2)ω₁/(2ξ) couples ω₁ to o₃, which gives the quadratic pair of exponents. Its conclusion
     ("not expected") stands, since the pair is unbounded.
   - notes/RT_FORMULATION.md §13.1 gives ω₁'s centre exponent as −1 − ik/μ. That holds without the coupling; with it,
     ω₁ and o₃ share the quadratic's roots.
3. **The controls against #163.** They are not bit-identical to #163's norows roots: up to 6.7×10⁻¹⁵ in Δ, on this x86
   sprite against #163's Mac. That is within P3's 10⁻¹⁴.
4. **Ω₅ and ε₂ − ε₃.** max_t|ε₂ − ε₃| at the centre grows with D: 1.15×10⁻¹¹ at D 30, 5.68×10⁻¹¹ at D 60. Its mean
   stays at 2×10⁻¹⁹ to 2×10⁻¹⁸, so the size is the t-truncation level. An earlier line of my draft said the constraint
   residual sits at the centre. `omega5_where.log` showed that it does not, and the draft is corrected.
5. **My own mislabeled logs.** Three planted logs were written with zsh not splitting `$args`, so all three ran Kc 1
   without a mutation, under other names. They are kept in `checks/discarded_unsplit_args/` (NOTE.txt) and were rerun
   with explicit arguments. `checks/planted.jsonl` holds the records of all runs, including those three, whose
   `mutate`/`Kc` fields show what really ran.

## Not run

- `check_numbers.py --selftest`: it needs hpkernel, which is not built here and must not be built. No number in the
  README, the paper or the proof notes was changed.
- The factored basis: it is equivalent to the present one, as stated above.

## Library versions

- Python 3.14.4 (~/venv), python-flint 0.9.0 (FLINT 3.6.0), numpy 2.5.4, scipy 1.18.1 (scipy-openblas 0.3.31.dev),
  sympy 1.14.0, mpmath 1.3.0.
- multidouble's Python package 6.4.0, built with uv and maturin (cargo/rustc 1.99.1) from
  git+https://github.com/nmoinvaz/multidouble@372709037a16909a23686d0f53b80f43eb550147 (hp/pyproject.toml's commit)
  into `~/out424/mdsite`, used through MULTIDOUBLE_SITE (`build/mdsite_build.log`). ~/venv was not changed. hp and
  hpkernel were not built.
- The machine is a Fly sprite (x86-64, 8 cores, 16 GB), shared with one other task agent.

## For t5

- `acc/`, `checks/`, `fit/`, the `*.stdout` files, `README.md` and the queue files are the raw output, for a raw folder
  such as `I424-sprite/`. README.md's first line is already in the `# <folder>: ...` form under that name.
- `mdsite/` and `build/` are the multidouble build. They are not task output, and `mdsite/` should not go into the raw
  repository.
- `RT_FORMULATION_s15_draft.md` is the proposed notes text. As a README sentence (agents do not edit the README), I
  propose: "Rows that impose the equations at the centre ξ = 0 move the D 50.01 root by 3×10⁻¹⁴ and do not make it
  unique: the centre's exponents all have negative real part, so the collocation already excludes them (#424)."
