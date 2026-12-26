# leanhyp working notes (update as I go)
Start 2026-12-26 06:19 UTC. Worktree ~/wleanhyp (branch wip/i1329-lean-hyp). Lean file: lean/DSS/NKHypGrow.lean (builds with `cd lean; lake env lean DSS/NKHypGrow.lean`, ~6s warm).
## Done (item 1, grow) in NKHypGrow.lean — committed
- Pair calculus (Pair r σ α Δ f f'), bd_exp_sub_one, pair_c/W/Z, grow_pairs (all 10 fields), grow_step, grow_bounds, grow_real,
  tendsto_iterate_of_lip, norm_tt_sub (complex e' too), bop_mult_near (k hypothesis in DIFFERENCE form), ball_bounds, res_bound,
  nodeBd_of_numbers (NodeBd from node numbers), nodeBd_fixed (contraction+fixed point on node ball), tauFields_of_norms, tauFieldsW_of_norms.
- Existence of E' comes from base-norm contraction on node ball (nodeBd_fixed), NOT from the slope test. Slope test (step(1.01d+1e-9)-step(d) < 0.0099d+1e-9) gives weighted Lipschitz only via a mean-value argument I did not formalize.
## Findings so far
F1 grow's comment "1/|a+i mu w'| <= k/|a+i mu w|" is not enough: G, P, Z1 formulas need |m'-m| <= (k-1)|m| (true: k-1 = w1/(w-w1)). Lean: bop_mult_near.
F2 dE (nk_box.py:91 change): (H'-H)(E/H) bound = sum eta_j row_j + (1+gH)(1+eta.max) d uses midpoint rows + d; proof of the d-term not reproduced; kept as hypothesis hdE (Bd dE ((H'-H) Q(E))).
F3 Z/R/near numbers in json are max over nodes; Lean NodeBd rows (eps1,Wb..,q) are NOT stored: nodeBd_of_numbers derives Wb.. = growOut(eps1) from node fields; needs arithmetic stepG(0) < (1-q) eps1 and qbRat<=q as new Check fields (CheckNodes).
## TODO order: hcover/hflds_of_nodes (items 2), hcurv (3), ellipse hC/hnum (4), hW (5), parity (6), hXAcol cells (7), capstone+rows.md+review files (8)
## Item 2 DONE (committed): cell_norms, NodeD, NodeOK, NodeQ, FldCover, cell_key, flds_of_nodes (hflds+hfldsW), hF_of_nodes, nodeNums_of_node (replaces hnodesB), fieldContrE_node, nodeBd_fixed, fieldContrE_of_lip' (copy with q kept).
 Remaining hyps of item 2: NodeOK (values at nodes), hEball (real E0 in ellipse ball: from item 4 grow on ellipse), qB<1 arithmetic, NodeQ (row q <= qq), ykx weighted center norms, hr0.
 Extra Check-like arithmetic needed (CheckNodes): stepG<=d, FldCover, growOut<=row, stepG(0)<(1-q)eps1, 0<=r.
## Next: item 4 (ellipse CNums via cnums_of_numbers + hnum via grow with HopT), 6 parity (sigma exists in NKParity: sigma_Efix, sigma_Phi, Phi_neg), 7, 3, 5, 8.
## 07:5x: DONE & committed: item 4 (cnums_ellipse, ellipse_fields, hnum_ellipse, norm_HopT_le, norm_AopC_near, norm_AderC_near, norm_Bder_le_C, chebPolyC moves/gauge), item 7 (hXAcol_of_nodes: norm_a_le_odd, norm_a_cell, xa_cell, colsum_move).
 TODO: item 6 parity (tau_col_odd), 5 hW, 3 hcurv, 8 capstone (CheckNodes), review files (make_mustfail_leanhyp.py reusing make_mustfail_leanmap), check_leanhyp.py, rows.md, REPORT.md, DSS.lean import line.
## 08:00: DONE: EllData/hC_hnum_of_data (hC,hnum from numbers), box_certificate_nodes (takes hell : EllData), norm_XPoly_colY_le (wX lemma). Review files regenerated (78 thms, 38+40 wrong_, errors 55 and 49).
 DOING item 5 (hW): plan = extend cell_key's conclusion with CellBall (node ball facts), then cell_sigma (grow_real at weights (rho, sigma_l)), then wideAt_of_nodes (WideAt existential: wX := column sums, aw per harmonic, mv choice). If it fails, document where it stops.
 After: update REPORT.md (end time, items), rows.md (counts, new theorems), regenerate review (make_mustfail_leanhyp.py; PARTS error counts 55/49 -> re-read), covstatic.
