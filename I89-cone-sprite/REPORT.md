# REPORT: the cone condition over the whole range D >= 200 (#89, P10 and P12)

Branch `wip/i89-cone-range` of `~/w89cone`, from c9ecf7c5f. Started 2026-12-25 13:35 UTC, report written 15:07 UTC (1.5 hours of the 5).

## Verdict

**Yes.** For every real e in (0, 1/198], that is every real D >= 200, and every solution in the ball of the box that holds e, the
cone condition holds with room and Y(0, .) is not zero:

| box | e | D | ball radius r | largest m | largest e m^2 | least rho/(e m^2) | least abs Y(0,1) | test holds up to r = |
|---|---|---|---|---|---|---|---|---|
| 1 | [0, 1/2000] | 2002 to inf | 8.26e-15 | 1.53757 | 1.1789e-3 | 33.96 | 2.7192 | 0.60 |
| 2 | [1/2000, 13/10000] | 771.2 to 2002 | 1.31e-14 | 1.53590 | 3.0537e-3 | 13.11 | 2.7205 | 0.27 |
| 3 | [13/10000, 21/6250] | 299.6 to 771.2 | 2.71e-13 | 1.53450 | 7.8296e-3 | 5.114 | 2.7224 | 0.10 |
| 4 | [21/6250, 1/198] | 200 to 299.6 | 7.11e-13 | 1.52558 | 1.16603e-2 | 3.434 | 2.7274 | 0.058 |

m is an upper bound of sup |c| (the norm |c| of the center plus the change inside the ball), rho = 41/1024 = 0.040039. At D = 200 the
bound is 0.01166 (the point value at the node, 0.01162): your estimate of 0.012 was right, and it is now a bound. So the theorem of
proof/A_all_spacetime.md 5 holds for the whole family D >= 200, *conditional* on (H) and (H2) there, as before.

**Which ball the statement is about.** Boxes 1, 2, 3: the later and sharper runs (`~/in89cone/box1p`, `box2p`, `box3p`; radii 8.26e-15,
1.31e-14, 2.71e-13 from their join logs, to which the program adds 1%). Box 4: `~/in361box4/join`, which is main's `data/nk_box4.json`
(7.11e-13). Not main's older records of boxes 1 to 3 (6.14e-13, 3.35e-11, 2.45e-12): their polynomials were not in the inputs. The test holds
for any radius up to the last column, so the statement also covers a solution of another ball that lies within that distance of
these centers; that the two runs of a box hold one solution is **not checked**, and needs the older polynomials (or `nk_box_record.py`
records for the three later runs).

