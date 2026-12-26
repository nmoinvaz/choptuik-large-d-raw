# REPORT: independent review of the hypotheses of Theorem B(3), and the test at the new constants (#364, P1)

Started 2026-12-26 15:03 UTC, finished 15:30 UTC (clock of the sprite). Branch `wip/i364-hyps-review` from 9b2746052.
Patches: `~/outhypsrev/patches/` (2 files). Raw work: `~/outhypsrev/work/` (copy of the chain's run folder, the new scans).

## Verdict

**No step of proof/B3_hyps.md is wrong in a way that moves a number.** B3_chain.md's table may say:

| row | status | condition |
|---|---|---|
| H9 | *proved* | H1; B3_scope 17.6 (`b8m3_sigma.py`) |
| H10 | *proved*, σ_min ≥ 0.8119 *certified* (balls) | ε_L, m_∂, ℓ̃ as stored |
| H8 | *certified* | χ, ρ_P, ρ_C only from the author's program (I rebuilt ψ_P, ψ_C, A, the sum) |
| H4 | A2 *certified* (factor 1.039 against 10⁶); A4 *certified* at 14 values of ln n from 66 to 400 | δ_Φ nonincreasing between them: argued |
| H7 | (S1) *certified*; (N) *proved* by hand | LC(3) uniqueness above ln n = 20: argued; findings 1 to 3 |

**Theorem B(3) as now true** (*conditional*): assumes H1 (Braaksma, cited), H2, H3, H5, H6, H11 as B3_chain §1 states them,
LC(3)'s uniqueness for every real n ≥ e¹⁵, and the by-hand parts (N), the monotone extensions in n. Chain: u\* = 0.00855,
targets 0.0033, 0.0048, u\*, anchor Z = 0.0026, pad 10⁻¹². For every real n ≥ e^{101.2} exactly one p_n ∈ X(3) solves the
outer selection condition at D = n + 2, three harmonics, and |p_n − p\*|_∞ ≤ e^{77.3}/n. The degree step gives 101.18 (exact
constant, scan, grid 0.01), 101.165 by my formula; Krawczyk (uniqueness, κ ≤ 1.0001) 100.18. B3_chain's 102.5, e^{77.55} are
B7's row-sum test, which drops the flow's tail. **The link that stops ln n₀ from going below 100** is the degree step (101.2),
then Krawczyk (100.2), then H2's chain, whose records start at ln n = 100.

## Findings (ranked; none is a wrong step)

1. gap: (N)'s last line. Y⁺(√(nz)) lives on |z| ≤ n^−0.4 (arc mode); W_arc on |z| = s₀ is the flow of Lemma C′ from there.
2. gap: (N)'s limit in the class: topology and the closing of R_c(1) = 0 (equicontinuity from the class's derivative bounds).
3. gap: LC(3)'s contraction is certified at ln n = 15, 20 only (B3_scope 16.1); uniqueness above is argued. (N) uses it on [e¹⁰⁰, e¹⁸⁵].
4. gap: J10 `region` cells stop at g(θ₂) (j1_close_M3.py 757–760): stage 3's `domain_ratio` 0.9879, true 0.9993. `s1` covers it.
5. wording: ln n₁ = 71.72, 127.33, 185.03 need `s1 --nth=96 --nr=6`; the plain command gives 71.78, 127.62, 186.01. Round up. Only n₁ < ∞ is used.
6. wording: the integral lemma holds exactly for q + 2 ≥ 0; the chain has q = Re λ − 1 ≥ 1.2176.
7. wording: B3_hyps §6 row 2 pairs the tail in μ, σ with ℓ̃ without the tail: 101.541; with the stored tail value 101.595.
8. wording: Krawczyk at the new L is 100.18 (scan) / 100.35 (B7); B3_chain §1's "nobody", "one reader" rows are out of date.

