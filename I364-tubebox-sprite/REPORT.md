# Report: lemma S's tube over a box at M = 3 (#364), sprite run

Start 2026-12-23 14:17 UTC (`start.txt`), end 14:57 UTC (40 minutes of the 6 hours).

## Verdict

- **The missing bound is proved.** Over the real box x ± b (all four parameters) lemma S at M = 3 (r_p = 0.110, k = 12) holds with
  the tube ρ_box = 1.96036×10⁶ at b = 10⁻⁹ (K = 2; K = 3: 1.96013×10⁶) and 1.96000×10⁸ at 10⁻⁷ (K = 3), against 2.2×10¹⁹ and
  2.2×10²¹ from `lemma6_sector_M.py --box`. The target was about 2×10⁶ and 2×10⁸. It is within 1.2×10⁻⁴ (10⁻⁹) and 1×10⁻⁴ (10⁻⁷)
  of the largest of 24 sampled lemma S runs, and the tube closes the box up to 10⁻⁶ (1.962×10⁹, 1.001 × the sampled largest).
  Form: ρ(p) ≤ 339.11 + R1 b + R2 b² + 1.57×10¹⁸ b³ + 5.3×10²⁹ b⁴ with R1 = 1.9598×10¹⁵ (largest corner; Σᵢ|∂ρ/∂xᵢ| = 2.726×10¹⁵),
  R2 = 9.288×10¹⁶ (degree-2 Taylor coefficient sum), ρ = 4F/(1 − lip₀). *Certified* (computer-assisted).
- **Forecast for R1 was about 1.5×10¹⁵ (the task) and 3×10¹⁵ (mine, range 1.5 to 8).** Got 1.96×10¹⁵ and 2.73×10¹⁵.
- **Contraction over the box: 0.9935655 at 10⁻⁹, 0.9935661 at 10⁻⁷, 0.993572 at 10⁻⁶** (centre 0.9935655), at the proved ρ. F + lip ρ < ρ.
- **The flow closes with the proved tube**, u\* = 0.00855, z₁ = 5.042898757493765×10⁻⁴: ‖(I + R̃)⁻¹‖ ≤ 1.112180 and Σ ≤ 1.576530 at
  b = 10⁻⁹ (`--tubefac=5781`, bars 1.2 and 1.6), 1.112328 and 1.576645 at 10⁻⁷ (`--tubefac=578000`). Pass.
- **Part 1.** Order N (N − 1 for the c rows) carries F: 98 % of the first three orders, at the centre and for the b-derivative. The
  centre is small because |c_N| = 4.5×10⁶⁰ against |∂c_N/∂B₃| = |∂c_N/∂C₃| = 1.51×10⁷³ (ρ(centre) is the linear part at 1.7×10⁻¹³ from
  the zero). Of the plain ball's 2.2×10¹⁹ at 10⁻⁹, 1.96×10⁶ is real and the rest (a factor 1.1×10¹³) is wrapping, built in the series
  recursion: the plain radius of d_j(+3) over b Σ|∂d_j| is 16, 3.8×10³, 2.8×10⁷, 1.4×10¹⁰, 1.7×10¹², 5.7×10¹² at j = 5, 10, 20, 30, 40, 43,
  and 0.8×10¹³ to 2.5×10¹³ at the residual's first order.
- **Controls:** the tube bounds lemma S's own ρ at 24 points of each box (all 16 corners); `--mutate=jet`, `half`, `series` exit 1 at M = 3;
  jet and half exit 1 at M = 1; at M = 1, box 2×10⁻⁶ the tube is 1.97×10⁻¹² of the constants of `b5_path_review_lemmaS.json`.

## Branch `wip/i364-tubebox` (from e14ce2129)

