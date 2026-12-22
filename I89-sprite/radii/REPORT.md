# Report: #89, a usable uniqueness radius for the M = 3 join at D 50 (branch wip/i89-radii)

Started 2026-12-22 17:30 UTC (`start.txt`), written 19:21 UTC.

## Verdict

**No uniqueness radius was certified.** A radii polynomial in the weighted ℓ¹ space was set up and proved (notes/FACTORED_FORM_S.md
13.8.1) and the parts that are point data were computed in arb. Z₁ < 1 was reached for both tails (certified, computer-assisted,
at the stored point). The finite-order block of the approximate inverse, its norm, ‖C‖ and Z₂ were not formed, so there is no
smallest or largest r, no enclosure of Δ better than §13.4's, and no D interval from the argument.

What decides r (numerical evidence, `--resolvent`): the finite-order Green function of the **horizon** recurrence. The exact Green function of the horizon block was computed for all 3849 unit impulses (arb, 1000 bits): the largest column is 2.985·10¹³
(field X, sample 0, order 19; the divisor window k = 20 to 30 of §13.2, σ_min(L₂₇) = 0.06), 8.0 for orders ≥ 100. The centre's
(52 sampled columns) is 21. The majorant bound that §13.4's 4.6 per order stands for would have given 10¹²⁸ for the centre. With that block
r is forecast as 0.04/(3.0·10¹³ C₂): 10⁻³⁰ is not excluded, 10⁻¹⁵ is not reached. The Jacobian itself moves slowly (finite
differences: ‖Y ΔJ‖/r = 62 to 6.7·10³ over 30 directions, 20 random), so the true radius of a Krawczyk test with the exact J is about 1.5·10⁻⁴.

D: the join map has a pole at D* = 50.2759 (det L₂₇ = 0). Newton does not converge at D*, and converges on both sides. The branch z(D)
is smooth through it. A cover of 49 to 51 by intervals on which the argument holds must leave out (50.24, 50.32).

Nothing here says anything about the full equations: the object is the M = 3 truncated system.

## Branch commits (origin/main..HEAD; patches in `~/out89b/patches/`)

```
f2a1025c join2_radii: finite-difference measure of how far J moves
bffa3e60 join2_radii: gate, tangent norms, assembled radii polynomial
ac2d1892 join2_radii: resolvent samples, divisors over D, assembled test
08701677 join2_radii: write the radii table and document the commands
03042d95 notes: FACTORED_FORM_S 13.8, a radius in the weighted l1 space (#89)
4875c08e join2_radii: complete horizon Green function, 30 finite-difference directions
```
(hashes as of writing; `git log --oneline origin/main..HEAD`.) Files: solver/factored_s/join2_radii.py (new), join2_radii.csv (new, written by
`--assemble --csv`), notes/FACTORED_FORM_S.md (13.8 only, 110 lines), SOFTWARE.md (folder count 13 → 14, written by make_doc_index.py).
join2_krawczyk.py is untouched; join2_radii.py imports it and compiles copies of `horizon` and `centre` with 4 lines added (impulses).

## Commands, exit codes, decisive lines (all from `solver/factored_s/`, state `z50_ks320_K620.json` = §13's Z)