Forecast (forecast.md): (N) and the descent first, H8's integral lemma second. Scored: (N) gave findings 1 to 3 as forecast;
the lemma holds for the exponents used; no error in H10. Forecast numbers: B7 and RV3 as stored reproduced exactly (102.5, 101.55);
new ℓ̃ gave 101.2 (forecast "about 101.2"), Krawczyk 100.2 (forecast 100.6: wrong, it fell with L too), ln C₇ 77.3 (forecast 77.4).

## The test (task step 7)

| test | ℓ̃ (ν = 1, 3) | Krawczyk | degree | ln C₇ |
|---|---|---|---|---|
| B7 as stored (b7_M3.py b7, row sum, flow only) | 2.569, 6.553 ×10⁻⁶ | 100.7 | 102.5 | 77.5504 (equal to the stored record) |
| B7, new ℓ̃ flow only | 1.549, 4.132 | 100.25 | 102.05 | 77.089 |
| B7, new ℓ̃ with the tail | 1.681, 4.490 | 100.35 | 102.15 | 77.172 |
| RV3 as stored (b7_M3_check.py b7, exact σ 0.8059, tail) | 2.569, 6.553 | 100.59 | 101.55 | 77.656 |
| RV3, new ℓ̃ flow only | 1.549, 4.132 | 100.10 | 101.09 | 77.195 |
| RV3, new ℓ̃ with the tail | 1.681, 4.490 | 100.18 | 101.18 | 77.278 |
| formula, σ 0.81191 (mine), Δ 6.3×10⁻⁴ | 1.681, 4.490 | – | 101.165 | – |

± is the grid step (0.05 for B7, 0.01 for RV3). New ℓ̃ from `b3_hyps_check.py ell`: ℓ̃ with the tail is the right pairing for RV3.

## Commands (cwd, exit, decisive line)

All in `~/outhypsrev/work/run` (copy of `I364-b3chain-sprite/run`, `kframe_V_ref_M3.json` added from `I364-b7m3-rev-sprite`) unless noted;
`nice -n 10`, one to three processes, ulimit −v 3.5 GB.

| command | exit | decisive line |
|---|---|---|
| `b7_M3.py b7 --M=3 --adj=… --lnmin=100 --kappa=1.0001 --chain=0.0033,0.0048,0.00855 --chain_lnn=100 --chain_anchor=0.0026 --paths=b7_M3_path_far.json` (B7_final) | 0 | ln_n0_degree 102.5, krawczyk 100.7, lnC7 77.5504 |
| `b3_chain_check.py rvb7 --rec=b7_M3_result_Tustar.json … --rho=exact --sigma=ball --kappa=1.0001` (RV3) | 0 | σ 0.805890, degree 101.55, Krawczyk 100.6 |
| `b7_M3_check.py b7 … --L=… --lo=99 --hi=104 --step=0.01` ×3 (old, tail, flow only) | 0 ×3 | 101.55 / 101.18 / 101.09 |
| `b3_hyps_review.py b7new --L=…` ×2; `--selftest`; `--selftest --mutate=L10` | 0, 0, 0, 1 | 102.05, 102.15; 102.5, 100.7, 77.5504; fails |
| `b3_hyps_check.py sym, sigma, ell, delta, s1` (author, in the tree) | 0 ×5 | 101.541; ℓ̃ 4.490×10⁻⁶; δ_Φ 181.41; ln n₁ 186.01 (48 × 3 tiling) |
| `b3_hyps_check.py s1 --nth=96 --nr=6 --json=…` | 0 | ln n₁ 71.72, 127.33, 185.03 |
| author's ten mutations (sym ×3, sigma ×2, ell, delta ×2, s1 ×2) | 1 ×10 | caught |
| `b8m3_h8.py 66,67,68,69,71,76,90,120,200,400 --box=uniq --d0=2.43e7` | 0 | δ_Φ 198.82 … 181.395, all ≤ 200 |
| `b3_hyps_review.py sigma, intlemma, n0, descent, sym` | 0 ×5 | σ_min 0.81191; ratio 1.000000; 101.165; D1 to D4; Y1 to Y4 |
| my 13 mutations (`~/outhypsrev/mutations_exit.txt`) | 1 ×13 | each caught |
| `wrap_prose.py --since`, `proof_status_lint.py`, `check_links.py`, `make_doc_index.py check`, `check_la_sites.py`, `check_csv_makers.py` | 0 ×6 | pass |

