# Report: independent review of Lemma LC(3) (#364), branch wip/i364-lc3rev

Start 2026-12-23 02:21 UTC, end 03:21 UTC (`date -u`).

## Verdict

**Lemma LC(3) holds, with gaps.** Code that shares only python-flint, the reduced system (B8_constants 1.2) and the box of
A(3)'s zero reproduces section 16's exponents, N_L, r₄ and c₅. The true |d|₁ n⁵ is 7.464×10⁵, 32.5 times below d₀ =
2.428×10⁷, at ln n = 15, 20 and 45. I did not build a closure of my own. Gaps:

1. **G1** "every n ≥ e¹⁵": monotonicity of the secants is argued only. I ran the certified contraction at nine more ln n
   (16, 17.5, 22.5, 25, 30, 45, 65.4, 100, 1000): all certified, θ ≤ 0.471, non-increasing. Still not a proof.
2. **G2** double sector and σ-symmetry at M = 3: not computed (σ holds in my series).
3. **G3** (H8)(ii) with this d₀ first proves at ln n = 65.7 (δ_Φ 200.275 at 65.6, 199.901 at 65.7), not 65.4.
4. **G4** no second closure. β̂ on L is the tightest band: the true remainder is 0.705 to 0.735 of its bound (real axis only).

## Branch commits (`git log ff71ee1f..HEAD`; patches in `~/out364m/patches/`)

```
1d550dde proof: LC3_review.md, an independent review of Lemma LC(3) (#364)
8335633e lc3_review: drop the float64 Jacobian; check_la_sites exempts the review script
512cb7a8 lc3_review: kernel control, docstring
fe44f5c8 lc3_review: box vertices
4d2a313c lc3_review: d0 from the claimed h, the bands against the true remainder, (H8)(ii) threshold
708447b5 lc3_review: truth --from and the c5 control
6ba10be8 lc3_review: Jacobian in the working precision
38682076 lc3_review: truth by the linearised remainder equation (#364)
9279dff6 lc3_review: exponents at x = 1, N_L and eta_L on L (#364)
b1c1b325 lc3_review: own series at M = 3 and the check against the original equations (#364)
```
Files: `solver/proof/lc3_review.py`, `proof/LC3_review.md` (119 lines), `solver/proof/check_la_sites.py` (one exemption, the
precedent of b8m3_review_*; needed for exit 0), `SOFTWARE.md` (by `make_doc_index.py write`).

## Commands, exit codes, decisive lines (`final.log` has all; run from `solver/proof/`)

| command | exit | decisive line |
|---|---|---|
| `lc3_review.py series` | 0 | \|c₅(0)\|₁ = 7.464020e5; ρ₄ Σ\|coef\|/m at ε⁵ = 4.719956e5 |
| `check` | 0 | original-equation residual slopes −5, −5, −5, −4 |
| `check --mutate=beta` | 1 | p+m residual does not decay |
| `kernel --lnn=15` / `--lnn=20` | 0 / 0 | exponents 3.2370 ± 11.2787i, 3.2176 ± 3.8876i; N_L 1.5749e6 / 2.3374e8; η_L 14.12 |
| `kernel --mutate=nl` | 1 | N_L doubled 3.15e6 above Re ν 1.634e6 |
| `box` | 0 | spread over box vertices 3.7e-12 |
| `truth --lnn=15`, `20`, `45 --prec=512` (logs `truth_L*b.log`) | 0 each | \|d\|₁n⁵ 7.463969e5, 7.464017e5, 7.464017e5; ratio to d₀ 0.0307 |
| `truth --from=T.json --mutate=c5` | 1 | relative error 1.2e5 |
| `truth --from=T.json --bands=… --mutate=hb` | 1 | β̂ ratio 1.41 |
| `dcheck` L0 = 15 / 20 | 0 / 0 | 2.425671e7 vs 2.428297e7; 2.384683e7 vs 2.384699e7 |
| `dcheck --mutate=r4` / `hb` | 1 / 1 | 0.9795 / 1.0962 |
| `b8m3_lc.py lip L --box=uniq` (their code; exit not captured, "certified theta < 1: True" in each log) | - | θ: 0.4703 (16), 0.3173 (17.5), 0.1333 (22.5), 0.0991 (25), 0.0673 (30), 0.0486 (45), 0.0476 (65.4, 100, 1000) |
| `b8m3_h8.py L --box=uniq --d0=2.428e7` (their code), L = 65.6 / 65.7 | 1 / 0 | "NOT PROVED" / "PROVED"; δ_Φ at 65.4, 65.5, 65.6, 65.7, 66: 201.045, 200.656, 200.275, 199.901, 198.823 |
| `wrap_prose.py --since origin/main`, `proof_status_lint.py`, `check_links.py`, `make_doc_index.py check`, `check_la_sites.py`, `check_csv_makers.py` | 0 each | after `make_doc_index.py write` |