```
139edb4a proof: J1_tube_box, the tube over a box and the label flow with it
089bcb2c lemma6_tube_box: Taylor models for lemma S's tube over a parameter box
```
Patches `~/out364u/patches/`. Raw: worktree `~/rawwt364u` branch `wip/i364-tubebox-raw` (commit f4cdffc, folder `I364-tubebox-sprite/`),
patch `~/out364u/raw_patches/`. The raw records of the tube runs were made at three earlier commits of the script; the last commit only removed
unused imports and helpers, and I reran `tube --mutate=half`, M = 1, `orders`, `check` and `tube --npts=20` after it (exit 1, 0, 0, 0, 0).
The history was squashed to two commits (titles 71 and 67 characters).

## Commands (from `solver/proof/`, `nice -n 10`, `ulimit -v 4500000`), exit code, decisive line

| command | exit | decisive line |
|---|---|---|
| `lemma6_tube_box.py tube --M=3 --box=1e-9 --K=2 --npts=24` | 0 | ρ_box 1.96036×10⁶, largest sampled 1.96013×10⁶, all below |
| same, `--box=1e-8 --K=2` / `--box=1e-7 --K=3` / `--box=1e-6 --K=3` | 0 | 1.98277×10⁷ / 1.96000×10⁸ / 1.96241×10⁹; ratios to sampled 1.0, 1.0, 1.001 |
| `tubes --M=3 --K=3 --boxes=1e-12,…,1e-6` | 0 | table of the note, contraction ≤ 0.993572 |
| `tube --M=3 --box=1e-9 --corners=0` | 0 | ρ_box 2.72677×10⁶ (sum of absolute derivatives) |
| `check --M=3 --box=1e-9 --K=2 --npts=6` / `--box=1e-7 --K=3 --npts=4` | 0 / 0 | 10164 of 10164 / 6776 of 6776 coefficients inside |
| `check --M=3 --box=1e-9 --mutate=jet --npts=2` | 1 | 1002 of 3388 inside, excess 1.4×10⁴¹ |
| `tube --M=3 --box=1e-9 --mutate=jet` / `half` / `series` | 1 / 1 / 1 | ρ_box/sampled 0.637 / 0.500 / lower orders False |
| `tube --M=3 --box=1e-7 --K=3 --mutate=jet` / `half` | 1 / 1 | below the sampled ρ |
| `tube --M=1 --box=2e-6 --K=3 --vs=b5_path_review_lemmaS.json` | 0 | ρ_box 2.4235×10⁷; every component 1.97×10⁻¹² of the stored constant; lip 0.9714 against 0.9719 |
| same with `--mutate=jet` / `--mutate=half` | 1 / 1 | ratio to sampled 0.517 / 0.500 |
| `orders --M=3 --box=1e-9` | 0 | the table of §1 |
| `j1_labelflow_M3_rev.py flow --M=3 --ustar=0.00855 --z1=5.042898757493765e-4 --box=1e-9 --tubefac=5781 --piece_far=0.01 --U_far=1900 --compare=…` | 0 | 1.112180, Σ 1.576530, radius 7.9×10⁻⁷, 673 s |
| same, `--box=1e-7 --tubefac=578000` | 0 | 1.112328, Σ 1.576645, radius 7.9×10⁻⁵, 674 s |
| `wrap_prose.py --since e14ce2129`, `check_links.py`, `make_doc_index.py check`, `check_csv_makers.py`, `solver/proof/check_la_sites.py` (and its `--selftest`) | 0 each | 0 gained; 0 broken; pass; pass; 0 left |
| `proof_status_lint.py` | **1** | the same one line at the base e14ce2129 (`proof/B1_ustar.md:18`); none from my files |

`make_doc_index.py write` changed SOFTWARE.md (the count of `solver/proof/`, 198 to 199), and is in the second commit.
The old quarter-hour forecast for the flows was right (11 min each, two at a time).

## Not done