## Proposed diffs

`~/outhypsrev/proposed/B3_hyps.diff` (71 lines) and `B3_chain.diff` (48 lines); the files are in the same folder. Hunks: B3_hyps §3
(H7 row, ln n₁ rounded up with the command, (N)'s statement and last sentence), §5 (q + 2 ≥ 0), §6 (row 2, Krawczyk); B3_chain §1 (rows
H4, H7, H8, H9, H10; theorem 101.2 and 77.3), §3 (102.5 stood only with H10 → 101.2), §5 (the link). Not applied.

## Not done

A second program for (S1) (the planted linear flow covers θ = 0 only; but the descent needs only n₁ < ∞); LC(3)'s contraction at ln n = 100,
185; ℓ̃₀, ρ_P, ρ_C, χ by my own code; a ball θ-maximum for σ; the J1 chain (target 0.0058); H1; the monotone fall of δ_Φ between my points.

## Anything wrong in the notes

B3_hyps §3 table (ln n₁ rounded down, plain command gives other numbers); §5 (lemma without its range); §6 row 2; B3_chain §1 rows H4, H7 to H10 and
§3, §5 (102.5 → 101.2); J10 `region` sliver; B3_hyps §3 (N) text for the arc; B3_scope 16.1 (uniqueness only certified at ln n = 15, 20).

## Proposed findings row (status: *numerical evidence* for the numbers, *proved* by hand for H9, H10)

`#364 P1: H9, H10 proved, H8, H4 certified, (N) proved by hand (3 gaps, none a wrong step); with 4.49e-6 for l~ the degree step gives ln n0 101.18, Krawczyk 100.18, ln C7 77.28 (B7 row-sum test 102.15, 77.17); rest of chain certified from ln n = 100.`

## Proposed issue comment

Review of B3_hyps (H4, H7 to H10) finished on branch wip/i364-hyps-review. No wrong step. H9 and H10 hold (σ_min ≥ 0.8119 by my own inverse; antisymmetry for every t; the 200 t-balls cover [0, 1]). H8: ψ_P, ψ_C, A rebuilt, integral lemma holds for q + 2 ≥ 0. H4: A2 factor 1.039, A4 checked at 14 values of ln n up to 400. H7: my proof of (N) follows the note's route with three gaps (arc data from Lemma C′, equicontinuity at x = 1, LC(3) uniqueness certified only at ln n = 15, 20); the descent needs only n₁ < ∞. With ℓ̃ = 1.68e-6, 4.49e-6 the exact-constant test gives ln n₀ = 101.2, Krawczyk 100.2, ln C₇ = 77.3 (B7's row-sum test: 102.15, 77.17; as stored it reproduces 102.5, 77.55). Diffs for B3_hyps.md and B3_chain.md §1, §3, §5 are in the report.

## Diffs in full