**Status.** The numbers are *certified* only in this sense: every bound in `cone_range.py` is a python-flint ball; trusted code is
`cone_range.py`, python-flint 0.9.0 / FLINT 3.6.0, the four rows of A_finite_D_review.md 3 (*proved* by hand there, imported from
`c_change_89.py`), and the inputs (the polynomial, the join log's r). **`cone_range.py` has had no independent review**, and I did not
start a subagent (your instruction: ask first). The theorem itself stays *proved* by hand and *conditional* on (H), (H2).
Independent evidence that is not a proof: at all 190 nodes the program's ||c|| is below the samples' n[1] by 5e-5 to 1.2e-3 (their n is
raised for the neighborhood), it gives the four rows of A_finite_D.md 2 to 5e-7, and a float64 FFT solver that shares nothing with it
agrees on ||c|| to 1.9e-10 at D = 200.
## The derivation on paper (step 2), in full

Notation as in proof/A_finite_D_review.md 3: ρ = 41/1024, ‖f‖ = Σ|f(p, μ)|ρ^p, e₁ = e/(1 − e), x = (Y, ω), x̄(e) the center
polynomial, Ē its E, c̄ its c. nY, nZ, nE, nc are the norms of the center's fields (with their tails), mY = ‖|μ|Y‖.

**Why the fixed point of E is a field.** Φ_x(E) = D[P + e₁uE(P − E)], P = ½(Y² + euZ²), Z = B(cY), c = exp(IE). The coefficient
Φ(E)_p depends on E_q for q < p only (c_p on E_{<p}, Z_{p−1} on c_{≤p}, P_p on Z_{<p}, E_p on P_{≤p} and E_{<p}). So for given
(Y, ω) there is exactly one formal series E, and any fixed point in 𝒜 is it. Existence in 𝒜 is the question, and Banach answers it.

**Lipschitz constant on a ball.** ‖B‖ ≤ 1/ρ (the multiplier 2(p+1)/(2p+2+iμω) has modulus ≤ 1 for real ω, and B shifts the power),
‖I‖ ≤ ρ/2, ‖D‖ ≤ 1. For ‖E‖ ≤ N_E, ‖c‖ ≤ N_c, ‖Z‖ ≤ N_Z, ‖Y‖ ≤ N_Y, ‖P‖ ≤ N_P = (N_Y² + eρN_Z²)/2 and a direction h:
dc = c·Ih, ‖dc‖ ≤ N_cρ‖h‖/2; dZ = B(dc·Y), ‖dZ‖ ≤ N_cN_Y‖h‖/2; dP = euZ dZ, ‖dP‖ ≤ eρN_Z N_cN_Y‖h‖/2;
dΦ h = D[dP + e₁u(h(P − E) + E(dP − h))]. Hence ‖dΦ‖ ≤ q := dp(1 + e₁ρN_E) + e₁ρ(N_P + 2N_E), dp = eρN_ZN_cN_Y/2.
This is the g of `c_change_89.py`'s `column_c`. On a convex ball the mean value inequality gives a Lipschitz constant q.

**The center's E over an interval of e.** With e a ball, the window arrays contain Φ_e(E₀) − (the window part) for every e in the
interval. E₀ is the midpoint of the computed E, d = ‖Φ_e(E₀) − E₀‖ ≤ Σ_p (ball radius + remainder) + the tail above the window.
The tail: x^{−(N+1)} ‖Φ(E₀)‖_{xρ}, with ‖c(E₀)‖_{xρ} ≤ exp(xρ‖E₀‖_{xρ}/2), ‖Z‖_{xρ} ≤ ‖c‖‖Y‖/(xρ), ‖P‖, ‖Φ‖ by the same
estimates. On B(E₀, ε) the norms are N_c = ‖c₀‖e^{ρε/2}, N_Z = ‖Z₀‖ + ‖c₀‖expm1(ρε/2)N_Y/ρ, N_E = ‖E₀‖ + ε. If q < 1 and
d + qε ≤ ε, Φ maps the ball into itself and contracts, so Ē ∈ B(E₀, ε), nc = N_c, nZ = N_Z, nE = N_E.

**The change inside the ball, for E free.** Let ‖ΔY‖ + |Δω| ≤ r. For E with ‖E − Ē‖ ≤ v_ε, put c = exp(IE), Z, P, Φ_x(E) of the
definitions (no equation is assumed to hold). Then ‖c − c̄‖ ≤ nc·expm1(ρv_ε/2) (c = c̄·exp(I(E − Ē))), ‖Z − Z̄‖ ≤ z(a) with
z(a) = (a(nY + r) + nc r)/ρ + (r/2ρ)(mc nY + nc mY) (B_ω − B_ω̄ has multiplier ≤ |μ||Δω|/(2(p+1)), and |μ| is subadditive),
‖P − P̄‖ ≤ p(z) = (r(2nY + r) + eρ z(2nZ + z))/2, and, since Φ_x̄(Ē) = Ē,
‖Φ_x(E) − Ē‖ ≤ p(1 + e₁ρnE) + e₁ρv_ε(nP + p + 2nE) + e₁ρv_ε² — the four rows, each a bound for every E of the ball. If the four
rows at v = (v_a, v_z, v_p, v_ε) are strictly below v, Φ_x maps the ball into itself. If q at (nc + v_a, nZ + v_z, nE + v_ε, nY + r)
is below 1, it contracts, so it has a fixed point there, and the formal series E_x is it. No continuity along a segment is needed:
the old argument ("the first time a change touches its entry of v") is replaced by a self-map on a ball. mc = ‖|μ|c̄‖ is bounded as
in c_change_89.py (column bound for the direction iμȲ, the θ shift).

**Over e in an interval.** All of q, the rows and `column_c` are nondecreasing in e (through e, e₁) and in every norm. So one vector,
verified with e at the upper end of the interval and with upper bounds of the norms over the interval, holds for each e in it.

**What the program does not prove.** (a) that the join log's r is the radius in the norm with weights ρ^p and weight 1 on ω
(the margin is 10⁸ to 10¹⁰: the test holds up to r = 0.058 to 0.6); (b) that the center polynomial it reads is the one the
certificate is about (the defect of the selection equation, 6×10⁻¹², and the samples' norms say so, no more); (c) the review of the four rows
is the old one (A_finite_D_review.md 3, A_finite_D_close_review.md 2).

## The branch's commits (`git log c9ecf7c5f..HEAD`, patches in `~/out89cone/patches/`)

```
128fcdfca cone_range.py: bound e m^2 and Y(0, 1) over a box of e (#89)
9da9a4dfa cone_range.py: nodes, single D, planted and fit modes
85a3bd38e cone_range.py: reach column, fit root scan, --noreach
6c1c5f159 proof: A_finite_D section 6, cone condition for every D >= 200 (#89)
9d704989c proof: trim A_finite_D section 6 to 60 lines; cone_range.py guards
```

Files: `solver/inner_conv/cone_range.py` (about 640 lines; imports `c_change_89.py` for its four rows; no `np.longdouble`, so it runs on
ARM Macs), `solver/inner_conv/data/cone_range.csv` (12 rows: per box the first interval, the last interval, and the whole box),
`solver/inner_conv/data/cone_range_nodes.csv` (190 rows, the node values the fit uses; a second CSV, which you did not list),
`proof/A_finite_D.md` (section 6, 60 lines), and `SOFTWARE.md` (one number, from `make_doc_index.py write`, as asked).
Logs and the run scripts are in `~/out89cone/` (`run_final2.log`, `nodes_final2.log`, `single_final3.log`, `fit_final2.log`,
`planted_*`, `ctl_*`, `codes_*.txt`, `runall.sh`, `controls.sh`, `final2.sh`, `final3.sh`); inputs unpacked in `~/work89/`. **Raw output is
not in the raw-data repository**: I have no credentials. The logs are small; please copy `~/out89cone/*.log` into a folder `I89-cone-sprite/`
of choptuik-large-d-raw.

## Commands run (all from `~/w89cone/solver/inner_conv`, under `nice -n 10`, at most 4 processes)

| command | exit | decisive line |
|---|---|---|
| `cone_range.py run --sub=32 --procs=3 --csv=data/cone_range.csv` boxes 1 to 4 (`run_final2.log`, 14:36 to 14:45) | 0 | `PASS`; box 4: largest e m^2 = 0.011660283, least rho/(e m^2) = 3.4338, defect 6.08e-12; CSV identical to the first run's |
| `... nodes --csv=data/cone_range_nodes.csv` (`nodes_final2.log`, 14:45 to 14:56) | 0 | `PASS`; mine/theirs for abs c: 0.9988 to 0.99995 in every box; the samples' e equal the nodes plus de to 0 |
| `... single` at D = 1e5, 1e4 (box 1), 1000 (box 2), 300 (box 3) (`single_final3.log`) | 0 | my ‖c‖ 1.536705695, 1.536317450, 1.532498460, 1.523103535 against the printed 1.536706, 1.536317, 1.532498, 1.523104 |
| `... planted ... --at=1/200 --rscale=1` (`planted_r1_final3.log`) | 0 | float ‖c‖ 1.516985482590, mine 1.51698548278; every actual/bound <= 0.07 |
| `... planted ... --rscale=1e6` (`planted_r6_final2.log`) | 0 | r' = 7.18e-7: actual abs dc at most 0.0676 of my a = 1.314e-6 |
| `... fit --csv=data/cone_range_nodes.csv` (`fit_final2.log`) | 0 | D = 56.4 to 56.8 (degrees 2 to 4) |
| `wrap_prose.py --since c9ecf7c5f`, `proof_status_lint.py`, `check_links.py`, `make_doc_index.py check`, `check_csv_makers.py`, `solver/proof/check_la_sites.py` | 0 each | `0 of 259 files gained prose lines over 120`; `0 broken`; `check: pass`; `3081 sites ... 0 left` |
| `check_numbers.py --selftest` (not asked; `check_numbers_selftest.log`) | log ends with the selftest lines, exit not recorded | the numbers I wrote are in no file it reads |

**Controls (step 7), each exit 1** (`ctl_*.log`, `codes_final3.txt`, `codes_final2.txt`):

| control | exit | what fails |
|---|---|---|
| `run --mutate=cone` (m times 3), boxes 3, 4 | 1 | box 4 largest e m^2 = 0.1075 > rho (box 3 too) |
| `planted --rscale=1e6 --mutate=nochange` (a left out, r' = 1e6 r) | 1 | actual abs dc = 8.9e-8 against a = 0, and ‖c'‖ = 1.516985520 above m = 1.516985483 |
| `planted --rscale=1 --mutate=nochange` | 1 | the same through the comparison of dc alone (9e-14 against 0); the norm comparison alone would not see it at r = 7e-13, which is why the 1e6 run exists |
| `run --mutate=dropsub` (last interval of box 4 left out) | 1 | `covering the box: False` |
| `run --mutate=wrongbox` (box 3's polynomial read for box 4) | 1 | defect of the selection equation 8.6e-2 against 6e-12 |
| `nodes --mutate=cone` | 1 | mine/theirs 2.9966 to 2.9998 |

Superseded logs, kept: `run_try.log`, `nodes_try.log` (before a bug of mine in the norm of Z, a missing remainder, was fixed; it moved Z by 1e-9), `run.log`, `nodes.log`, `single.log`, `planted*.log`, `fit.log` (earlier runs of the same commands), `ctl_nochange.log` (the traceback below).

The first `nochange` run exited 1 on a `ZeroDivisionError` (a = 0): not a detection. I fixed the division and reran; the logs
`ctl_nochange_*.log` are of the fixed code.

## Steps 5 and 6 in short

**e -> 0.** m is at most 1.5376 on every box, so e m^2 <= 2.365 e and rho/(e m^2) >= 0.01694 (D - 2): 1084 on the first interval of box 1,
growing without limit. The theorem claims nothing at e = 0, so the covered set is every real D in [200, infinity) and D = infinity is not in it
(box 1 passes its test at e = 0 only trivially: e m^2 = 0). For integer D the theorem gives a spacetime of dimension D. For real D that
is not an integer there is no manifold of that dimension, and the statement is the one A_all_spacetime.md gives for symbolic n (Statement 1,
"for symbolic n via the closed forms"): a solution on Omega_rho of the equations of spherical symmetry (Hamiltonian, slicing, momentum
and wave equations) with n = D - 2 a real parameter, discretely self-similar, regular at the center, smooth across its past light cone and
singular at (0, 0). Statement 2 (smooth in Cartesian coordinates) is for integer D only.

**How low (*numerical evidence*).** ‖c‖ at the 190 nodes (D 200 to 3.5e6) fits polynomials in e of degree 1 to 4 (la.polyfit, residual
2.9e-4, 7.7e-6, 1.8e-7, 4.8e-9). The first e beyond the data where e‖c‖^2 = rho is at D = 55.4, 56.8, 56.4, 56.6. At e = 0 it is
n = D - 2 = ‖c‖^2/rho = 58.98, D = 60.98. A_all_spacetime.md section 4 "59" is this n (the table column is "n above which"), not D; the
task text calls it D. At finite e, ‖c‖ falls (1.5367 to 1.5168 at D = 200) and the bound moves down to D about 56.5. The spread is over the
degree of the fit, not an error bar; this is a 3.6-fold extrapolation in e, it is a bound of sup c (c_max is 1.2 at D = infinity, so
e c_max^2 < rho from D about 36), and it says nothing certified below D = 200.

## What is not done

1. No independent review, and no second implementation of the field computation (the node norms of `nk_point.py` and the float64 solver
   are cross-checks, not a second program). I did not use subagents.
2. The older runs of boxes 1 to 3: not covered by the statement unless their centers are within the last column of the table of the
   new ones. The new runs have no `data/nk_box<n>.json` record and no join between boxes.
3. The 1.01 factor on the join log's r is an allowance for the three printed digits. The records should store the radius with 6 digits.
4. `cone_range.py` takes the join log's r to be in the norm |dY| + |dw| (weights rho^p on Y, 1 on w). I did not trace the unit of the
   radius through `nk_point.py`; the test holds for 1e8 to 1e11 times r, so a different weight on omega changes nothing.
5. The intervals use N = 100 powers, |mu| <= 64 and 32 intervals per box; tightening (more intervals) lowers m by up to 0.4%.

## Anything wrong in the notes

- `A_finite_D.md` section 2 and `c_change_89.py`'s docstring say the changes are "finite and continuous along the segment from the center
  to the solution" (finding 2 of A_finite_D_close_review.md, repaired in the text by a pointer to `grow`). Section 6 now gives an argument
  that does not use a segment (self-map and contraction for E free in the ball). Suggest pointing section 2 at section 6.
- `A_finite_D.md` "In short" and its status paragraph still say the cone condition is checked at four D.
- `PROOF_QUEUE.md` P12 says the cone condition "is checked at these four D and not yet over the whole range".
- `A_all_spacetime.md` section 4 gives "59" for the fields at e = 0: that is n = D - 2 (D = 61.0), see above.
- `A_all.md` section 7's family rests on the older runs of boxes 1 to 3; the later runs (`box1p` to `box3p`) have no record in main.

## Proposed changes (not made: you asked me not to edit these files)

```diff
--- proof/A_all.md   (table at the top, row "one solution near the center at every real D >= 200 and at D = infinity (section 7)")
-| ... | *certified* | `nk_box.py`, `nk_point.py`, `nk_fixed.py` | ...
+| ... | *certified*; every solution in these balls is a spacetime for D >= 200 (e m^2 <= 0.0117 < rho, abs Y(0,1) >= 2.7, [A_finite_D.md](A_finite_D.md) 6), *conditional* on (H2) | `nk_box.py`, `nk_point.py`, `nk_fixed.py`; for the cone `cone_range.py` | ...; `cone_range.py` not yet reviewed
```

```diff
--- proof/A_finite_D.md   ("In short", and the last sentence of **Status:**)
 - At each of the four dimensions two programs prove ...
 - The same holds as one family for every real D >= 279.8 (both programs).
+- For every real D >= 200 and every solution in the certified balls, e m^2 <= 0.0117 < rho and abs Y(0, 1) >= 2.7 (section 6,
+  `cone_range.py`, *certified*, not yet reviewed), so the theorem of A_all_spacetime.md 5 applies to the whole family.
 - This does not close Corollary C. ...
```
In **Status:** add "and, by section 6, for every real D >= 200 (the cone condition and Y(0, .) not zero)".

```diff
--- notes/PROOF_QUEUE.md   P10, end of the status cell
+; every solution in these balls has e m^2 <= 0.0117 < rho and abs Y(0, 1) >= 2.7 for every real D >= 200 (`cone_range.py`, [A_finite_D.md](../proof/A_finite_D.md) 6, *certified*, not yet reviewed), so A_all_spacetime.md 5 gives a spacetime (integer D) or a solution of the reduced equations (real D) over the whole family, *conditional* on (H2); not done: the older and later runs of boxes 1 to 3 are not joined
--- notes/PROOF_QUEUE.md   P12
-that condition, which makes the solution a spacetime, is checked at these four D and not yet over the whole range;
+that condition, which makes the solution a spacetime, is checked over the whole range D >= 200 by `cone_range.py` ([A_finite_D.md](../proof/A_finite_D.md) 6, *certified*, not yet reviewed);
```

## Proposed findings row (398 characters, *certified*)

```
F1024,2026-12-25,"Every solution in the certified balls at every real D >= 200 has sup|c| <= 1.5376 and e m^2 <= 0.011661 < rho = 41/1024 (rho/(e m^2) >= 3.43), and |Y(0,1)| >= 2.719, so the theorem of A_all_spacetime.md 5 applies to the whole family (conditional on its H, H2). cone_range.py bounds these in python-flint balls on 128 intervals of e; its norms agree with the samples' at 190 nodes. Not yet reviewed.",certified,result,selection rule,#89 #361,main <sha>; raw I89-cone-sprite <sha>,
```

## Proposed issue comment for #89

> The cone condition and Y(0, .) not zero now hold over the whole certified range. `solver/inner_conv/cone_range.py` (branch
> `wip/i89-cone-range`, from c9ecf7c5f) bounds, in python-flint balls on 32 intervals of e per box, the norm |c| of the center's field, the
> change of c inside the ball (the four rows of A_finite_D_review.md 3, now with a self-map and a contraction for E in the ball instead of
> continuity along a segment), and |Y(0, 1)|. For every real D >= 200 and every solution in the box's ball: m <= 1.5376,
> e m^2 <= 0.011661 < rho = 41/1024 (rho/(e m^2) >= 3.43, at D = 200), |Y(0, 1)| >= 2.719. Boxes 1 to 3 are the later runs (radii 8.3e-15,
> 1.3e-14, 2.7e-13), not the older records; box 4 is `nk_box4.json`. So the theorem of A_all_spacetime.md 5 holds for the family D >= 200,
> conditional on (H), (H2): a spacetime for integer D, a solution of the reduced equations of spherical symmetry for real D. At e -> 0 the
> margin grows like 1/e; nothing is claimed at D = infinity. Checks: all 190 nodes below the samples' norms, the four rows of A_finite_D.md 2
> to 5e-7, a float64 solver to 1.9e-10; five controls exit 1. Numerical evidence only: extrapolating |c| gives D about 56.5 as the
> lowest D at which e |c|^2 < rho. Not done: an independent review of `cone_range.py`; the join of the older and later runs of boxes 1 to 3.
> Notes: A_finite_D.md section 6; data/cone_range.csv.
