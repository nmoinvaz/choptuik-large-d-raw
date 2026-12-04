## 15. The centre ξ = 0: its exponents, and Taylor rows there (#424)

(Proposed section for notes/RT_FORMULATION.md, for the coordinator to place. Raw output: the folder t5 makes from
`~/out424/` on the sprite; its README holds the criteria, written before the planted check and the solves.)

Issue #424. Task agent of t5 on a Fly sprite (x86-64), 2026-12-03. Code in `solver/rt/`: the new `rt_centre.py`, the
option `centre=Kc` of `rt_model.py` and `rt_mp.py`, `rt_run.py --centre Kc` with `--mutate=nocentre`, and
`rt_roots.py`, which reads Kc from a state. python-flint 0.9.0 (FLINT 3.6.0), sympy 1.14.0.

**Result. The acceptance fails, as the analysis predicted.** The centre has no bounded singular branch. Rows that impose
the equations at ξ = 0 itself move each D 50.007491 root by 2–3×10⁻¹⁴, and the roots stay non-unique:

- 32 × 121 lands −2.875×10⁻¹² and −2.871×10⁻¹² from hp from the two starts;
- 32 × 123 lands −5.710×10⁻¹² and −5.702×10⁻¹².

The acceptance asks for 10⁻¹⁴ from hp and 10⁻¹⁸ between the starts. The control without the rows misses by 2.90×10⁻¹²
and 5.73×10⁻¹², so it fires. So the weak direction that #423 found in ω₄ near ξ = 0 is not a centre branch.

### 15.1 The centre, symbolically

`rt_centre.py symbolic` (sympy, 3 s, exit 0) starts from EEG's Eq. (5) as `rt_eqs_check.py` transcribes it. Write the
unknowns as m_j = e_j + o_j, the even and odd parts in ξ, so that ω_j⁺ = o_j − e_j.

- **Which terms are singular.** Every 1/ξ of the rows acts on an odd combination only:
  - μ((D − 3)ω₁ + 2o₂) in Ω₂⁺/ξ;
  - −μ(D − 3)(D − 2)ω₁/2 in Ω₃⁺/ξ;
  - μ(D − 2)o₄ in Ω₄⁺/ξ;
  - none in (1 + P)Ω₁⁺/ξ, where ω₁′ carries the factor 2μξ, so ω₁'s equation is characteristic at the centre.

  For a polynomial state the division by ξ is therefore exact. A factored basis o_j = ξq_j spans the same polynomials
  at the same points, so it cannot change a root.
- **The exponents.** Linearize at the centre with ε_j(t) = ω_j⁻(t, 0) and d_t → ik. The odd parts and ω₁ then give

```math
\det M(r) = 2\mu^3 (r + 2)(r + D - 2)\left(\mu r^2 + (\mu + ik + \varepsilon_2 - \varepsilon_3) r - \varepsilon_2 (D - 3)(D - 2)\right).
```

  So o₂ has the exponent −2, o₄ the exponent −(D − 2), and ω₁ with o₃ the two roots of the quadratic. Ω₃'s ω₁/ξ couples
  ω₁ to o₃, so ω₁'s exponent is not −1 − ik/μ alone. With t-dependent ε_j the means enter, since the operator on ω₁'s
  coefficient is first order in t (a Floquet exponent). The even parts have the exponent 0: ε_j(t) are the free data.
- **The Taylor recursion.** Order 0 of every Ω_i⁺ vanishes identically. At order n the top coefficient of m_i enters
  with μ(n + 1 + σ_i[n + 1 odd]), σ = (2, 0, D − 2), and ω₁'s enters through the quadratic above at r = n + 1. So a
  smooth solution is fixed order by order by ε_j(t), unless n + 1 is a root of the quadratic.
- **The values.** ⟨ε₃⟩ = μ − Δ/(4π) exactly, by the formula for Δ. For a solution of the geometric problem ε₂ = ε₃ at
  the centre, since ω₂ − ω₃ = D^± ln(μ + Qξ²); on #145's roots at D 30 to 60 their means agree to 2×10⁻¹⁸. From D 30 to
  60, ⟨ε₂⟩/μ runs from −0.21 to −0.11, so it is negative. At D 50.007491 the k = 0 roots are −½ ± 17.41i. Over the
  harmonics the largest real part is −0.021, at k = 15; for large k it tends to 0 from below like
  μ⟨ε₂⟩(D − 3)(D − 2)/k². So every centre branch is unbounded. There is no bounded non-analytic branch at the centre
  like λ₂'s and λ₄'s at the horizon, and no resonance.