```diff
--- /home/sprite/whypsrev/proof/B3_hyps.md	2026-12-26 15:02:31.264105651 +0000
+++ proposed/B3_hyps.md	2026-12-26 15:19:00.556271389 +0000
@@ -10,7 +10,7 @@
 |---|---|---|---|
 | H9 | $`k_{-\nu}=-\overline{k_\nu}`$, $`L_{u_*}(\Psi_{\rm out})_{-\nu}=-\overline{L_{u_*}(\Psi_{\rm out})_\nu}`$, and the same for the exact tail map, real p | *proved* (§1) | the outer $`Y^-=\sigma Y^+`$ is a definition; its σ-invariant class is B3_scope 17.6 |
 | H10 | the degree step with $`(1-\mu)\sigma_{\min}`$ | *proved* (§2); σ in balls by a second program | the three inputs of §2 |
-| H7 | (S1): $`\ln n_1=71.7,\,127.3,\,185.0`$; (N) | (S1) *certified* (balls), (N) *proved* (§3) | $`n_1\le e^{100}`$ fails for stages 2, 3: (M) needs (N) |
+| H7 | (S1): $`\ln n_1=71.8,\,127.4,\,185.1`$ (rounded up; only $`n_1<\infty`$ is used); (N) | (S1) *certified* (balls), (N) *proved* (§3) given LC(3)'s uniqueness at every n (certified at ln n = 15, 20, argued beyond) | $`n_1\le e^{100}`$ fails for stages 2, 3: (M) needs (N) |
 | H4 | A2: factor 1.04, not $`10^6`$; A4: δ(M = 3) ≤ δ_ref | *proved* (§4) | none |
 | H8 | the rest of ℓ̃ | *proved* (§5) from Lemma L's formulas | the sups of lemma L (certified inputs) |
 
@@ -100,11 +100,11 @@
 
 | stage target t (c) | G | its stiff part $`\tfrac12\cos\theta(1/s_0-1/g)`$ | ln(bound/ball) at e¹⁰⁰ | ln n₁ |
 |---|---|---|---|---|
-| 0.0033 (0.01) | 56.50 | 49.78 | −28.28 | **71.7** |
-| 0.0048 (0.01) | 112.11 | 97.13 | +27.33 | **127.3** |
-| 0.00855 (0.2339) | 169.81 | 142.82 | +85.03 | **185.0** |
+| 0.0033 (0.01) | 56.50 | 49.78 | −28.28 | **71.8** |
+| 0.0048 (0.01) | 112.11 | 97.13 | +27.33 | **127.4** |
+| 0.00855 (0.2339) | 169.81 | 142.82 | +85.03 | **185.1** |
 
-(S1) holds for n ≥ n₁ at each stage: *certified* (balls; the crude bound is the review's, written for M = 1). **n₁ below
+(S1) holds for n ≥ n₁ at each stage: *certified* (balls; the crude bound is the review's, written for M = 1; the table is `s1 --nth=96 --nr=6`, the default 48 × 3 gives 71.8, 127.6, 186.1). The descent below needs n₁ < ∞ and nothing else of its value. **n₁ below
 e¹⁰⁰ does not follow** for stages 2 and 3: the stiff term of the Φ row alone is 97 and 143 (a fast mode of W grows by
 that much along the real ray), and the planted linear flow along θ = 0 gains $`e^{145.15}`$ against $`e^{169.81}`$
 (`s1_planted.log`; `--mutate=stiff` gives G = 20, caught). So stage 1 is (M) by steps 0, 1, 5 at n ≥ e¹⁰⁰; stages 2 and
@@ -112,8 +112,9 @@
 hold for every n ≥ e¹⁰⁰ (`region`), and the descent needs (N).
 
 **(N).** *Statement.* For the gauge $`c(0)=c^K(0)+d(n,p)`$, d continuous, the centre-regular solution $`Y^+(x;n,p)`$ of
-B8's ODE $`x u'=F(x,u;n,p)`$ is continuous in (x, n, p) on $`\{x\in\mathcal D_n\}`$; so $`Y(z;n,p)=Y^+(\sqrt{nz};n,p)`$
-is on the arc and the rays, for n in a compact interval $`[n_a,n_b]\subset[e^{15},\infty)`$ and p in the real box.
+B8's ODE $`x u'=F(x,u;n,p)`$ is continuous in (x, n, p) on $`\{x\in\mathcal D_n\}`$ (arc mode: $`|x|\le n^{0.3}`$, i.e. $`|z|\le n^{-0.4}`$), for n in a compact
+interval $`[n_a,n_b]\subset[e^{15},\infty)`$ and p in the real box. The data $`W_{\rm arc}(\theta;n,p)`$ on $`|z|=s_0`$ is then continuous because it is the
+flow of the outer ODE along the ray from $`|z|=n^{-0.4}`$ (Lemma C′ gives it for every n ≥ e⁶⁶): $`Y^+(\sqrt{nz})`$ itself does not reach $`|z|=s_0`$.
 *Proof.* (a) (B8_constants 4, 10: taken) F is rational in (x, u, n) and analytic in p where C and
 $`D=x^2-C^2`$ are invertible. At x = 0 its linearization has eigenvalues 0 (on V, c) and $`-(n-1)`$ (on S, β), so
 $`2k+n-1\ne0`$ in the recursion; by Briot–Bouquet there is exactly one analytic solution with $`S(0)=\beta(0)=0`$,
@@ -126,7 +127,8 @@
 dependence of ODE solutions on parameters and data gives the claim. The caveat of B1_ustar_M_review 2.1 (the disc of (a)
 shrinks like $`n^{-1/2}`$ in ξ) is why the interval is compact. For the LC(3) gauge: d(n, p) is continuous in n, since
 $`Z=Z^K+U`$ is bounded in the class $`\mathcal K_h`$ uniformly on $`[n_a,n_b]`$, a limit $`n_k\to n`$ is a solution in
-the closed class, and uniqueness (B3_scope 16) identifies it. $`\blacksquare`$ (N) is by hand: no program, one reader
+the closed class (locally uniform convergence on compacta of $`\mathcal D_n\cup L`$; the class bounds $`|U|\le hw`$, $`|xU'|\le h_{Sp}nw`$ are closed, and the derivative bound gives
+the equicontinuity at x = 1 that carries $`R_c(1)=0`$), and uniqueness (B3_scope 16: certified at ln n = 15, 20, argued by the monotone majorants beyond) identifies it. $`\blacksquare`$ (N) is by hand: no program, one reader
 (me).
 
 ## 4. H4: A2 and A4 (`delta`, exit 0; `--mutate=dphi|kphi`: 1, 1)
