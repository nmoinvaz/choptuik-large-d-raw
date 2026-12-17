# I1274-mm5/m467_coderead: the non-smooth operations in the valley segment's residual (code read, no runs)

Machine: mm5 (Mac mini M5 Pro). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274 (order m467 of t5).
Written 2026-12-17 2026-12-17 15:11 UTC. Nothing was run and no code was changed for this file.

## Question

List every operation in the evaluation of the valley segment's residual (node 6 to node 7, the n6.a, n6.c, n7.p and n7.m
rows) that is not a smooth function of its inputs. For each: file and line, what it is keyed on, which path (f64 or dd),
whether it can jump at a fixed plan when D moves by 1e-6, and whether it can turn NaN at D66 + 6.1e-5 with z66 fixed.
Then rank the candidates by how well each fits: rough in D at fixed z, smooth in z, z-dependent, growing toward the NaN edge.

## What was read

| item | version | note |
|---|---|---|
| `hp/src/model.rs` | `~/Source/choptuik-1274m` HEAD 23a065f8 | last changed for the equations in db8ff6dc (12-10 13:13), before the kernel build (12-12 00:59), so it is what the `.so` was built from |
| multishoot | facbf80 (7.2.0), `~/.cargo/git/checkouts/multishoot-032e981c7f9ff934/` | the path strings embedded in venv-1274's `.so` |
| multisolver | 0.6.0 | same source: the `.so`'s embedded paths |
| multidouble | 7.3.0 | same source: the `.so`'s embedded paths |
| `hp/python/hpkernel/driver.py`, `hp/mode_matched.py`, `hp/i1274/rii.py`, `m463_z65r/dscan63.py` | worktree | the Python side that sets D, the plan and the tilt |

Not identified: the exact hp commit of the `.so` beyond the model.rs history above. The read is of source, not of the binary.

## Which rows are the valley segment

Layout arithmetic (shooting.rs:165 `row_block(b) = b 4M`; model.rs:300 `off_node(i) = 2M + 4M i`):

| label (z-offset name) | offset | F row block | field |
|---|---|---|---|
| n6.a | 28M | 7 | p |
| n6.c | 29M | 7 | m |
| n7.p | 30M | 7 | a |
| n7.m | 31M | 7 | c |

The four labels are the four fields of residual block 7, and nothing else. Block 7 runs `segs[6]` (shooting.rs:258,
`segs[b - 1]`), the valley (nodes 0.005 to 0.02). With `--match valley` (match node 6) it is inward (`seg_inward(7)`,
shooting.rs:175): it starts from node 7's fields and its rows are the state after the path minus node 6's fields. Its
rows read z only at node 7 (inputs), node 6 (target), Delta (omega) and the plan.

## One evaluation of block 7

```
residual(z, D, plan)                                  multishoot residual.rs:146
└── block_state, b = 7                                shooting.rs:244 (0 < b < K: taylor_path alone)
    └── taylor_path over segs[6] (4237 steps for W66r) taylor.rs:224
        └── taylor_step x0 -> x1                      taylor.rs:206
            ├── eq.taylor_coeffs(x0)                  model.rs:866  (Tilt::covers(x0): model.rs:199)
            │   └── taylor_coeffs_tilted              model.rs:1013 (kt = 36 fixed orders, k = 0..kt)
            └── horner(c[..=kt], h)  h = DD(x1) - DD(x0)
rows = state - node 6's fields; extra phase row; row_scale (constants)
```

The plan comes from `meta["segs"]` (rii.py:214-217, reversed for segments from the match node on). `plan_path` is not run.

## Table A: the operations on the evaluation path