- **The constraint at the centre.** Ω₅⁺(t, 0) = −2μ(ε₂ − ε₃). On #145's 32 × 101 root at D 50.007491,
  2μ max_t |ε₂ − ε₃| = 3.1×10⁻¹² while the mean of ε₂ − ε₃ is 2×10⁻¹⁹. That is the level of Ω₅⁺ over the whole grid
  (2.7×10⁻¹² at ξ = 1 to 3.4×10⁻¹² at ξ = −1, #163's 3.43×10⁻¹²), so it is not a centre effect.

The check compares the derived structure with the code's series (`rt_model.centre_series`) for t-dependent coefficients,
to 1.2×10⁻¹⁴. Its two controls exit 1:

- `--mutate=coef` (rt_model's coefficient (D − 3)(D − 2)/2 of Ω₃ scaled by 1 + 10⁻³) gives 2.8×10⁻³;
- `--mutate=omega4` (sympy's μ(D − 2)/2 of Ω₄ scaled by 1 + 10⁻³) breaks parts A to D.

### 15.2 The centre rows

`--centre Kc` replaces the collocated rows of Ω₂,₃,₄⁺/ξ at the 2Kc points nearest ξ = 0 by their Taylor coefficients
of orders 0 to 2Kc − 1 at ξ = 0. The rows of (1 + P)Ω₁⁺/ξ at the Kc points of ξ > 0 nearest 0 become its odd orders
1, 3, …, 2Kc − 1.

- The coefficients come from the fields' Taylor coefficients at 0, which are the barycentric row to 0 times Dⁿ/n!, at
  200 bits. They are combined by truncated series products, with the division by ξ done exactly as a shift.
- The residual stays exactly quadratic.
- Kc = 1 imposes the equations at ξ = 0 itself. Every centre branch, with Re r < 0, violates that row.
- `--centre 0`, the default, is bit-identical to main in f64 and arb, with and without horizon rows (control:
  Kc = 1 changes 224 entries).

### 15.3 Planted checks

`rt_centre.py planted` (exit 0 at Kc = 1 and 3):

- (a) On a manufactured analytic state on 16 × 41, the rows equal sympy's Taylor coefficients at ξ = 0, to 2.6×10⁻⁵⁴
  (Kc = 1) and 2.1×10⁻⁵⁰ (Kc = 3) in arb, and to 7×10⁻¹⁶ of N in f64.
- (b) newton_mp recovers the planted root of the forced system on 32 × 41 at D 50.007491 to 2.4×10⁻⁴² and 1.0×10⁻⁴¹,
  in 5 steps.
- (c) The rows equal the Taylor coefficients of the collocated rows' polynomial to 2.9×10⁻⁵⁴ and 1.6×10⁻⁴⁹.
- `--mutate=taylor` (Ω₂'s 2(D − 1) in the series scaled by 1 + 10⁻³) gives 3.4×10⁻⁴ to 1.1×10⁻³ in (a) and (c), and the
  script exits 1. (b) passes under it, since the forced system of the mutated rows still has the root z*.
- `--mutate=forcing`, (b)'s control, forms F_c(z*) without the centre rows. Newton then does not converge in 10 steps
  (max|z − z*| 2.0×10⁻⁶), and the script exits 1.

### 15.4 The acceptance at D 50.007491

The options and starts are #163's (13.4), with the horizon rows off. hp is line 520 of `hp/data/delta_all.csv` (up8,
err 2×10⁻¹⁵).

| grid | rows | start a | start b | a − b | verdict |
|---|---|---|---|---|---|
| 32 × 121 | Kc = 1 | −2.875×10⁻¹² | −2.871×10⁻¹² | −3.9×10⁻¹⁵ | fails |
| 32 × 121 | none (`--mutate=nocentre`) | −2.898×10⁻¹² | −2.898×10⁻¹² | +4.0×10⁻¹⁶ | control fires |
| 32 × 123 | Kc = 1 | −5.710×10⁻¹² | −5.702×10⁻¹² | −8.8×10⁻¹⁵ | fails |
| 32 × 123 | none | −5.733×10⁻¹² | −5.730×10⁻¹² | −2.6×10⁻¹⁵ | control fires |
| 32 × 121, 32 × 123 | Kc = 3 (start a, outside the criteria) | −2.84×10⁻¹², −5.80×10⁻¹² | | | |

- The three predictions written before the runs hold:
  - P1: both families fail.
  - P2: each Kc = 1 root lies 2.2–2.9×10⁻¹⁴ from the control root from the same start.
  - P3: the controls repeat #163's norows roots to 0.6–6.7×10⁻¹⁵. They do not repeat them bit for bit: the solves ran
    on another machine.
- Every solve has #163's history (3 Newton steps, 7–8 min, 1.8 GB). The second step (`it 1` in the logs) jumps
  2.2×10⁻¹³ to 3.1×10⁻¹² from a residual of 2×10⁻³⁵ to 9×10⁻³⁴, a gain of at most 6×10⁻²⁴ to 2×10⁻²¹ along it. The jumps
  are the same with and without the rows (2.2 against 2.3×10⁻¹³, 3.1 against 3.1×10⁻¹²).
- The two starts' roots differ along μ (μ = max|e|) with harmonic 0 of every field, as in #145 and #163. The rows widen
  that spread from 4×10⁻¹⁶ and 2.6×10⁻¹⁵ to 3.9×10⁻¹⁵ and 8.8×10⁻¹⁵ in Δ, as #163's horizon rows did. `rt_roots.py`
  finds each pair hidden by the residual floor.

### 15.5 What this says

The centre imposes nothing that the polynomial basis leaves out. Its branches have Re r = −2, −(D − 2) and, for the
quadratic at D 30 to 60, between −1 and −0.011 (the largest, −0.011, at D 30 and k = 15), all unbounded, so the
collocation already excludes them. The rows at ξ = 0 only change how the nonlinear terms are interpolated near 0, and
that moves the root along the weak direction by 10⁻¹⁴. The weak direction #423 saw in ω₄ near ξ = 0 therefore needs
another source. One is consistent with these results: a copy of the scalar's horizon branch (H4 of notes/P7_scope.md).
It vanishes like s^λ₄ at ξ = −1, so its amplitude grows toward the centre. Its reflection there (the strong μ(D − 2)o₄/ξ
coupling, which ties m₄(ξ) to m₄(−ξ)) would keep it largest near ξ = 0. This is a reading of the structure, not a
measurement.

### 15.6 Discrepancies (reported, not fixed)

- The acceptance of #424 fails on both families; the control fires.
- notes/P7_scope.md §3.2, row 3 (a hand reading) lists the 1/ξ terms of Ω₂ and Ω₄ only. Ω₃'s −μ(D − 3)(D − 2)ω₁/(2ξ)
  couples ω₁ to the odd part of ω₃, with the quadratic exponents above. They are unbounded at D 30 to 60, so that
  row's conclusion ("not expected") stands.
- `rt_mpsolve.py` calls `multidouble._dd_dot`. The package at the commit hp/pyproject.toml names (version 6.4.0) exports
  only `dd_dot` and its Rust `_md.dd_dot`. A fallback was added (#424).

### 15.7 Reproduction

From the repository root, RAW the raw-data repository and OUT the task's folder:

```
python3 solver/rt/rt_centre.py symbolic RAW/I145-mac/cont/cont_32x101_D50.0075_32x101.npz   # exit 0; --mutate=coef, omega4 exit 1
python3 solver/rt/rt_centre.py planted --raw RAW --Kc 1      # exit 0, about 1 min; --mutate=taylor exits 1
python3 solver/rt/rt_run.py --start RAW/I145-mac/cont/cont_32x101_D50.0075_32x101.npz --grids 32x121 --solver mp \
    --tol 1e-12 --max_products 250 --refresh_dz 1e-5 --patient --it_max 20 --full_below 1e-4 --newton_tol 1e-40 \
    --resample_mp --centre 1 --out OUT --tag a_32x121       # -2.875e-12 from hp, exit 1 (about 8 min)
python3 solver/rt/rt_grids.py OUT/a_32x121.jsonl OUT/b_32x121.jsonl --D 50.007491 --tol 1e-14 --tol_ab 1e-18   # exit 1
```