## Forecast scored (`forecast.md`)

Exponents to 3 digits: right. c₅ 7.46×10⁵: right. r₄ 4.7×10⁵: right (definition: Σ over m of \|coef\|/m). N_L 1.5×10⁶:
right (1.575×10⁶). η_L "about 6 ± 1": **wrong** (14.1 sample, 15.2 their bound; 6.17 was M = 1). Truth ratio 0.031:
right. c₅ control fails: right. Truth agrees with the formal sum to 1e-5: better (3.3e-7). Run time 5 to 20 min: right
(about 10 min each after the Jacobian fix). Own closure "not done": right.

## What went wrong on the way

- First series run had c₅ = 7.456×10⁵: my fixed point stopped after kmax + 3 iterations, too few for the dependence chain
  (about 3 per order). Fixed by iterating to convergence (15 iterations at kmax 7; it raises otherwise).
- First `check` failed at the p, m equations: my x[c p_x] had an extra x. The c and b equations had passed.
- The first truth runs took 15 min without output: a Jacobian from complex128 finite differences has 10⁻¹⁰ noise, and
  Radau's step collapsed to 10⁻⁵ at x ≈ 0.66. The Jacobian is now taken in the working precision (step 10⁻²⁰).
- Two `pkill -f` calls killed my own shell (pattern in the command line). Monitors with `sleep` did not wait in wall time.

## Not done

- A closure of my own (G4): replaced by the d₀ functional (`dcheck`), the band table and the size of the nonlinear terms.
- The band table is on the real axis only; the complex part of L (where `direct` also sampled) is not integrated.
- Contraction for n between my ln n values and above e¹⁰⁰⁰: argued (4a), not proved from `b8m_bounds.py`.
- Full-mode LC(3) (ln n ≥ 180), the double sector, σ at M = 3: not computed. `dcheck` and the band table read their h.

## Wrong or imprecise in the notes (reported, not fixed)

1. B3_scope 15.1 "(H8)(ii) for every n ≥ e⁶⁵·⁴" (and 12 to 13's "B8's floor 64.97") is for d₀ = 0. With LC(3)'s d₀ the first
   proved ln n is in (65.6, 65.7]. 16.4's "from 66" is correct but not sharp.
2. 16.1: "contraction certified at ln n = 15 and 20 only" is now nine more, all certified.
3. B3_scope 16.2: "η_L = 15.2" is an upper bound; the sampled sup on L is 14.1 at the real point x = 1.025.
4. The blind read: I printed a line range that included 16.1's table and the first lines of 16.2 before writing
   `blind.md`; the blind notes were written from 13 and 15 and committed first (`~/out364m` git log).

## Proposed findings row (≤ 400 characters)

Lemma LC(3), M = 3, arc mode: *numerical evidence* by independent code (series, exponents, N_L, r₄, c₅ equal 16's; true
\|d\|₁n⁵ = 7.464×10⁵ at ln n = 15, 20, 45, 32.5 below d₀ = 2.43×10⁷, integrated at 256 bits); contraction certified at 11
ln n in [15, 1000]; (H8)(ii) with this d₀ from ln n = 65.7, not 65.4. Open: double sector, σ, Lemma J(3), full mode.

## Proposed issue comment

Review of Lemma LC(3) (#364) is on branch wip/i364-lc3rev (`proof/LC3_review.md`, `solver/proof/lc3_review.py`).
Verdict: holds, with gaps. My own series at M = 3 (python-flint, the reduced system, A(3)'s zero) gives the exponents
3.237 ± 11.279i and 3.218 ± 3.888i, N_L = 1.57×10⁶, r₄ = 4.72×10⁵ and |c₅(0)|₁ = 7.464×10⁵, as in section 16. Integrating
the linearised remainder at ln n = 15, 20 and 45 gives |d|₁n⁵ = 7.464×10⁵, equal to the formal sum to 3×10⁻⁷ and 32.5
below d₀. The true remainder is inside every claimed band on the real axis (tightest: β̂ on L, 0.73). The contraction
is certified at nine more ln n up to 1000. Gaps: G1 monotonicity argued, not proved; G2 double sector and σ not computed;
G3 (H8)(ii) with d₀ = 2.428×10⁷ first proves at ln n = 65.7 (δ_Φ 200.275 at 65.6), so 15.1's 65.4 is for d₀ = 0; G4 no
closure of my own. Lemma J(3) is needed in arc mode too (x* is outside the sector).
