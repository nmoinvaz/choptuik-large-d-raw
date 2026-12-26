# leancurv report (#1329, rows 100 to 103), 2026-12-26 08:25 to 09:45 UTC, branch wip/i1329-lean-curv (on the leanhyp branch), not pushed
Five new modules, 60 theorems, no `sorry`, no new axiom, no `native_decide`: `lean/DSS/{NKHypCheck, NKHypDE, NKHypParity, NKHypCurv, NKHypNodes2}.lean` (about 2650 lines). `lake build DSS.NKHypNodes2` exit 0 (warnings are errors).
`NKHypGrow.lean` is unchanged; `lean/DSS.lean` has five new import lines. A full `lake build DSS` was not run. Text for FORMAL.md (rows 100 to 103), the README and the trust table: ~/outleancurv/rows.md.

## Proved
1. **`dE` (item 1), NKHypDE.** t5's argument holds in the program: `out = new.e` is the remainder of `X = Q(E_mid)` (`diagonal(X, H)` keeps `e` with bound 1), `row` is `E_mid`'s rows.
   `dE_bound`: `E = HQ`, `E_mid` with row sums `row_j` (`j ≤ N`), `‖E_mid − E‖ ≤ eps`, tail of `Q(E_mid)` above `N` at most `out`, `‖Q(E_mid) − Q(E)‖ ≤ qe` ⇒ `‖(H′ − H)Q‖ ≤ Σ_j η_j row_j + η_max eps + (1 + gH)(out + qe)`, any weight `v`.
   `hc_ratio`: `|hc(e′,m)/hc(e,m) − 1| ≤ m de/((1 − e)(1 + low(m − 1)))` (real and complex `e′`). `dE_node`, `dE_ell` (`H_{e′}` and `H̃_e`; weights `ρ`, `ρx′`, `(ρ, σ)`). `dE_arith`: the program's `dE` is at least the bound when `qmov ≤ 2 eps`.
   `NodeOK2`, `NodeSigOK2`, `EllData2` carry `DEnum` (`N, row, out, eps, η_max`) in place of `dE1, dEx, dEσ, dE`; `nodeOK_of_ok2`, `nodeSigOK_of_ok2`, `ellData_of_data2` give the old structures back.
2. **Parity (item 2), NKHypCheck, NKHypParity.** No parity lemma about `E`, `dE`, `L` was needed. The chain runs unchanged with `X̂P = X̂ ∘ P`, `P(f, ω) = ((f − σf)/2, ω)`: `P` is the identity on `EOdd` (so `hXhX` holds) and kills the even part, so
   `hXA_odd`, `hXAd_odd`: `‖X̂P (A f, 0)‖ ≤ XA ‖f‖` for every `f` if `1/√(1 + wlow²) + e ≤ XA` and the block's weighted column sums are `≤ XA`. `CheckP` is `Check` without `hXA1`.
   `box_certificate2` = `box_certificate` with `CheckP`, `XhP`, and the argument `hAf : 1/√(1 + wlow²) + ef ≤ XA`. The NKHypGrow lemmas that take `n.Check ρ` are copied as `…P` (the generated block of NKHypParity, `review/make_nkhypparity.py`).
3. **`hcurv` (item 3), NKHypCurv.** `second_diff_cauchy`: `f` differentiable on the closed ball `r₂` about `x₀`, `‖f‖ ≤ M` there ⇒ `‖Df(x)k − Df(x₀)k‖ ≤ M/ρ₁² ‖x − x₀‖‖k‖`, `ρ₁ = (r₂ − r)/2`, `‖x − x₀‖ ≤ r` (Cauchy in `t` for `g(t) = f(x + tk) − f(x₀ + tk)`, Cauchy and the mean value inequality in `s`: only differentiability along complex lines, no analyticity theorem).
   `hXA_odd_c` (complex `ω′`, factor `1/(1 − s)`), `reach_at` (every `(Y′, ω′)` within `r₂ < R′` of the center has `FieldContr` and `‖G‖ ≤ Gn`), `hcurv_of_nodes`: `hcurv` from `r < r₂ < R′`, `r₂ < wlow`, `hXAcol`, `hAf` and `1/(1 − r₂/wlow)·XA·Gn/((r₂ − r)/2)² ≤ C`.
4. **`hEball` (item 4), NKHypDE.** `hEball_of_data2`: from `EllData2` every fixed point of the real `Φ_e`, `e ∈ [a, b]`, is in `closedBall E₁ ε₁`. Not `delta_E`: the real `Φ_e` itself maps the ball into itself and is `q`-Lipschitz (`ball_bounds`, `lip_Phi`, `qb_le_qbT`), its residual is `< (1 − q)ε₁` with the real `dE`
   (`dE_node`, same `DEnum`, `gH = n.ell.gH`), and the fixed point is unique (`Phi_unique`).
5. **`box_certificate_nodes2`** (NKHypNodes2): `box_certificate_nodes` with `NodeOK2`, `NodeSigOK2`, `EllData2`, `CheckP`, without `hEball`, `hcurv`, `Check.hXA1`; new arguments `hAf`, `r₂`, `hr₂`, `hr₂R`, `hr₂w`, `harith`. Same conclusion `BoxConcl ρ n cx`.