Jump: a discontinuity (or a change of the operation's form) at fixed plan and z when D moves by 1e-6. NaN: can produce a
NaN at D66 + 6.1e-5.

| id | file:line | operation | keyed on | path | jump at dD 1e-6 | NaN at +6.1e-5 |
|---|---|---|---|---|---|---|
| A1 | model.rs:199 `Tilt::covers` | f64 comparisons of x0 with xa, xb (outward [xa, xb), inward (xa, xb]); picks the tilted recursion | x0 (plan), inward flag | f64 on the plan | no: the plan is fixed, so the choice is the same at every D | no |
| A2 | model.rs:866 `taylor_coeffs` | dispatch on A1 | plan | - | no | no |
| A3 | shooting.rs:175, 244 | `seg_inward`, `block_state_at` choose the block's form by index | block index, match node | - | no | no |
| A4 | model.rs:1050 | `ix0 = 1/xs[0]`, xs[0] = x0 + h beta0 in [0.005, 0.02] | plan | dd | no | no (never near 0) |
| **B1** | model.rs:1090-1094 | `iw0 = 1/ww[0]`, `iv0 = 1/vv[0]` at k = 0 of every step; ww[0] = x (x - c[0] - omega x_theta), vv[0] = x (x + c[0] - omega x_theta), per grid angle (M lanes) | z (c at the step start, omega = 2 pi / Delta, h, h') and D (through the c that the march has built) and the plan | dd | no: smooth until W0 = 0 | **yes** |
| B2 | model.rs:1096-1106 | `jp[k+1] = (rpx - sp) iw0`, `jm[k+1] = (rmx - sm) iv0` (1103-1104): every p and m coefficient is divided by W0 or V0 of the step's start | as B1 | dd | no | **yes**: an inf or an overflow of the hi part makes the lo part NaN in two_sum and two_prod |
| B3 | dd.rs:357, dv.rs:225 DD division | three quotients by b.hi, no test on the value | operand values | dd | no | yes at b.hi = 0 (inf, NaN) |
| C1 | model.rs:1053 `for k in 0..kt` | fixed order kt = 36 (meta kt); no tolerance cut | kt (meta) | dd | no; the truncation error ~ (h/rho)^(kt+1) is smooth in (z, D) but steep where rho (the distance to W0 = 0) is small | the divergence of the series when h > rho feeds B1 and B2 |
| C2 | taylor.rs:206-221 `taylor_step` | `horner(c[..=kt], h)`, h = DD(x1) - DD(x0) exactly | plan | dd | no | no |
| C3 | taylor.rs:224 `taylor_path` | one step per plan interval: 4237 steps (W66r), 4053 (W65r) | plan | dd | no | no |
| C4 | model.rs:1036, 1061-1062, 1090-1091, 1101-1102 | index bounds `.min(4)`, `.min(3)`, `0..5.min(kt+1)` | k | - | no | no |
| C5 | model.rs:989 `beta_series` | smooth quartic in xi, divided by l, l^2 (l = xb - xa) | plan | dd | no | no |
| D1 | dd.rs:19, dv.rs:27 `quick_two_sum` | exact only if \|a\| >= \|b\|; the DD multiply, divide and normalize use it | bit patterns of the operands | dd | rounding level (2^-104), not a jump of the model | only through B1 |
| D2 | dv.rs:242 `DDotAcc`, dd.rs:371 `DdAcc`; field.rs:603 `cs`, 621 `cs_range` | Cauchy sums: leading parts by two-sums, the error terms added in plain f64; fixed order j = lo..hi, serial (no `_par` split, no length test on this path) | bit patterns | dd | rounding level | no |
| D3 | model.rs:466 `dtau`, 499 `dapply_c_lane`, 570 `dapp` | D_theta f by a dense M x M dd product (`HP_COMPACT_DMAT`, `HP_FFT_DMAT` select other forms for f64 lanes only; unset here) | p_k, m_k | dd | rounding level | no |
| D4 | model.rs:579 `omega_of` | omega = 2 pi / Delta | Delta (z only) | dd | no | no |
| E1 | driver.py:95 | `mp.mpf(D) - 2` at 40 digits, then (nh, nl) | D | python | no: D66 + j 2^-20 is a double and n = D - 2 is exact in dd | no |
| E2 | model.rs:1025, 1056-1058, 1066 | `n1 = n - 1` enters only g, uq (hence h) and gs, by `mulp(n1)` | D | dd | no: D is a polynomial coefficient of every Taylor coefficient | no |
| F1 | residual.rs:146 `residual`, 206 `scale_rows` | rows = state - target; `project_residual` (freeze is None here); `scale_rows` by constants | z | dd | no | propagates a NaN only |

Everything else of block 7 (the plan, the order, the chart h and h', the match node, the stored plan's reversal) is fixed
along the line and cannot move with D.

## Table B: not on the evaluation path

| file:line | what | why it is not on the path |
|---|---|---|
| model.rs:1428 `plan_path`, taylor.rs:179-448 (`droppable` 179, `steps_within` 189, `kth_root` 287, `step_from_norms` 350, `plan_path` 418, `plan_path_within` 448) | the adaptive step chooser: tolerance cut, `h.min`, `powr`, order search | runs only when a plan is rebuilt (`MMD.planned`); the line evaluations use the stored plan. It is keyed on the state, so a replan at D changes the plan (the 4237 against 4053 of W66r and W65r) |
| model.rs:1238-1249 `COLS_MUT_ULP` (1246), `ulp_up` | a test control, f64 lanes | not in the tilted dd recursion |
| model.rs:632 `centre_series`, 738 `centre_series_at`, the horizon-block functions | blocks 0 and K | block 7 does not read them (shooting.rs:244) |
| residual.rs:110 `taylor_check` | halves every step and reports the change | not called by the residual; a candidate for a held test, see below |
| fastpath.rs (multidouble) `exp`, `ln`, `powr`, `atan2` fast paths | f64 functions that round a dd value once, with a value-keyed fall back | not called in the Taylor recursion; `plan_path` uses `powr` |

## Findings

1. **No operation on the path jumps at fixed plan and z when D moves.** A1 to A3 and C1 to C5 are keyed on the plan or the
   order. D enters by one dd number (E1, E2), as the coefficient n1 of g, uq and gs, so each Taylor coefficient is a
   polynomial in D and the map F(z; D) is analytic in D between poles. The only value-keyed items are the divisions
   B1 to B3 (poles) and the roundings D1 to D3.
2. **The NaN source is B1 and B2.** W0 = x (x - c - omega x_theta) is the quantity whose least value over the path and the
   angles is the design margin, min(c - x + omega x_theta) (i1153/renode.py:19, 119; `design.model.margin` of the state meta, read
   from the two npz files: 6.5725e-5 for W66r at xi 0.00924, 7.3735e-5 for W65r at xi 0.00925). At fixed z, D moves the c that the march builds, so the margin of the path falls as D grows. The first NaN
   at D66 + 6.1e-5 is of the size of that margin, so a shift of c of about one margin per 6e-5 of D would fit it
   (inference from two numbers; the shift was not measured, and the two states' margins are of two different designed
   charts, so their difference is not a derivative). A NaN needs W0 or V0 at a step start to reach 0 (inf, then NaN
   in the lo parts), or a state that grows past 1e308 over the rest of the path. The least W0 on the design's path is of
   order x times the margin, about 0.0092 x 6.6e-5 = 6e-7, which is far from overflow by itself: how the NaN arises at
   D66 + 6.1e-5 was not found by reading.
3. **Nothing on the path explains a rough dependence on D by a branch.** If F(z; D) is rough at 9.5e-7 it is so by
   steepness or oscillation of an analytic function (C1 with B1) or by rounding amplified (D1 to D3), not by a switch.
4. **Size argues against rounding.** m462's whole-vector d6 maximum is 9.7e-4. For white noise of width s the sixth
   difference has width s sqrt(924) = 30 s, so s is about 3e-5 per evaluation. A dd unit is 2^-104 = 5e-32, so rounding would
   need a gain of about 6e26, and F is smooth in z (m457: linear over four decades, Newton to 4.5e-28) at a fixed D, which a
   bit-pattern noise of 3e-5 would break. The d6 scaling agrees: a smooth function gives d6(2 dD)/d6(dD) = 64 and white
   noise gives about 1; m460 measured 1.63, so the function is not smooth at the 2^-20 spacing, but it is not white either.
5. **A mechanism that fits all four features, from the reading alone (not tested).** The design margin
   m = min(c - x + omega x_theta) is positive, so W(t) = x (x - c - omega x_theta) has no real zero on the path but nearly
   touches one: near the closest point it is a quadratic, with a complex pair of zeros at x* +- i rho, rho about
   sqrt(2 m / kappa) (kappa: the curvature, not measured). The step's Taylor series has its pole there. The truncation
   remainder after kt = 36 orders is about (h / |t*|)^37 e^(i 37 arg t*), with t* = x* + i rho - x0. As D moves, m moves, so
   rho and arg t* move, and the phase 37 arg t* turns quickly: sampled at 2^-20 it is under-resolved (a ratio near 1, not 64),
   it is smooth in z (z only shifts x*, rho and m smoothly), it differs between z65r and z66 (their poles differ), and
   d(rho)/dD = (dm/dD) / (kappa rho) diverges as m falls to 0, which is where W0 can vanish and the series gives inf and
   NaN (B1, B2). It also explains why Newton reaches 4.5e-28 at D66: z absorbs the remainder at that D.

## The top five, ranked by fit

Features: (a) rough in D at fixed z; (b) smooth in z; (c) z-dependent; (d) grows toward the NaN edge. `+` fits, `~` partly,
`-` does not. These are judgments from the source; none was tested.

| rank | candidate | ids | a | b | c | d | why |
|---|---|---|---|---|---|---|---|
| 1 | the truncation remainder of the fixed-order series, whose phase 37 arg t* turns fast with D because the series' complex pole pair sits close to the path | C1, C2, C3 (source: B1) | + | + | + | + | finding 5. Under-resolved oscillation gives the measured ratio of 1.63. Smooth in z. The pole depends on z. The rate rises as m falls |
| 2 | the division by W0 and V0 at each step start, and the divergence of the series when the margin closes: the NaN | B1, B2, B3 | ~ | + | + | + | the same pole pair seen at k = 0. It gives the NaN edge and the growth, but is a smooth function of D until W0 = 0, so it explains the roughness only with rank 1 |
| 3 | dd rounding amplified by the march and by cancellation in the Cauchy sums | D1, D2, D3 | ~ | - | + | + | the only bit-pattern keyed operations, so the only strictly non-smooth ones. Finding 4 (size 3e-5 against 5e-32, smooth in z) argues against it |
| 4 | `Tilt::covers` and the plan's form (tilted against untilted recursion by x0) | A1, A2 | - | + | - | - | keyed on the plan alone, the same at every D. It explains why W65r and W66r have different plans, not a roughness along D |
| 5 | D's entry by `mp.mpf(D) - 2` and n1 | E1, E2 | - | + | - | - | exact for D66 + j 2^-20 (a double, n exact in dd), a polynomial coefficient: excluded |

Ranks 4 and 5 do not fit; they are listed because the order asked for five and to record that they were read and excluded.

## Tests that would separate ranks 1 and 3 (not run; held until t5 orders them)

| id | test | result under rank 1 | result under rank 3 |
|---|---|---|---|
| T1 | no solver: the autocorrelation and the sign pattern of each entry's d6 along j, from the stored m462 and m463 vectors | a stable local frequency (quasi-periodic), the same entries oscillating at all j | white: autocorrelation near 0 at lag 1 |
| T2 | F at (z66, D66 + j 2^-20) with kt = 48 instead of 36 on the same plan (kt is a solver argument, not a code change) | the rough part falls by about (h/|t*|)^12 per step and the NaN edge moves out | unchanged |
| T3 | F at (z66, D_j) with z66's lo parts nudged by 2^-110 of each entry (a measure of rounding noise directly), at two nudge sizes | the change is about 1e-30 and linear in the nudge | the change is of the size of the rough part, and independent of the nudge size |
| T4 | the same residual on the plan with every step halved (midpoints through `set_segs`; the library's own `taylor_check` does the same but is not exposed to Python) | the rough part falls by about 2^-36 | unchanged |

The quad-double residual cannot do T3's job: `qd_sizes!` (python.rs:344-360) builds it for M = 32 and 48 only. The tests are
evaluations of the stored vectors with glue of my own (no change to the kernel or to the walk's code). T2 to T4 are runs (each
about the cost of an m463 evaluation set), so they wait for t5.

## Disclosures

- This is a source read. No claim above was run. The ranks are judgments; the fits `+`, `~` and `-` are not measurements.
- The 6.57e-5 and 7.37e-5 margins are the design's model margins stored in the state meta (`design.model.margin`), made by
  the renode design and not recomputed from the kernel's path here.
- Finding 5 is a hypothesis built from the source and the measured ratios. rho, kappa, x* and arg t* were not computed, and
  the claim that the series' nearest singularity is the pair near the margin was not checked.
- The d6 ratio of 64 for a doubling of the step is the limit for an analytic function that is resolved at that spacing; I did
  not compute the d6 of a specific model.
- The kernel's exact hp commit is not identified beyond the model.rs history; multishoot, multisolver and multidouble are
  the versions named by the `.so`'s embedded paths.
- Nothing was pushed to the main repository. No forecast was written: no run was made.