@@ -163,7 +165,7 @@
 $`\rho_C=\chi_C-u_*(\chi_S\mathcal C^{-1})[Q\cdot]`$ (the big D and S parts cancel in $`\rho_P`$; without ξ the rest is
 16 to 23× larger: caught). Lemma L's integral formulas (B_chain 2.3, for the fast-type solution, from 0):
 $`\psi_P=V\tilde p`$, $`|\tilde p_j(z)|\le Ae^{-1/2z}z^{{\rm Re}\lambda_j+1}`$ from
-$`\int_0^ze^{-1/2t}t^{q}dt\le2z^{q+2}e^{-1/2z}`$; $`\psi_C=\int U_CK_P\psi_P`$,
+$`\int_0^ze^{-1/2t}t^{q}dt\le2z^{q+2}e^{-1/2z}`$ (for q + 2 ≥ 0; here q = Re λ_j − 1 = 1.22 and the 1/2 of dt/2t cancels the 2); $`\psi_C=\int U_CK_P\psi_P`$,
 $`|\psi_C|\le2e^{\kappa_Cz}\kappa_PAz^{\mu_-+3}e^{-1/2z}`$; $`A=\sup|\tilde a|\le|\tilde S|e^{\int_0^zg}`$. With the
 sups of `j1_close_M3_seg_0.00855.json` ($`\int_0^{u_*}g=1.5418`$, A ≤ 4.673):
 |ψ_P| ≤ 5.7×10⁻³², |ψ_C| ≤ 2.1×10⁻³⁵ per unit label. Then $`\|\tilde\ell_\nu\|_1\le\|\tilde\ell_0\|_1(1+\|\tilde R\|)+\|\rho_P\|_1|\psi_P|+\|\rho_C\|_1|\psi_C|`$:
