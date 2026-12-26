# leanhyp report (#1329, rows 94 to 96), 2026-12-26 06:19 to 08:20 UTC, branch wip/i1329-lean-hyp (on merge/lean-bind-2), not pushed
One new module `lean/DSS/NKHypGrow.lean` (about 2650 lines, 81 theorems), `lake build DSS.NKHypGrow` exit 0 (warnings as errors), no `sorry`, no new axiom, no `native_decide`.
Edited: `lean/DSS.lean` (one import line). New: `lean/review/{Axioms_leanhyp, MustFail_leanhyp, MustFail_leanhyp_2}.lean`, `make_mustfail_leanhyp.py`, `check_leanhyp.py`.
A full `lake build DSS` was not run. Text for FORMAL.md (rows 94 to 96), README, the table of what `box_certificate_nodes` trusts: ~/outleanhyp/rows.md.

## Proved (statements in the docstring of the file and in rows.md)
1. **`grow` (item 1).** `Pair r σ α Δ f f′` calculus (`|Πa′−Πa| ≤ Π(α+Δ)−Πα`); `grow_pairs`: moves `‖Y′−Y‖_w ≤ y1`, `|e′−e| ≤ de`, `|m′−m| ≤ (k−1)|m|`, `‖E″−E‖_w ≤ d` bound `c, W, Z, G, P, Y₁, Z₁, R₁`
   by `growOut` (the program's formulas) and move `Q` by at most `maj(up)−maj(base)`; `grow_bounds`, `grow_real`: the fixed point is within `d` of `E` in the weight `uW r σ` if `stepG d ≤ d`.
   `check_leanhyp.py grow` runs `nk_point.grow` against the formulas written from the Lean statements: relative difference 4e-14. `bop_mult_near`, `ball_bounds`, `res_bound`,
   `nodeBd_of_numbers`, `nodeNums_of_node` (the row of a node from the node's fields), `nodeBd_fixed`, `fieldContrE_node`.
2. **Item 2.** `cell_norms`, `cell_key`, `flds_of_nodes` (`hflds`, `hfldsW`), `hF_of_nodes` (`hF`): at every real `e` of the box, through the cover of the nodes and the weighted move of the center.
3. **Item 4.** `cnums_ellipse`, `ellipse_fields`, `hnum_ellipse`, `EllData`, `hC_hnum_of_data` (`hC`, `hnum` with all 12 conjuncts, from numbers), `norm_HopT_le`, `norm_AopC_near`,
   `norm_AderC_near` (`|∂_ω a_p| ≤ |a_p|/|Re ω|`), `norm_Bder_le_C`, `norm_chebPolyC_sub_le` (`|T_k − T_k(0)| ≤ t_k + 1`), `chebPolyC_gauge`.
4. **Item 5.** `hW_of_nodes`: `WideAt` at every real `e` (the real field of the cell and its norms in the weights `(ρ, σ_l)` by `cell_sigma_at`, the column sums `wX` of `X′` by
   `norm_XPoly_colY_le`, the identity outside the block by `hXout_of_form`, `aw` and `mv`, `wideNum ≤ Zwide` as arithmetic).
5. **Item 7.** `hXAcol_of_nodes` (the cell's column sums from the node's, `min(2, k²|x−x₀|)`, `1/(1−s)`; the bound may depend on the column), `norm_a_le_odd` (the program's `Amax`), `norm_a_cell`, `colsum_move`.
6. **Item 8.** `box_certificate_nodes`: `box_certificate` with `hnodesB`, `hflds`, `hfldsW`, `hF`, `hXAcol`, `hC`, `hnum`, `hW` replaced by numbers. It compiles against the unchanged `box_certificate`,
   so the conclusions above are exactly the statements asked for. `BoxNumbers.CheckNodes` was not made: the arithmetic of the new numbers is in `NodeOK`, `NodeSigOK`, `EllData` (data and `Prop` fields), not a field of `Check`.

## Not done, and where it stops
- **Item 3 (`hcurv`).** Plan, none of it written: with `K(y) = A_ω(G(y))`, `G = cZ`, `E = Efix(y)`, `κ(s,t) = X′K(x₀ + s u + t k)`, `ψ(s) = ∂_tκ(s,0)`, Cauchy in `t` on a circle of radius `ρ₁ = (r₂−r)/2`
  gives `|ψ| ≤ M/ρ₁` for `|s| ≤ r+ρ₁` (`M ≤ XA·k·growOut.G`: `ball_bounds` at the radius `r₂`), Cauchy for `ψ′` gives `|ψ′| ≤ M/ρ₁²`, so `|ψ(r′) − ψ(0)| ≤ (4M/(r₂−r)²) r′`: the program's `C`.
  What exists: `holo_fixedPoint` (`NKHoloFix`: one complex parameter in an open set, i.e. a complex line in `y`, with the contraction on the ball that `ball_bounds`/`res_bound` give), `holo_inverse_apply`,
  `Complex.norm_deriv_le_of_forall_mem_sphere_norm_le`. What is missing: `ψ` holomorphic in `s` (`DK` is not known to be differentiable: Mathlib has no "ℂ-differentiable on a Banach domain is analytic";
  a way round is `ψ` as the locally uniform limit of the holomorphic difference quotients `(κ(s,t) − κ(s,0))/t`, with the error `|t|² M/ρ₁²` from Cauchy in `t`), and the translation `dFodd(x) − dFodd(x₀)` = `−(DK(x) − DK(x₀))` plus the gauge part. About 500 lines; not started.
- **Item 6 (parity).** Not written. The facts are all in `NKParity.lean` (`sigma_Efix`, `sigma_Phi`, `Phi_neg`, `sigma_Hop`, `sigma_Bop`, `sigma_cOf`): `σE₀ = E₀`; `Et` even by uniqueness in a ball whose center `E₁` is even
  (`CNums.fix_unique`); `dE k` and `L(k,0)` even for odd `k` from the linear equation `d = H(S(d,k))` (`σS(Y,E,d,k) = S(−Y,E,σd,−k)` and `S(−Y,E,g,−k) = S(Y,E,g,k)`, uniqueness by `‖A‖ ≤ q < 1`); so `δG` is odd.
  Then `tau_col`, `tau_colom`, `tau_F` have to be copied with `hXA` asked for odd `f` (an `XhPoly_diag_le` for `D ∘ P_odd`, `P_odd = (1−σ)/2`, gives `XA ≥ Amax` instead of `1 + e`), and `near_col`, `omega_col`, `res_col`, `contr_box` follow. About 500 lines; `Check.hXA1` stays.
- An instance for boxes 1, 2: the json lacks the numbers of `NodeOK`, `NodeSigOK`, `EllData` (rows.md §3).

## Findings (details in the docstring and rows.md)
1. **`grow`'s comment** "`1/|a + iμω′| ≤ k/|a + iμω|`" is `|m′| ≤ k|m|`; the `G`, `P`, `Z₁` formulas need `|m′ − m| ≤ (k−1)|m|` (`‖Z′−Z‖ ≤ z − ‖Z‖`). It holds for `‖ω′−ω₀‖ ≤ s|ω₀|`, `k = 1/(1−s)` (`bop_mult_near`); `m′ = −m` satisfies the weak form and not the strong one (`check_leanhyp.py weakk`).
2. **The slope test is not what the Lean proof uses.** `step(d) ≤ d` gives the weighted bound for a fixed point that exists; existence comes from the contraction of `Φ′` in the base norm on the node's ball
   (`nodeBd_fixed`). The program uses the slope test for existence (the secant of the convex `step`, `check_leanhyp.py step`); a weighted Lipschitz bound from it needs `‖DΦ′‖_w ≤ step′(‖δ‖_w)` and a mean value argument in the weighted seminorm, not in Lean.
3. **`dE` (nk_box.py:91) is not proved.** `(H′−H)(E/H)` is bounded by `Σ η_j row_j (1+1e-9) + (1+gH)(1+η_max) d`, `row` and `d` of the midpoint field and its enclosure. The second term needs
   `‖(H′−H)(Q(E_true) − Q(E_mid))‖ ≤ (1+gH)(1+η_max) d`, but `d = out + 2 eps` bounds `E_true − E_mid`, not `Q_true − Q_mid` (`H` loses the factor `m_j`). Kept as `hdE`; where `low = 0`, `η_j = m de/(1−e)` grows with the power.
4. **`NodeOK` needs arithmetic the json does not store**: `step(0) < (1−q)ε₁`, `qbRat ≤ q`, `q ≤ qq`, `grow ≤ row`; Lean's `q` is the row's `qbRat` (17% above the stored `q`), so `qq` must dominate it.
5. **`hEball`** (the real field lies in the ball of the ellipse) is not derived from the nodes: it is `delta_E` between the real field and the field of `Φ̃` at every real `e`, which needs the ball first; it stays an argument.
6. `norm_a_le_odd` is the program's `Amax`; the `(0,0)` harmonic has `|a| = 1 + e` above it (`check_leanhyp.py xa`), which only the parity lemma removes.
7. `cell_key` needs `0 ≤ n.r` (not in `Check`). `hW` needs `aw m` per harmonic: the program's `aw` is not stored; with `aw = XA` for all `m` the stored `Zwide` may not hold.

## Checks (from lean/)
| check | result |
|---|---|
| `lake build DSS.NKHypGrow` | exit 0 |
| `lake env lean review/Axioms_leanhyp.lean` (81 theorems); `ci_review.check_axioms` | exit 0; only propext, Classical.choice, Quot.sound |
| `MustFail_leanhyp.lean`, `MustFail_leanhyp_2.lean` (38 + 43 `wrong_` copies); `ci_review.check_mustfail`; `analyze_mustfail.py` | exit 1, 55 and 52 errors (headers say so); 0 without error, 0 suspicious |
| `python3 review/make_mustfail_leanhyp.py --check`; `~/covstatic.py ~/wleanhyp NKHypGrow leanhyp` | exit 0; the four lists empty |
| `python3 review/check_leanhyp.py` | exit 0 (13 checks; `grow` against `nk_point.grow`); `--mutate=` each of grow G weakk dE step xa colsum ellipse hop bder tt qB: exit 1 |
`check_leanhyp.py` shares only the statements (pure Python: no numpy on the sprites; `nk_point.grow` is read with `ast` and run with `math.exp`). The second MustFail file takes about 3.4 GB and 3 minutes (the wrong copy of the capstone).

## Next
Store in `nk_box_numbers*.json` the numbers of `NodeOK` (`g1`, `gx`, `y1x`, `dE`, `d`, the row's `q`, `eps1`), `NodeSigOK` (per weight), `EllData` and `aw`, `mv`, `kk`; then instantiate `box_certificate_nodes` for boxes 1, 2 and let `check_leanhyp.py` read them.
Then the parity lemma (item 6) and a second derivative of `Efix` in `y` (item 3).
