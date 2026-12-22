# Report: D 50, M = 3 truncated join, Krawczyk test (#89, first step)

Started 2026-12-22 12:30 UTC (`start.txt`), finished 15:03 UTC (`date -u`). Branch `wip/i89-m3` in `~/w89a`, patches in `~/out89a/patches/`,
raw output in `~/out89a/I89-sprite/` (for the raw-data repository: `I89-sprite/`, README first line `# I89-sprite: ...`).

## Verdict

**Certified (computer-assisted), M = 3 truncated, D 50, x_l = 0.7, with the trusted code named below.** The 10 rows of the M = 3 collocation
system of form S (§11.1) have exactly one zero in the box |Δy_j| ≤ 10⁻²⁰⁰ (hp's scaled unknowns) around the polished stored solution, and Δ at
that zero lies in

    [1.77735176818727302559604961829413387690516065075978263799146, 1.77735176818727302559604961829413387690516065075978263799147]

(60 digits, endpoints rounded outward; half-width 4.3·10⁻²⁰⁴). Nothing is said about the full equations: the truncation in the harmonics is
not controlled, and the point is not a certified critical solution.

- **Step 1 (what is solved, resonance):** nothing is dropped at order N = 24. Every divisor of both recurrences is nonzero at every order: the P_k
  divisor L_k = ωD_o + diag(kα_i − β_i) is invertible for all k > β_max/α_min = 29.5 by a real-part inequality (D_o antisymmetric), and for
  k ≤ 320 the arb inverse exists, σ_min(L_k) ≥ 0.0595 (k = 27). The theorem is not false for this reason. (Note 13.1, 13.2.)
- **Step 2 (tails):** the plain induction on the recurrence (every sum a triangle bound) grows 2.2 (horizon) and 2.3 (centre) per order,
  radius 0.46 and 0.44, so it cannot reach t_l = 0.51 or x_l = 0.7. I proved the tails instead by a different route: the series' equations
  written without derivatives on the right (Q′ = …, tP′ = …, x∂ₓ… = …), a strictly causal map T on (Q, P, c, X) / (p, m, c, X), and an
  invariant-ball argument in ℓ¹ with weight t_l (horizon) and x_l (centre): if T(ŷ + e) − ŷ on orders > K0 has norm ≤ r whenever ‖e‖ ≤ r, then the true
  tail has norm ≤ r (causality, induction on the order). The image's norm is bounded by a calculus of truncated series with explicit
  error bounds (`th_tail`), for values and for all tangents. It closes at ks = 320 (contraction factor 0.81) and K = 620 (0.61); at K0 = 60 the factors
  are 25 and 6.3. It also checks T(series) = series on every order ≤ K0 (values and tangents), which ties the code's recurrences to the equations.
- **Step 4 (Krawczyk):** r = 10⁻²⁰⁰, ‖Y‖∞ = 1.13·10⁵, ‖Y F_s(z₀)‖∞ = 4.28·10⁻²⁰⁴, ‖I − Y J_s(X)‖∞ = 1.93·10⁻⁴¹: passes.
- **The box is not 10⁻³⁰.** At r = 10⁻³⁰ the first quantity to fail is ‖I − YJ‖∞ = 1.85·10¹⁰⁰ (series to order 220 with the older tail assumption TH,
  `--scan`); with the theorem the series over the box is too wide for the inverse of 1 + X to be formed (‖X − X₀‖ = 3.6·10¹³³). Cause: with ball
  parameters the horizon series' balls widen by about 4.6 per order, against the tangents' true growth 1.16, so J over a box has radius about
  10¹⁵⁹ r at ks = 320; the theorem needs ks ≥ 300 and K ≥ 500, so r has to be ≤ 10⁻¹⁷⁰. A larger box needs second-order bounds that do not widen.

## Trusted code (what the certificate rests on)

1. python-flint 0.9.0 (FLINT 3.6.0 / Arb) ball arithmetic: `arb`, `arb_poly`, `arb_series.inv`, `arb_mat.inv`, `arb.sin/cos`.
2. `horizon()` and `centre()` of `solver/factored_s/join2_krawczyk.py` (arb ports of join2_mp.py's recurrences, with tangents) compute the Taylor
   coefficients of the equations of note 13.1/13.3. This is *checked*, not proved: T(series) agrees with the series, every difference ball
   containing 0, on every order ≤ K0, values and all tangents (check 5); the series satisfy E1, E3, E4 to 10⁻²⁶¹ or better at five points (check 2); mutations
   of either side fail.
3. The calculus of `th_tail` (norm inequalities: product, shifts, integral, Neumann inverse with the larger-weight tail, M_k⁻¹) and the strict
   causality of T (hand-checked: the P_k dependence of q_k cancels exactly because c₀ = z₀ = 1; G^rem is formed with the order-zero part removed
   before any norm).
4. numpy object-array `einsum`/`dot` as plain sums of arb objects (any summation order encloses).

## Commits (`git log origin/main..HEAD`)

```
15823ae7 notes: FACTORED_FORM_S 13, name the raw-output folder
a74b1fb3 notes: FACTORED_FORM_S 13, the independent solution at x_l 0.65 lies inside the enclosure
6fc780a2 notes: add FACTORED_FORM_S 13, a Krawczyk test of the M = 3 join at D 50 (#89)
5d23819f join2_krawczyk: log the tail theorem's numbers over the box
659aab52 join2_krawczyk: adaptive weights for the tail theorem, CSV rows, checks
01309155 join2_krawczyk: tail theorem for both series (WIP)
fcc61187 join2_krawczyk: divisors, Krawczyk, checks (WIP)
605ae7c2 join2_krawczyk: arb port of both series, tangents, tail model (WIP)
```

Files: `solver/factored_s/join2_krawczyk.py`, `join2_krawczyk.csv`, `notes/FACTORED_FORM_S.md` (§13 only), and the two files `make_doc_index.py write` regenerates
(`SOFTWARE.md`, `notes/README.md`). No other file was edited. (The first three commits were made before the runs, the script's rules in its docstring.)

## Commands, exit codes, decisive lines

All from `solver/factored_s/`; Z = `z50_ks320_K620.json`; logs in `I89-sprite/`.

| command | exit | decisive line |
|---|---|---|
| `--polish --state=m3a_D50_M3_xl0.7.json --ks=320 --K=620 --steps=4 --bits=1700 --out=z_repro.json` | 0 | step 3: max\|F_s\| 2.34·10⁻³⁷², and its Δ equals Z's to the last digit (`repro_polish.log`) |
| `--divisors --state=Z` | 0 | σ_min(L_k) ≥ 0.0595 at k = 27; Re part positive from k > 29.49; \|X₀\| ≤ 0.0046 |
| `--check --state=Z --K=620 --bits=1700 --digits=210` | 0 | PASS 1 (2.2·10⁻⁹¹, 8.1·10⁻¹²⁰), 2, 3 (2.6·10⁻¹⁹⁸), 4, 5 (r_v 8.5·10⁻²¹¹ horizon, 4.7·10⁻²¹⁰ centre) |
| `--check … --mutate=NAME`, NAME = centre, hsign, horizon, divisor, tail, jac, state, tsign | 1 each | every one fails the checks listed in note 13.5 |
| `--certify --state=Z --K=620 --KF=620 --r=1e-200 --bits=1700 --digits=210 --iters=1 --csv=…` | 0 | passed: ‖I − YJ‖∞ 1.93·10⁻⁴¹, Δ in [...146, ...147] |
| the same with `--r=1e-30` | 1 | FAILED before the test could be formed: Neumann condition fails, rest 3.57·10¹³³ |
| the same with `--mutate=box` (start 10⁻³ away) | 1 | \|Y F_s(z₀)\| 2.4·10⁻³ is not below r |
| the same with `--bits=850` (half) | 1 | \|Y F_s(z₀)\| 1.5·10⁻⁹⁹ is not below r (widens, does not pass) |
| `--scan` (TH tails, 1000 bits) | 0 | largest r that passes: 10⁻¹⁴⁰ (ks_J 220), 10⁻¹²⁰ (180), 10⁻¹⁰⁰ (140), 10⁻⁸⁰ (100), none (80) |
| `--majorant` | 0 | growth per order 2.195 (horizon, radius 0.456), 2.301 (centre, radius 0.435) |
| `wrap_prose.py --since origin/main`, `proof_status_lint.py`, `check_links.py`, `make_doc_index.py check`, `solver/proof/check_la_sites.py` | 0 each | 0 files gained long lines; 0 broken links; check: pass; 0 sites left |

(c) of step 5: the independent mpfr solution of `join2_mp.py` at x_l = 0.65 (ks 480, K 700) is 4.6·10⁻²¹⁹ from the certified midpoint, inside the
enclosure; at x_l = 0.75 it agrees with arb's solution of the same truncated system to 4.8·10⁻²⁰⁰. A second *certified* place was not made.

## Forecast scored

See note 13.6 and `forecast.md`. Wrong: ‖I − YJ‖∞ at r = 10⁻³⁰ (forecast 10⁻²⁰, measured 10¹⁰⁰), the pass at r = 10⁻³⁰, x_l = 0.65 closing at ks 320.
Met: the plain induction's radius, the centre theorem closing, ‖I − YJ‖∞ at 10⁻²⁰⁰, the time of a pass (9 min).

## Not done

- A box larger than 10⁻¹⁷⁰ (needs second tangents with a bound that does not widen, or Taylor models).
- A *proof* that `horizon`/`centre` equal the equations of 13.3 (checked to ball radius on every order up to K0, not proved).
- A second certified x_l (0.65 needs ks 480 and 2300 bits; 0.75 is excluded by the centre's inverse of x − c at c₀ = 0.868).
- D 300: forecast about 20 hours per pass (ks ≈ 1900, K ≈ 3200, 5000 bits, 7 tangents), not run. D 30: not needed (D 50 passed).
- The full equations (M > 3), hp's 2π and d/dθ matrices.

## Anything wrong in the notes

- §12.2's D 50 row (σ_min 2.0·10⁻⁵ at x_l 0.7) is consistent with ‖Y‖ = 1.13·10⁵ here. The stored `m3a_D50_M3_xl0.7.json` is the solution of the ks = 82 truncated
  system (its horizon tail is 2·10⁻⁶⁸); Newton at ks 320, K 520 moves it by 4·10⁻⁶⁵ in the scaled unknowns.
- §11.6/§12.1 describe the band E¹A₁ as part of the a = 0 series at orders ≥ N. At the solution its amplitude is zero to the arithmetic (U_k falls 0.44 per order to
  10⁻¹⁰⁷ at k = 220); the band is the *response* (tangent coefficients grow 1.16 per order from order 24).
- The 420 bits of the task are not enough: balls of the recurrence widen 4.6× per order (coefficient radius 10⁻²⁰ at order 106).

## Proposed findings row (≤ 400 characters)

`F838 | #89 | certified (computer-assisted; M = 3 truncated; trusted code named) | The M = 3 collocation system of form S at D 50, x_l 0.7, has one zero in the box of scaled radius 1e-200 around the stored solution, Δ in [1.77735176818727302559604961829413387690516065075978263799146, …147] (width 1e-203); tails by a theorem, Krawczyk at 1700 bits; says nothing of the full equations | notes/FACTORED_FORM_S.md 13`

## Proposed issue comment

> #89, first step: the M = 3 truncated collocation system of form S at D 50 (x_l = 0.7) has exactly one zero in the box of scaled radius 10⁻²⁰⁰ around the stored
> solution, with Δ ∈ [1.77735176818727302559604961829413387690516065075978263799146, …147] (certified, computer-assisted, arb at 1700 bits; trusted code and
> what it leaves open for #89 in notes/FACTORED_FORM_S.md §13). It says nothing about the full equations: the truncation in the harmonics is not controlled.
> No divisor vanishes at any order of either series (L_k's smallest σ_min is 0.0595 at k = 27), so nothing is dropped at order N = 24. The tails of both series are
> bounded by a theorem (the series' equations as a strictly causal map, an invariant ball in ℓ¹), values and tangents; the plain induction on the recurrence
> cannot reach x_l (growth 2.2 per order, radius 0.46 < t_l = 0.51). The box is 10⁻²⁰⁰, not 10⁻³⁰: ball arithmetic widens the horizon series 4.6× per order, so at
> r = 10⁻³⁰ ‖I − YJ‖∞ is 10¹⁰⁰; a larger box needs second-order bounds that do not widen. D 300 would take about 20 hours per pass (not run). Script
> `solver/factored_s/join2_krawczyk.py`, result `join2_krawczyk.csv`, raw `I89-sprite/`.