@@ -185,10 +187,10 @@
 | | L | ln n₀ |
 |---|---|---|
 | b7_M3.py (row sum, flow only) | 6.55×10⁻⁶ | 102.488 |
-| exact σ (balls), tail, slow start | 6.55×10⁻⁶ | 101.541 |
+| exact σ (balls), tail, slow start | 6.55×10⁻⁶ (flow only; with the tail 6.91×10⁻⁶: 101.595) | 101.541 |
 | the same with §5's ℓ̃ (tail included) | 4.49×10⁻⁶ | **101.163** |
 
-Krawczyk's threshold (100.7, 100.9 with the tail) falls with L; `b7` is not rerun at the new L (χ's solve takes 6 min).
+Krawczyk's threshold falls with L: 100.59 → 100.18 (RV3 scan with the new ℓ̃ and the tail), 100.7 → 100.35 (B7's row-sum test); B3_hyps_review.md §7.
 
 ## 7. Controls, found, not done
 
```

```diff
--- /home/sprite/whypsrev/proof/B3_chain.md	2026-12-26 15:02:31.264105651 +0000
+++ proposed/B3_chain.md	2026-12-26 15:19:07.588101076 +0000
@@ -26,7 +26,7 @@
 
 **Theorem B(3)** (*conditional*). For n ≥ n₀ exactly one p_n in X(3) = Theorem A(3)'s tilted box (10⁻¹⁰ outer, 4×10⁻¹⁶
 inner) solves the outer selection condition at D = n + 2 with three harmonics, and |p_n − p\*|_∞ ≤ C₇/n. At u\* =