## Hypotheses (table in rows.md §3)
`NodeOK2`/`NodeSigOK2`/`EllData2` (values at one point: `E_mid`, `row`, `out`, `eps`, `η_max`, the fields' norms; arithmetic), `qmov ≤ 2 eps`, `hAf`, `r₂`/`harith`, and what `box_certificate_nodes` already trusted (`hnM`, `hnode`, `hnodeW`, `hnodeR`, stored center and matrices, `xa0`, `aw`, `mv`, `kk`).

## Findings
1. **`qmov`, not `q`.** The program's `q` is the Lipschitz constant of `Q` on the ball in the moved norm; Lean has no weighted Lipschitz lemma. It uses the secant `qmov = maj(E + eps) − maj(E)` of `grow_pairs`, and asks `qmov ≤ 2 eps` (the program's `d = out + 2 eps` leaves room for it). On the stored far norms `qmov/eps` is at most 0.0426 (box 1) and 0.0711 (box 2); stored `q` is at most 0.013 and 0.033. The check is not in the json.
2. **`Check.hXA1` could never hold** for the stored `XA` (about `Af`, below `1 + ef`; the even harmonic `(0,0)` has `|a| = 1 + e`, `check_leancurv.py odd/even`). The fix needs `hAf`, which is box-wide (`wlow`, `ef`) while the program's `Af` is per node (`w0/k`, `e0 + de`).
3. **`hcurv` needs `r₂ ≤ R′`.** The program's circle `r₂` runs over 0.02 to 2.5 on top of the far norms; Lean takes the reach from the node rows, `y1 + R′`. Box 1 stores `C = 3.32e8` and `r = 6.1e-13`: `C = 4 XA k G/(r₂ − r)²` with `G ≈ 94`, `XA ≈ 0.5`, `k ≈ 1` gives `r₂ ≈ 7.5e-4`. So the node rows (`eps1, Wb, Zb, Pb, Eb, q`) must be made at the reach `y1 + R′` with `R′ ≥ r₂`, not at the program's `y1`. `Gn` bounds `G` over the whole reach, at least the program's `G(r₂)`; `grow` from the stored far norms gives `G(r₂)/G = 1.004` at `r₂ = 7.5e-4` and `1.03` at `1e-2` (both boxes), so a larger `R′` costs little in `Gn`.
4. `cell_key` and the copies still need `0 ≤ n.r` (`hr0`, not in `Check`). `hEball_of_data2` needs it too. In the ellipse `η_j` is positive only for `m ≤ 2N₀ + 2` (`hlow`), so the rows' `N` must be `N₀` (`hDEN`).
5. The report of leanhyp (finding 3, `d` bounds `E − E_mid`, not `Q − Q_mid`) is right as stated; the proof closes it with `qe` (`dE_bound`, part above `N`) and the factor `2 eps` of the program.

## Checks (from `lean/`)
| check | result |
|---|---|
| `lake build DSS.NKHypNodes2` | exit 0 (3237 jobs) |
| `lake env lean review/Axioms_leancurv.lean`; `ci_review.check_axioms` | exit 0, 60 theorems, only propext, Classical.choice, Quot.sound |
| `MustFail_leancurv.lean`, `_2`, `_3` (25, 25, 10 `wrong_` copies); `ci_review.check_mustfail`; `analyze_mustfail.py` | exit 1 with 28, 26, 13 errors (the headers say so); 0 without error, 0 suspicious. 12 s, 202 s (2.3 GB), 40 s |
| `make_mustfail_leancurv.py --check`; `make_nkhypparity.py --check`; `~/covstatic.py ~/wleancurv NKHyp… leancurv` | exit 0, exit 0, the four lists empty |
| `python3 review/check_leancurv.py` | exit 0 (14 checks: eta, dE_bound on a toy with adversarial tails, the program's `change` and `curvature` text, `dE_arith`, odd/even harmonics, ball, `qb ≤ qbT`, Cauchy on three test functions, stored norms) |
| `check_leancurv.py --mutate=` each of eta etamax gH rows out qe prog odd even ball qbT cauchy rho1 prog_curv | exit 1 each |
`check_leancurv.py` shares only the statements with the Lean (pure Python: no numpy on the sprites).

## What failed
Nothing in the proofs. An instance for boxes 1, 2 was not made: the json has no `E_mid`, `row`, `out`, `eps`, the ellipse numbers, `aw`, `mv`, `kk`, `XA`, `R′`, `r₂`.

## Next
Store the numbers of `NodeOK2`, `NodeSigOK2`, `EllData2`, `hAf`, `r₂`, `R′` in `nk_box_numbers*.json` (rows at the reach `y1 + R′`), instantiate `box_certificate_nodes2` for boxes 1, 2 and let `check_leancurv.py --data` read them (the checks `hAf`, `harith`, `qmov ≤ 2 eps` need only that file).
Then the remaining arguments of rows.md §3: `hnM`, `hnode`, `hnodeW`, `hnodeR`, `hMrefl` (stored matrices, ball arithmetic at the nodes).
