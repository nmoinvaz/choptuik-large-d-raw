# forecast.md (t5 review of nk_cut_second)

## Run 1 (written 2026-12-24 20:0x UTC, before the run)
`nk_cut_second.py table --Ms 1,3,5,7,9,11,13 --dir ~/out360cutsecrev/fresh --csv ~/out360cutsecrev/fresh_table.csv --probe 3`
- Forecast: 40-120 min in all, one process, under 5 GB. Every M closes. Columns A_center, Delta, omega ratio, Z, Y0
  equal data/nk_cut_second.csv in all printed digits except possibly the last digit of a radius
  (centers are rebuilt by Newton from START, so the stored center on the 2^-128 grid may differ in low bits,
  hence Y0 and the radii may move by a few percent but Delta and omega agree to their radius).
- Z is expected to equal the CSV to 4 digits (it depends on the center at the 1e-15 level only).

## Task 1: my own derivation, written before reading sections 3-8 of the note or the code of columns/K/original
(Only sections 1-2 and the table of DG in section 2 were read. Notation: DF = I - DG.)

Unknowns x = (Y, c, w), w real (so |1/(2j+1+i mu w)| <= 1/(2j+1) exactly; a complex ball would need a factor).
Norm: weighted l1, ||x|| = sum_Y |Y| + kappa sum_c |c| + |w|. Operator norm of T = max over input coordinate k of
(sum_i weight_i |T_ik|)/weight_k. Then a c column enters the Y rows divided by kappa and a Y column enters the c
rows multiplied by kappa. That is the reason for a weight on c.

DG blocks (cut linear, so each cut is harmless in the derivative; the order of cuts is kept):
  Y<-Y : A[c B[c e]]                        c<-Y : (1/2) C[c [Y e]]
  Y<-c : A[e Z] + A[c B[e Y]], Z = B[cY]    c<-c : (1/4) C[e [YY]]
  Y<-w : A'[c Z] + A[c B'[c Y]]             c<-w : 0        F_w row: e_{0,+1} + e_{0,-1} on Y modes
  A' = -i mu / d^2, |A'| <= |mu|/(2j+1)^2; B' = -2(j+1) i mu/(2j+2+i mu w)^2/rho, |B'| <= |mu|/(2(j+1) rho).

Column bounds, tail input at power j0 with A = identity on the tail (so 1 - A DF = DG there):
  Y-mode (j0,mu0): B shifts one row down, so the output starts at row j0 - 1 (not j0).
     Y rows <= (1/(2 j0 - 1)) (1/rho) ||c_mu0||^2         (c_mu0: the part of c whose harmonic nu keeps mu0+nu in range;
                                                           the cut makes it a function of mu0 -> bound per class)
     c rows <= (kappa/2) (rho/(j0+1)) ||c|| ||Y||
  c-mode (p0,nu0), divided by kappa:
     Y rows <= (1/kappa) [ 1/(2p0+1) ||Z|| + 1/(2p0-1) (1/rho) ||c|| ||Y|| ]  with ||Z|| <= ||c|| ||Y||/rho
     c rows <= (1/4) rho/(p0+1) ||YY||                    (kappa cancels)
  w column: exact over the block rows; tail rows from the finite center arrays with |A'| <= M/(2j+1)^2.
  The block (powers < J, all harmonics): exact columns of 1 - A DF with the finite center, including the entries that
  leave the block into the tail (rows >= J). The window J < j0 <= Jw: per-column bounds by monotone factors,
  beyond Jw: the uniform factor above evaluated at Jw. Expected Z: ~ ||c||^2/(rho (2J+1)) ~ 0.5-0.7 at J = 60 ->
  consistent with the CSV (0.46-0.67).