-0.00855 on this chain ln n₀ = 102.5, ln C₇ = 77.7 (77.55 without the flow's tail); on the J1 chain (last path target
+0.00855 on this chain ln n₀ = 101.2, ln C₇ = 77.3 (the degree test with the exact constant σ, the tail and ℓ̃ with the rest of B3_hyps.md 5; B7's row-sum test gives 102.15 and 77.17); on the J1 chain (last path target
 0.0058) 128.4, 103.6. Existence and the bound use real p; uniqueness uses κ ≤ 1.0001 (measured 1.0000073); the degree
 step alone gives existence.
 
@@ -35,13 +35,13 @@
 | H1 | Braaksma's theorem | **nobody**: cited, named | – |
 | H2 | Theorem A(3) with its covering of lemma 6b₁(3) and lemma 6a(3) | A_M.md 6.2, A_lemmas_M.md 6 to 7, *certified* | 2 reviews |
 | H3 | lemma S(3) and its tube over the real box and the polydisc | J1_tube_box.md, B7_M3_complex.md 1, *certified* | 1 program, point runs |
-| H4 | B8(3), (H8)(ii), LC(3); A2 (factor 10⁶ for η) and A4 (δ of M = 1) | B3_scope 15, 16, *certified*; A2, A4 **nobody** (15.4) | 2 programs; LC: no closure |
+| H4 | B8(3), (H8)(ii), LC(3); A2 (factor 1.04 for η, room 10⁶) and A4 (δ(ln n) ≤ δ_ref from 66) | B3_scope 15, 16, *certified*; A2, A4 B3_hyps.md 4, *certified* at five n, monotone beyond argued | 2 programs; LC: no closure |
 | H5 | the J-arc | J_arc.md, *certified* | 2 readers (F950); five helper routines not read line by line |
 | H6 | H2 on the chain (J1(3)); lemma L(3) with its tail | J1_h2_M3_cert.md, J1_flow_M3.md, *certified*; the tail by hand | 2 programs each |
-| H7 | (M) at M = 3; (S1)'s n₁ and (N) | J1_close_M3.md 1 d, by hand; **no program** for the last two | 1 |
-| H8 | Lemma P(3), Ẽ, ℓ̃ | B7_M3.md 4, *certified*; ℓ̃'s rest has **no derivation of its own** | review repeats χ, C_E, ℓ̃₀ |
-| H9 | antisymmetry A1 of k and A2 of L(Ψ_out), real p | **nobody** (A1: flow part to 10⁻¹⁴, its tail not) | – |
-| H10 | the degree step with the exact constant σ | B7_M3_review.md 1 (iii′) | **one reader** |
+| H7 | (M) at M = 3; (S1)'s n₁ and (N) | J1_close_M3.md 1 d; B3_hyps.md 3: (S1) *certified*, (N) *proved* by hand given LC(3)'s uniqueness at every n (argued above e²⁰) | 3 (author, review, B3_hyps_review.md) |
+| H8 | Lemma P(3), Ẽ, ℓ̃ | B7_M3.md 4, *certified*; ℓ̃'s rest: B3_hyps.md 5, *certified* (4.49×10⁻⁶ with the tail) | review repeats χ, C_E, ℓ̃₀; ψ_P, ψ_C bounds twice |
+| H9 | antisymmetry A1 of k and A2 of L(Ψ_out), real p | B3_hyps.md 1, *proved* (given H1 and B3_scope 17.6) | 2 (author, B3_hyps_review.md) |
+| H10 | the degree step with the exact constant σ | B3_hyps.md 2, *proved*, σ_min ≥ 0.8119 in balls (two programs) | 3 |
 | H11 | κ over the polydisc | B7_M3_complex.md, *certified* | float64 points |
 
 ## 2. The links (ids of `b3_chain.sh`; each is one or more rows of the map)
@@ -70,7 +70,7 @@
 **The test that sets 102.5 does not hold as coded.** `b7_M3.py` takes ρ_R = 0.7586 from the flow from z_s = 5.04×10⁻⁴
 without its tail (‖R̃‖ 0.578, with it 0.737); with the tail the row-sum test fails (ρ₊ = 1.049), and a flow from z₁ =
 10⁻⁴ gives ρ₊ = 0.867 and ln n₀ = 103.15 (B7_M3_review.md 3). The exact constant σ (H10, one reader) gives 101.65; here,
-with b7_M3's ℓ̃, 101.55. So **102.5 stands only with H10**, with 0.85 to spare. Krawczyk alone: 100.7. H2's chain at pad
+with b7_M3's ℓ̃, 101.55. So **102.5 stood only with H10**; H10 is proved (B3_hyps.md 2), and with the ℓ̃ of B3_hyps.md 5 (tail included, 4.49×10⁻⁶) the degree test gives ln n₀ = 101.2 (RV3 scan 101.18, continuous value 101.165), Krawczyk alone 100.2. H2's chain at pad
 10⁻¹² has stage need/pad 0.873 at ln n = 100 (∝ e^{−ln n}: 99.9); region (M) puts the last path at 0.988 of D's edge.
 
 ## 4. Mismatches in today's records (`b3_chain_check.py check`, rules R1 to R10; today's map is `b3_chain_map.csv`)
@@ -97,7 +97,7 @@
 | −ln m_∂ | 24.70 | A(3)'s outer box 10⁻¹⁰ over ‖Y₀‖₁ = 5.32; ln N_ℓ = −11.94 offsets it | box 2.7×10⁻⁵ | M = 1's h lever (10⁻⁹ → 10⁻⁸ gains 2.30), but A(3) at 10⁻⁹ fails in its inner rows |
 
 M = 3 against M = 1 (chain C, ln n₀ 64.8): 1/(2u\*) +20.0, ln x_F +11.6, −ln m_∂ +0.3. **The link that stops ln n₀ from
-falling below 102.5 is B7's degree step** (H10); behind it Krawczyk (100.7) and H2's chain (99.9). None of the three
+falling below 101.2 is B7's degree step** (H10); behind it Krawczyk (100.2) and H2's chain, whose records start at ln n = 100 (need/pad 0.873: 99.9). None of the three
 needs chains B to E7's work.
 
 ## 6. Run it, and the controls
```
