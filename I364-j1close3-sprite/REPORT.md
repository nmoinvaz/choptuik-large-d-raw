# Second round: (H8)(i) at the start of the ray (start 2026-12-23 20:30 UTC, end 20:55 UTC)

**Verdict: the step holds; (H8)(i) on the sector is no longer a hypothesis, and one further hypothesis the first round missed, (M), is proved for M = 3 by hand.** Commits
`3b9a3c7e`, `d2d02d20`, `89257bc4` on `wip/i364-j1close3` (note 119 lines).

1. **Start on the arc (the user's items 1, 2).** B5_inner 4 uses (H8)(i) on 𝒲⁺ in exactly two places: the step "B is relatively open, since W is continuous" and item (e) of the fixed-edge
   proof. Lemma C′ replaces both: Y⁺ is defined on 𝒲 by the flow along rays from the arc; it is holomorphic by D = ∂_θH − i z f, ∂_r D = e^{iθ}f_Y D, D = 0 on the arc; a sup over the ℓ-sublevel
   sets 𝒲_τ (closed under B5's backward moves, Lemma 4.4) with the strict improvement θ = 1 − 1.2×10⁻⁵ gives τ̂ = max ℓ. No monodromy. Only Y⁺ on the arc and its neighbourhood is used (B8(3) arc mode).
2. **Inputs at M = 3, ln n = 70 to 100 (item 3).** (H8)(ii) from B8(3) with LC(3)'s d₀ = 2.43×10⁷: certified δ_Φ = 202.7 at 65 (fails), 198.8 at 66, 189.2 at 70, 185.7 at 73, 182.1 at 82, 181.4 at 100;
   δ_C = 3.727, δ_ϑ = 7.455, δ_P < 10⁻⁸: all at or below (1, 200, 10, 20) from ln n = 66. Inherited and named: A2 (the factor 10⁶ for η) and A4 (δ borrowed from M = 1). |C − 1|₁ + radius ≤ 0.071 on the
   757 cells of each sector Z, ≤ 0.093 on the regions R_i; lemma S(3) with its tube: every cell in D (`start`, `region`). B5(1)(3)'s super-solution exists at Z = 0.0020935, 0.0020, 0.0024, 0.0026, 0.0027
   (θ = 1 − 1.2×10⁻⁵ to 1 − 1.4×10⁻⁶).
3. **Program checks (item 4).** `j1_close_M3.py start` (exit 0): θ < 1, 2x_max ≤ XBALL, field finite, |C − 1| < ½, δ against B8(3)'s. `--mutate=delta` (δ_Φ raised to 10¹⁴, where the start value passes 1.1×10¹³): 1;
   `--mutate=xball` (XBALL = 10⁵): 1. `peak --mutate=factor1` (the continuation ball x instead of 2x, the step no longer strict): 1. `region` (exit 0 at ln n = 73, 82, 89, 100): `--mutate=ball`: 1.
4. **Item 5: yes, a second use of (H8)(i).** The chain reads Y⁺(t_i) on γ′(t_i) and bridges on the real axis from it, so Y⁺ must be one function on R_i = {s₀ ≤ |z| ≤ t_i e^{−c_iθ}}. At M = 1 this is B1_ustar_M
   (H2 there is one bridge with no targets). At M = 3 H2 itself needs (M) for stage i − 1, which would be circular; it is not, by induction over i with B1_ustar_M's continuity in n and maximum principle
   per stage (each stage's boundary values come from B5, Lemma C and stage i − 1). The by-hand steps are M-generic; (N) and (S1) carry (S1 qualitative, n₁ not computed). `region` gives the margins:
   boundary/half ball ≤ e^−17.7 (real, pad 10⁻¹⁰, ln n = 73), e^−22.3 (pad 10⁻¹², ln n ≥ 82), arc ≤ e^−54, γ′ ≤ e^−50. **Not covered:** complex p; (S1)'s n₁ and (N) are not computed at M = 3; the hand
   steps (Lemma C′, (M)) have no second reader, and B1_ustar_M's review is at M = 1.
5. Anything else after z₀: γ′ is one-dimensional (Lemma C, start only); the real segment is one-dimensional (the real-axis flow from the arc). Nothing else uses (H8)(i).

**Corrections to the first round.** The verdict and the lemma's list now read: B8(3)'s arc mode (not (H8)(i), (ii) of B8); the first round listed (H8)(i) as "from B8(3)" for the ray start, which B8(3) does not
give (arc mode only reaches |z| = n^−0.4; full mode needs ln n ≥ 180). Findings row (replaces the one below, ≤ 400 characters):

J1(3), #364: for real p in the ±1e-9 box, u* ≤ 0.00855 and n ≥ e^73 a jump of the outer solutions with vanishing label at u* is zero (ρ = 0.945 at 73, 0.151 at 82). *Certified* (computer-assisted), conditional on lemma S(3) with its tube, B8(3)'s arc mode (δ ok from ln n = 66; not (H8)(i) on the sector), Braaksma; (M), (N), (S1) by hand, no second reader. proof/J1_close_M3.md.

Commands (exit codes; logs in `raw/.../r2/`): `b8m3_h8.py 65,66,70,73,82,100 --box=uniq --d0=2.43e7` 1 at 65 only (NOT PROVED printed; 65 is below δ); `start --h8=j1_close_M3_h8.json` 0; `start --mutate=delta` 1;
`start --mutate=xball` 1; `peak --mutate=factor1` 1; `peak --targets=0.0030` 0; `region` at (73, 1e-10), (82, 1e-12), (89, 1e-12), (100, 1e-12), (82, 5e-8) 0 each; `region --mutate=ball` 1; the first-round lints rerun 0 each.

---

# REPORT: Lemma J1 at three harmonics as one closed statement (#364), task t5 / j1close3

Start 2026-12-23 17:40 UTC, end 2026-12-23 19:55 UTC (cap 7 h not reached). Branch `wip/i364-j1close3` in `~/w364x`, patches in `~/out364x/patches/`
(`git format-patch 2afa13e05..HEAD`). Raw output: `~/raw364x/I364-j1close3-sprite/` (README inside; make it `I364-j1close3-sprite/` in the raw-data repository).

## Verdict

- **Lemma J1(3) closes in ball arithmetic** at u\* = 0.0045, 0.0072, 0.00855 (U₀u\* = 0.9993) and ln n = 82, 89, 100 with H2's chain at pad 10⁻¹² (4, 4, 2 path targets).
  ρ = ‖(I+R̃)⁻¹‖(Σd + (1+d)e^G I) at u\* = 0.00855: **0.151, 0.039, 0.0050** (old form r_tot 0.859, 0.768, 0.741; Groenwall 3.74). All nine rows < 1.
- **Smallest ln n at which every hypothesis holds: 73** (u\* = 0.00855, pad 10⁻¹⁰, ρ = 0.945); 72 for u\* ≤ 0.0072 (pad 10⁻⁹, ρ = 0.847); 70 for u\* = 0.0045 (pad 10⁻⁸, ρ = 0.718).
  **Limits: H5's ε-part G₁ ∝ n^−0.2** (0.084 at 73, 0.10 at 72) **together with H2's pad**: H2 needs pad ≥ 10⁻⁸ at 70, 10⁻⁹ at 72, 10⁻¹⁰ at 73, 10⁻¹² only at 78 (it fails at 76), and a larger pad
  costs G₅ = 2(pad/r)G\_L. At 68 no chain closes with the 15 targets run. (J-arc record for the scan: the L₀ = 20 one, unscaled: d = 1.1×10⁻².)
- **Part 1 (a) to (f): proved by hand for every odd M, nothing breaks**, constants as functions of M: N = 3M + 4 (Π), NO = M + 1, NE = M + 2 (counts). One real gap closed in the program, not in the
  argument: the bootstrap inequality of (a) was not checked anywhere (`j1_close_M3.py peak` checks it: 2·peak ≤ 5.6×10⁷ against X = 10¹⁴).
- **H1: the slow data are not the limit.** d = 1.3×10⁻⁴ at 82 (all of it the zero start's slow components at z\_s = 5×10⁻⁴, J1_flow_M3_review 4); the J-arc rerun at L₀ = 82
  (θ = 0.01456, ‖Λ⁻¹‖ = 5.69×10⁻¹⁵) gives d\_H1 = 1.8×10⁻¹³. With the old L₀ = 20 record unscaled d = 1.1×10⁻² and ρ is 0.176 (0.00855, ln n 82): H1 does not limit either way.
- **Status of the result: *certified* (computer-assisted), conditional** on lemma S(3) with its tube over the box (J1_tube_box), (H8)(i), (ii) of B8(3) with LC(3), the J-arc record (the program
  labels it *numerical evidence*, B3_scope 17.5), Braaksma's theorem. One implementation of the closing; H2 awaits `wip/i364-h2second`.
- **Controls:** pad ×10⁶ 1, G₁ ×100 1, Groenwall e^G in place of the flow 1, d ×10⁶ 1. **d ×10³ exits 0** with the L₀ = 82 record (d = 1.3×10⁻¹ → ρ = 0.46); it exits 1 with the L₀ = 20 record.
  The task asked for exit 1: it cannot at L₀ = 82, because the slow data are 10⁻⁴. **M = 1:** the same `closing` on the stored records gives 0.0664 (stored 0.0663); from the ball flow and real cells 0.0824.

## Commits (`git log 2afa13e05..HEAD`; round two adds `3b9a3c7e`, `d2d02d20`, `89257bc4`)

```
e7466225 proof: J1_close_M3, Lemma J1(3) at three harmonics (#364)             proof/J1_close_M3.md (110 lines), SOFTWARE.md index
a78539f7 j1_close_M3: records of the closing, the M = 1 control, the scan       solver/proof/j1_close_M3_*.json, b8m3_lcj_arc_M3_L82.json
812e2fd5 j1_close_M3.py: close Lemma J1(3) from records, with controls          solver/proof/j1_close_M3.py, check_la_sites.py (exempts patch_peak's exec)
```
(The hashes change when t5 rebases.) Only `check_la_sites.py`, `SOFTWARE.md` (generated) and new files are touched; `notes/README.md` was regenerated unchanged.

## Commands, exit codes, decisive lines (full log: `final_checks.log`, rerun at the end; `raw/.../drivers/`)

| command | exit | decisive line |
|---|---|---|
| `b5_system.py --M=3` (1 f) | 0 | \|f_ε − f₀\|\|z\|²/ε = 127.702 at ε = 10⁻³⁰ and 10⁻⁴⁰, rel. 4.5×10⁻²⁹ |
| `b5_system.py --M=3 --mutate=t5` / `cvt` | 0 / 0 | 6.5×10²⁸ / 10²⁷, "caught" (that script's convention for a caught mutation is exit 0) |
| `j1_close_M3.py counts --M=3` / `--M=1` | 0 / 0 | NO 4, NE 5, NY 13; counts 4, 4, 4, 5, 5 (M = 1: 2, 2, 2, 3, 3) |
| `j1_close_M3.py pi --M=3` / `--M=1` | 0 / 0 | ‖X − I‖ = e^{Nεσ} − 1 = 0.0130848673598 (N = 13), 0.00702455726685 (N = 7) |
| `pi --M=3 --mutate=c7` | 1 | bound with c = 7: 0.00702 < 0.01308 |
| `j1_labelflow_M3_rev.py flow --M=3 --ustar=0.0045/0.0072/0.00855 --box=1e-9 --tubefac=5781` | 0 ×3 | ‖(I+R̃)⁻¹‖ 1.056036, 1.091288, 1.112180; Σ 1.264607, 1.466907, 1.576530 (J1_tube_box's 1.112180, 1.576530 reproduced); 621 to 675 s |
| `j1_labelflow_M3_rev.py flow --M=1 --ustar=0.00919681 --z1=0.0005` | 0 | ‖R̃‖ = 0.058970 (record 0.058965), 203 s |
| `j1_h2_path_M3.py path --M=3` (15 targets, 3 processes) | 0 | all rows ok; 60 to 100 s a target |
| `j1_close_M3.py h2 --path=...` and `--orig` | 0 / 0 | chains 4, 4, 2 targets (pad 10⁻¹²), 3, 2, 2 (5×10⁻⁸): identical with and without the counts of M |
| `j1_close_M3.py peak` (10 targets) / `--mutate=xball` | 0 / 1 | peak = value at the target, ≤ 2.78×10⁷; mutation caught |
| `j1_close_M3.py seg` / `flows` / `inputs` | 0 | gF 62.72, gP 98.50, gC 161.67, κ 3.265, 7.446, G\_max 57.3; ε_L 0.100534; ‖C‖₁, \|C\|, \|C⁻¹\| ≤ 1 + 4.2×10⁻¹⁴ |
| `b8m3_lc.py lip 82 --M=3 --box=uniq --outer=arc`; `b8m3_lcj.py --M=3 --outer=arc --L0=82` | 0 / 0 | θ_LC = 0.0476, d₀ = 2.384×10⁷; θ_J = 0.01456, ‖Λ⁻¹‖ = 5.69×10⁻¹⁵ |
| `close` (pad 1e-12) | 0 | every hypothesis holds in every row; ρ 0.055 to 0.0019 (0.0045), 0.108 to 0.0036, 0.151 to 0.0050 |
| `close` (pad 5e-8) | 1 | u\* ≥ 0.0072: ρ 1.2 to 2.0 (G₅ = 0.13 to 0.15): "never closes" of J1_flow_M3 confirmed |
| `close --mutate=pad` / `eps` / `groen` / `slow6` | 1 / 1 / 1 / 1 | caught |
| `close --mutate=slow` (×10³) | 0 | NOT caught (ρ = 0.458); with `--jarc=b8m3_lcj_arc_M3_L20.json` exit 1 |
| `control --M=1` / `--mutate=eps` | 0 / 1 | r_tot 0.06644 (stored 0.0663); Groenwall 0.4173 (j1_close.py 0.4135) |
| `scanL0` / shell drivers at ln n = 78, 76, 74, 73, 72, 70, 68; `scan` | 0 | smallest ln n 73 (table in the note §4) |
| `check_numbers.py --selftest` | 0 | 0 items differ from the natural run at 100 digits |
| `wrap_prose.py --since`, `proof_status_lint.py`, `check_links.py`, `make_doc_index.py check`, `check_la_sites.py`, `check_csv_makers.py` | 0 each | 0 gained lines; 0 listed; 1774 links 0 broken; pass; 0 left; 303 CSVs, none added |

## What is not done

- A second implementation of `close` and of the real-segment cells (`seg`); the review's flow is independent, the cells are the author's (`b5_bounds`).
- ln n between the scan rows (resolved to one unit at 72/73) and below 73: it needs more path targets or a finer pad grid (at 72 and u\* = 0.00855 ρ = 1.195 with the best pad that closes H2, so a finer pad grid does not help there).
- The Schwarz estimate for the secant (§1 e) is mine and has no second reader; its ratio pad/r is at most 10⁻⁶ at the 82 rows and 10⁻² at the scan's pad 10⁻⁸.
- (H8)(ii) at n = e^73 to e^82 is B8(3)'s (δ = (1, 200, 10, 20) is an input); LC(3) arc closes from e^14.3 (B3_scope 16) and at 82 (d₀ = 2.384×10⁷).
- The scan uses the 15 targets 0.0030 to 0.0062 at path width 0.02 only; the J-arc claim at M = 3 is the program's own *numerical evidence* label.

## Wrong or stale in the notes and scripts (reported, not fixed)

1. `j1_h2_path_M3.py` docstring line 76 says "the run checks max x against [XBALL]"; no line does. Its `x_max` is the value at the target, not the peak (now checked, peak = value at the target at all 10 targets).
2. `j1_h2_path_M3.bridge`: ε-part counts 2 and 3 are M = 1's NO and NE (M = 3: 4 and 5); t₀^−δ dropped; dz³ for (z³ − t₀³)/3 (1 % low). `bridge_M` fixes these; the chains do not change (terms ≤ 10⁻¹⁵ of the label).
3. `j1_flow_M3.py`: G₁ and G₂ use 2 for NO = 4 (G₁ undercounted 2×); `slow_data` uses Nh = 2 for the ℓ¹ against sup count (4 at M = 3); L_J uses 10 for NY (18). Its ×5.77 is M = 1's ratio; the ball ratio of G\_max is 2.75.
4. J1_flow_M3 §6 Part 2: ρ(82) = 0.039 (0.169 with ×5.77) at u\* = 0.00855; mine is 0.151 with the counts of M = 4 and the ε_L-inflated flow (‖(I+R̃)⁻¹‖ 1.237, Σ 1.728, against 1.112, 1.576).
5. J1_h2_M3_cert §5 lists Lemma Π as used at M = 3: only the author's flow (`j1_labelflow_M3.py`) uses it; the H2 chains and the review's flow do not.
6. `b5_system.py` exits 0 on a caught mutation; the other scripts of the task exit 1.
7. J1_flow_M3 §2: "5×10⁻⁸ never closes" holds; at pad 10⁻⁹ the note's G₅ = 0.011 (0.064) is replaced by Schwarz's 2(pad/r)G\_L = 3×10⁻³ at r = 10⁻⁶.

## Proposed findings row of round one (superseded by the one at the top)

J1(3), #364: for real p in the ±1e-9 box, u* ≤ 0.00855 and n ≥ e^73, a jump Ψ of the outer solutions with vanishing label at u* is zero (ρ = 0.945 at 73, 0.151 at 82; limited by G₁ ∝ n^−0.2 and H2's pad). *Certified* (computer-assisted), conditional on lemma S(3) with its tube, (H8) of B8(3), the J-arc record and Braaksma's theorem; one implementation of the closing. proof/J1_close_M3.md.

## Proposed issue comment (#364)

Lemma J1(3) closes in balls (`proof/J1_close_M3.md`, `solver/proof/j1_close_M3.py`): ρ = 0.151, 0.039, 0.0050 at u\* = 0.00855, ln n = 82, 89, 100 (all nine rows at u\* = 0.0045, 0.0072, 0.00855 < 1), and the smallest ln n at which every hypothesis holds is 73 (limited by H5's ε-part G₁ ∝ n^−0.2 together with H2's pad). Part 1's hand steps (F″'s bootstrap, Lemma Π with N = 3M + 4 = 13, the NO × NO label bound, B5(1)(3) on the ray, the secant by Schwarz, Lemma 2's limit at M = 3) hold for every odd M; the bootstrap inequality 2x < X was not checked anywhere and now is (`peak`). Three counts written for M = 1 stood at M = 3 in `j1_h2_path_M3.py` and `j1_flow_M3.py`; none moves a verdict. The slow data are 10⁻⁴ at ln n = 82 (the zero start's slow components) and the J-arc rerun at L₀ = 82 gives 2×10⁻¹³; the control "d ×10³" does not exit 1 for that reason (×10⁶ does; with the L₀ = 20 record ×10³ does). Status: *certified*, conditional on lemma S(3) with its tube, (H8) of B8(3), the J-arc record, Braaksma. One implementation of the closing; H2's blind second implementation is pending. Raw: `I364-j1close3-sprite/`.