- Only u\* = 0.00855 was run over the box; `j1_labelflow_M3.py close` (ρ of J1_flow_M3 6) was not rerun with this tube.
- Real boxes only (the first-degree maximum over corners needs real δ); no complex box. Above b = 10⁻⁶ not run (lemma S's plain box run has
  lip 1.04 at 10⁻⁵ with its huge ρ; with the proved ρ it may close, not tried).
- The tube has no second implementation. Independent of it: lemma S's own plain point runs (the comparison) and `check`. Shared:
  `fixed_point_M.lipschitz_M`, `intbound`, the centre's weights and kmins; the box Lipschitz matrix uses the plain ball series.
- The identity "residual coefficients below N vanish as polynomials in x" is assumed as lemma S assumes it (checked per Taylor coefficient to 10⁻⁶⁰ at degrees ≤ K).
- Part 4's table is read from the notes, nothing was run for it.

## Anything wrong in the notes

- `proof_status_lint.py` exits 1 on `proof/B1_ustar.md:18` at the base commit already; I did not edit that note.
- `J1_flow_M3.md` §6 says its box runs read the centre's tube (ρ = 339), conditional; the review's factor 10⁵ (10⁻⁹) and 10⁷ (10⁻⁷) was 17 and 17 times
  the proved 5781 and 578000. Nothing false, now superseded by `J1_tube_box.md` (I edited neither).
- `cmd_rho` of `j1_labelflow_M3_rev.py` runs lemma S at points with lemma S's own optimal N. At M = 3 that is always 44, at M = 1 box 2×10⁻⁶ it can differ from the
  centre's 31, which gives a ρ for another polynomial (I saw 2.53×10⁷ against 2.42×10⁷ for the same N). `lemma6_tube_box.py` runs points at the centre's N.
- The task text gives R1 ≈ 1.5×10¹⁵; the sampled maximum is 1.96×10¹⁵ and the review's "1.4 to 2.0×10¹⁵ b" is that range.

## Proposed findings row (369 characters)

Lemma S's tube over the real box x ± b at M = 3 (r_p = 0.110, k = 12): ρ(p) ≤ 339.1 + 1.960×10¹⁵ b + 9.29×10¹⁶ b² + … = 1.960×10⁶ at b = 10⁻⁹ and 1.960×10⁸ at 10⁻⁷ (lemma S's plain box run: 2.2×10¹⁹), contraction 0.99357. The label flow over the box with it, u\* = 0.00855: ‖(I+R̃)⁻¹‖ ≤ 1.11218, Σ ≤ 1.5765. *Certified* (computer-assisted, Taylor models), given lemma S.

## Proposed issue comment

Lemma S's tube over a box at M = 3 is proved (`proof/J1_tube_box.md`, branch `wip/i364-tubebox`, raw `I364-tubebox-sprite/`). The series and residual are Taylor models in the box variables, so the cancellation below order N survives: ρ(p) ≤ 339.1 + 1.960×10¹⁵ b + 9.29×10¹⁶ b² + … over x ± b, which is 1.960×10⁶ at b = 10⁻⁹ and 1.960×10⁸ at 10⁻⁷ (lemma S's plain box run: 2.2×10¹⁹, 2.2×10²¹; the sampled maximum is within 10⁻⁴ of the bound). The factor 10¹³ is wrapping in the series recursion (1.1×10¹³ at b = 10⁻⁹); the real part is the first derivative of the order-N residual coefficient, 5780 × ρ(centre). Contraction 0.99357 over the box. The label flow with the proved tube (`--tubefac` 5781 and 578000) at u\* = 0.00855: ‖(I+R̃)⁻¹‖ ≤ 1.112180 and Σ ≤ 1.576530 at ±10⁻⁹, 1.112328 and 1.576645 at ±10⁻⁷. Controls: `--mutate=jet|half|series` exit 1; M = 1 box 2×10⁻⁶ is 2×10⁻¹² of the stored constants. Not done: ρ of J1 with this tube, complex boxes, a second implementation of the tube. Part 4's table of what Theorem B(3) still needs is in the note.