| command | exit | decisive line |
|---|---|---|
| `join2_krawczyk.py --check --state=Z --K=620 --bits=1700 --digits=210` (step 1) | 0 | `PASS 5 ... horizon r_v 8.53e-211 ... factor 0.811, centre r_v 4.72e-210, factor 0.606` |
| `join2_krawczyk.py --certify ... --r=1e-200 --bits=1700 --digits=210 --iters=1` (step 1) | 0 | Δ in [1.77735176818727302559604961829413387690516065075978263799146, ...147]: same as §13.4 |
| `join2_radii.py --fd` (3 seeds × 2 directions × r 1e-2..1e-6; 2 × 5 coordinate directions; 2 seeds × 7 directions, r 1e-4) | 0 (a small rerun exits 0; the long runs' CSVs are complete) | ‖Y ΔJ‖/r 62 to 6.7·10³ (random 7.6e2 to 6.7e3, 20 of them); I − YJ = 0.25..0.67 at r = 1e-4 |
| `join2_radii.py --gate ... --rho_h=0.51,0.53 --rho_c=0.7,0.72` and `--rho_h=0.54` | 0 | h: λ 0.8112 / 0.8882 / 0.9301, c: 0.6058 / 0.9563; coupling 0.49 (h 0.53), 1.2e-3 (h 0.54), 2.8e-3 (c 0.72) |
| `--gate --ks=400 --K=720 --bits=2000 ...` (second K0) | 0 | λ_h 0.663 (0.54), 0.694 (0.55); λ_c 0.8235 (0.72); coupling 1.3e-5, 8e-9, 1.7e-4 |
| `join2_radii.py --resolvent --which=h` (63 + 208 sample columns, then 8 chunks of ≤ 41 orders: 3849 columns, 1000 bits) | 0 (small rerun) | all columns: largest 2.985·10¹³ (X, comp 0, order 19); 4.0 to 11 for chunks from order 82 on |
| `join2_radii.py --resolvent --which=c` (52 columns, K 520) | 0 | largest 20.6 (order 2) |
| `join2_radii.py --ddiv --lo=49 --hi=51 --w=0.02 --tube=1e-7` | 1 (by design: a pole interval) | inverse of L₂₇ fails on (50.24, 50.32); smallest σ_min bound elsewhere 0.0144 |
| `join2_krawczyk.py --polish --D=...` (18 values of D 49..51, ks 100, K 160) | 0 | D line, `~/out89b/dline/` |
| polish at D 50.27, 50.28, 50.2759, 14 steps | 0 | F_s 8.5e-238, 4.3e-246, and 3.6e-4 at D 50.2759 |
| `join2_radii.py --assemble ... --z2fin=5e4 --csv=join2_radii.csv` | 0 | `P(r) < 0 for r in (1.366e-99, 8.163e-07)`, conditional on H2, H3 |
| control `--gate --mutate=tsign` | 1 | `FAIL (h, weight 0.54): T(series) differs from the series on an order <= K0 ([4.59e+193 ...])` |
| control `--assemble --mutate=notail` | 1 | `Z1 >= 1: no radius` |
| control `--assemble --mutate=z2div` | 1 | `finite differences: largest 6.735e+03 against Z2fin 5.000e-02: FAIL` |
| control `--gate --mutate=box`, then `--assemble --gate_mutate=box` | 0 then 1 | `‖Y F_s‖ 0.002377`; `no negative value (discriminant -4.759e+02)` |
| `wrap_prose.py --since origin/main` | 0 | 0 of 155 files gained prose lines over 120 |
| `proof_status_lint.py` | 0 | 0 lines listed |
| `check_links.py` | 0 | 1661 links checked, 0 broken |
| `make_doc_index.py check` (after `write`) | 0 | `check: pass` (it failed before `write`: the new file) |
| `solver/proof/check_la_sites.py` | 0 | 0 left, 0 stale |
| `check_csv_makers.py` | 0 | the new CSV is named by join2_radii.py |

Exit codes of the long `--fd`, `--gate` and `--resolvent` runs were not logged by a wrapper (`gate_tsign.log`, `gate_box.log` have them);
the CSVs they write are complete, and the controls above were rerun with exit codes read.

## What is not done

1. Â as a bound. The horizon block's 3849 columns are computed (`hall_all.csv`) but are numbers at the point: they are not inside a Z₁ or
   Z₂ bound, and the max-norm operator norm is at most 12 times the largest column. The centre has 52 sampled columns of 7440
   (about 20 hours of arb here).
2. The calculus for D²T (the triple (sup‖q‖, sup‖Dq‖, sup‖D²q‖)) and ‖C‖: derived in 13.8.1, not implemented. Z₂fin = 5·10⁴ in
   `--assemble` is a stated hypothesis (H2) checked against finite differences, not a bound.
3. Any radius, any Δ enclosure, any interval of D. The D numbers (δ = 0.24 at r = 1.5·10⁻⁴, 5 intervals; 0.017 and 59 at
   r = 8.2·10⁻⁷) are forecasts from the numerical predictor error 5.4·10⁻³ δ²/2 and the pole.
4. §13's ‖Y‖-scaled variables only; the weights used in the gate are ρ_h 0.54, ρ_c 0.72, K0 320/620 and a second K0 (400/720).
5. The Y₀ of the tails is a floor (10⁻¹²⁰, 10⁻¹⁰⁰: the digits of `--digits_h/--digits_c`), not the point's defect (§13.3 has 10⁻²¹⁰).
6. Step 4's "Newton's solution at x_l 0.65 must lie inside": no enclosure of Δ exists. The solution `mp065_480.json` is 2.85·10⁻²⁰³ from
   the stored Δ (§13.5 gives 4.6·10⁻²¹⁹ for K 700): inside §13.4's enclosure, which is all that can be said.

## Anything wrong in the notes

Nothing found wrong. Two things to read differently: (1) §13.4 says the box is limited by "4.6 per order" widening. That is ball
arithmetic's own majorant; the sensitivity of the series to its own earlier orders is 3·10¹³ in total at weight 0.51, peaking
in orders 4 to 30, and 1.7 falling to 1.27 per order afterwards. (2) §13.7's "box larger than 10⁻¹⁷⁰ needs second tangents": the exact J
moves so little (‖Y ΔJ‖/r ≤ 6.7·10³) that a box of 10⁻⁴ would pass with the exact J; the obstacle is the enclosure, not the problem.

## Proposed findings row (≤ 400 characters)

At D 50 the M = 3 join has no certified radius beyond 1e-200, but the weighted-l1 route is open: Z1 < 1 holds for both tails (certified, rho 0.54 h, 0.72 c; lambda 0.93, 0.96), the horizon recurrence's finite-order Green function (all 3849 columns) peaks at 3.0e13 (centre 21, sampled), the true Krawczyk radius is 1.5e-4 (numerical evidence), and the join map has a pole in D at 50.2759.

## Proposed issue comment

#89: weighted-ℓ¹ radii at D 50, M = 3 truncated system only. No uniqueness radius was certified; nothing is said about the full equations. A Newton–Kantorovich
(radii polynomial) theorem in R¹⁰ × ℓ¹ × ℓ¹ is proved in FACTORED_FORM_S 13.8.1, with a weight ρ above the join radius so that the tail's coupling to the
rows is small. Computed in arb: Z₁ < 1 for both tails (λ = 0.930 horizon at ρ 0.54, 0.956 centre at ρ 0.72, and 0.663, 0.824 at ks 400, K 720).
Not formed: the finite-order block of the approximate inverse and Z₂. Numerical evidence says the horizon block is what decides r: unit impulses at order
19 are amplified by 3.0·10¹³ at weight 0.51 (all 3849 columns), the centre's by 21 (sampled); the exact J moves slowly (true Krawczyk radius 1.5·10⁻⁴). Forecast r ≈ 0.04/(3·10¹³ C₂).
D: det L₂₇ vanishes at D* = 50.2759, so F has a pole there although the zero branch is smooth. Next: a bound for the centre's 7440 columns, the D²T calculus and ‖C‖. Branch wip/i89-radii, tables join2_radii.csv.

## Raw output

Not pushed (no credentials). Folder to make in the raw-data repository: `I89-sprite2/` with `~/out89b/` : gate*.log, gate_main.csv,
gate_k0b.csv, fd_all.csv, fd_more.csv, resolvent_*.csv, hall_*.csv (hall_all.csv: the 3849 columns), ddiv.csv, dline/ and dline2/ (polished states), forecast.md, step1_*.

## Process notes

- For about 10 minutes (18:12 to 18:22 and 18:55 to 19:00) 5 or 6 processes ran at once, over the cap of 4; all under `nice -n 10`, memory stayed under 3 GB.
- A `pkill -f` of mine killed two finite-difference runs (`fd_more`) once; they were restarted and their CSV is from the restart.
- The first `--assemble` had a bug (option names `--fd`/`--gate` collided with the commands); fixed before any number was used.
- Step 4 asked for 20 random directions: 20 random (6 + 14) and 10 coordinate directions were run, at r = 1e-4 (6 of them also at 1e-2, 1e-3, 1e-6).
- The note's 13.8 is 110 lines; §14 untouched.