Second derivative (trilinear in c,c,Y inside A,B, plus w dependence of A,B):
  ||A_op|| * [ 2 ||A||||B||(||e_c||||e_c'|| ||Y|| + ||c|| ||e_c|| ||e_Y|| ...) + w terms with |mu|<=M, |A''| <= 2M^2 ] .
  K(r) = K0 + K1 r with K1 from the third derivative (6 ||A||||B|| ||e||^3 type) in the c,c,Y part.
  ||A_op|| is the weighted norm of the block inverse. r_max ~ 3e-10 with Z ~ 0.67 and Y0 ~ 1e-18 suggests K ~ 1e9,
  that is ||A_op|| of order 1e7-1e8: I expect A_op to be large (ill-conditioned block).
Radii polynomial: T(x) = x - A F(x). ||T(x)-xbar|| <= Y0 + Z r + int_0^1 t K(r) r dt r.
  Two valid forms: (a) p(r) = Y0 + (Z - 1) r + K(r) r^2 < 0  [Z2 = K r bounds ||A(DF(x)-DF(xbar))||, also gives
  contraction Z + K r < 1]; (b) with 1/2 K r^2 for the mapping and Z + K r < 1 separately. I will check that the
  note uses (a), or (b) with both conditions, and that the term r^2 K1 r is not dropped.
Y0 = ||A F(xbar)||: F(xbar) is a finite array (center rows are finite, rows up to ~3 J). Exact on the 2^-128 grid
  if the center is stored on that grid as integers; the cut rounding is not needed if the products are exact
  integers. Anything outside the grid: the rows of A F beyond the block use A = I (the tail), so Y0 = block part
  (A_block F_block) + tail (sum |F| over the tail rows, weighted, divided by (2j+1) if A_tail is 1/(2j+1)? No: the
  approximate inverse on the tail is whatever the program takes; the bound must use the SAME operator in Z).
Uniqueness without c: if (Y', w') is another solution of the original system, c' is the solution of
  c = 1 + (1/4) C[c[Y'Y']]: row p from rows < p, unique, exists for every Y' (triangular), and depends on Y' only.
  Bound ||c' - c*||_1 <= L ||Y'-Y*|| where L depends on ||Y||, rho (resolvent of the triangular map); then (Y',c',w') is in
  the ball of radius r_total = ||Y'-Y*|| + kappa L ||Y'-Y*|| + |w'-w*|, and r_unique_without_c = r_unique/(1 + kappa L).
  The center c-bar is the truncated stored one, not c*: add the distance between c-bar and the true c of Y-bar.
  Predicted ratio (CSV): without c / with c = 1/(1+kappa L)  ~ 0.03-0.09 -> L ~ 3-10 (kappa=4) or 1-2 (kappa 16).

## Score of run 1 (20:12 UTC)
Forecast time 40-120 min: wrong, the whole run (M = 1..13 with probe 3) took about 4 min.
Forecast "low bits may differ": wrong, first 7 rows of the CSV (with program_sha256) are byte-identical.

## Run 3 (20:12 UTC by date -u; an earlier line of mine said 20:55, wrongly): columns check at M = 9, all window columns
Forecast: 2-4 min, no violation, window Y own/bound max ~0.9 (as at M = 3), block ratio < 0.7.
Plant control (own c scaled by 1.25) at M = 3: forecast violations in window and far classes, not in block.

## Run 4 (faults, written before the run)
`cut_second_review_faults.py --work ~/out360cutsecrev/faults --fresh ~/out360cutsecrev/fresh --procs 3` : 27 copies incl. the unfaulted one.
Forecast, 3 in parallel: 40-60 min. Unfaulted passes all. Forecast of which nothing catches (neither program, probe, compare nor own checks):
INF_one, gam_quarter, upper_rad, orig_Fc (effects 1e-9 relative or below), K_cw (non-dominant pair, K = (omega,omega) pair 300 vs c-omega 127),
and possibly far_Y2 / far_j_Y (far Y column bound has slack: measured / bound up to 0.83 for far). Catches expected: the Y0 faults (y0_tail?, Fc_row, cut_c_exact: program
does not close), omega_col (probe), omega_tail (probe), w_block_Y (probe), Aop_one and K_gamma and K_ww (only own `original`: radii),
orig_exp (own original), v_rows (maybe Z or Y0 changes only).

## Score of run 4 (faults), 20:50 UTC
Forecast time 40-60 min with 3 procs: the run took 31 min (20:18 to 20:49).
Forecast "uncaught: INF_one, gam_quarter, upper_rad, orig_Fc, K_cw, maybe far_Y2 / far_j_Y": right for INF_one, gam_quarter, upper_rad,
K_cw, far_Y2, far_j_Y. Wrong for orig_Fc: my own `original` catches it (the effect is 1e-9 relative on r_orig, more than I thought,
because |F_c(x)|_1 at M = 9 is not tiny). Not forecast, uncaught: rows_short, w_block_c (dead weight), K_gamma, y0_cw, y0_tail, radii_w.
Forecast "Y0 faults caught": y0_tail not caught (its rows are < 1e-16 of Y0); Fc_row caught only by my own y0 check.
Forecast "Aop_one, K_gamma, K_ww only own original": right for Aop_one, K_ww; K_gamma changes K by 4e-10 only, nothing catches it.

## Run 5 (20:52 UTC): own checks at M = 5, 7, 11, 13 in one script, one run at a time; then a fresh table M = 15..25 and own y0/original there
Forecast: M = 5, 7: 1-2 min each, 11: 3 min, 13: 6 min (the block matmul in 80-bit complex is n^3 with n = 794, 1038, 1534, 1800 or so),
all pass, window Y max own/bound in 0.85-0.89, block c max < 0.75. Then table 15..25: 3-4 min, 4 GB, rows identical to the CSV.

## Score of run 5 and 6 (21:12 UTC)
Run 5 (own checks, M = 5, 7, 11, 13): forecast 1-2, 1-2, 3, 6 min; took about 3, 4, 5, 9 min of the 21 min block; all pass; window Y max 0.890 (forecast 0.85-0.89),
block c max 0.865 at M = 13 (forecast < 0.75: wrong, it is 0.77 at M = 5 and 0.865 at M = 13; still below 1).
Run 6 (table M = 15..25, probe 3): forecast 3-4 min and identical rows; took 76 s, rows 15..25 identical to the CSV (diff exit 0).

## Run 7 (21:12 UTC): own y0 and original at M = 15..25, then own columns at M = 25 (one run, one process)
Forecast: y0/original: seconds each, all pass. columns at M = 25: n = 3234, about 20 min and 2.5 GB, passes, window Y max 0.88, block c max < 0.95.

## Run 8 (final.sh, 21:40 UTC): every command again with its exit code, M = 3 and 9, from a second fresh directory
Forecast: 15 to 20 min on one process next to the M = 25 columns run; every exit as in the earlier logs (0 for the plain, 1 for each --mutate); the table
rows identical again.

## Task 1, comparison after reading sections 3 to 8 and the code 
Same as mine: the weighted-l1 norm with kappa on c (in the block 4, beyond J 16; weight 1 on Y and omega); the derivative blocks (note section 2);
Y0 weights (column sums of |A_B| on block rows); the far columns: Y <= N(c)^2/(rho(2Jw+1)) + (1/2) rho kappa N(c)N(Y)/(Jw+2),
c <= [N(Z)/(2Jw+3) + N(c)N(Y)/(rho(2Jw+1)) + (1/4) rho kappa N(YY)/(Jw+2)]/kappa; the six pair bounds of K; p(r) = Z2 r^2 - (1 - Z) r + Y0 (form (a)).
Where the note's bound is smaller than my rough one: only the omega column (the note takes the tail rows from the center's finite arrays, I took
M/(2j+1)^2; its block rows are in colR) and the block columns (exact). Reason: exact finite sums against a bound by norms.
Where mine is smaller than the note's: the Y column (I kept the harmonics of c the cut keeps, the note takes the whole N(c)^2); a1 (A'): 1/(2 omega)
against the note's 1/omega; I needed a third derivative, the note does not (it takes sup over the ball of the pairs at the inflated c_m, Y_m).
Not in my forecast: the weight kappa_in on block c rows of a window column (dead), the 1 + 1e-9 factor and gamma(n + 4) rounding terms (I did not forecast them),
and Z of 0.667 being set by window Y columns, not by the block.
Wrong in my forecast: "r_max ~ 3e-10 means K ~ 1e9 and ||A_op|| 1e7-1e8": ||A_op|| = 3.1e6 and K = 300, product 9.3e8 (I had the split wrong, the product right).
