# REPORT: the missing lemmas of solution 2's mode count (#361, P13)

Branch `wip/i361-ball-ident` in `~/wballident`, from 2a5e9a117. Started 2026-12-25 22:29 UTC, finished 23:20 UTC
(`~/outballident/start.txt`). Patches: `~/outballident/patches/` (10 files). No subagents were used.

## Verdict

Items 1 to 4 and 6 are written; item 5 is written except the numbers of t5's run at the second radius, which are
`TODO(t5)` (`~/outballident/circle.txt` did not exist when I finished). The changed files are
`proof/A_all_modes_cut.md` (sections 9, 10.4, 10.5 changed; 12 rewritten; 13 to 16 new), the new
`solver/inner_conv/ball_ident_check.py`, `SOFTWARE.md` (the generated folder list) and this report.

| item | result |
|---|---|
| 1. Lemma I | **Written and proved** (§13), both directions, with multiplicity and with the Jordan structure (chain lengths), from H1 of §12. A mode of the physical problem in 𝒫 (pairs of 𝒜₁, ℓ¹ of the scaled coefficients) is an eigenvector of M in X = ℓ² and conversely; no mode is lost in either direction. Completeness is not claimed (said in the text). |
| 2. H1 without cited theorems | **Written and proved** (§12): moments (Lemma Mom), γ_b finite for the true solution (Lemma γ), Dyson series with the closed form K_n = K₀ κⁿ π^((n+1)/2)/Γ((n+1)/2), evolution property, classical solutions, energy estimate, M compact with M X ⊂ X_∞, the log-norm bound, the count. The sentence "γ = 169.5 for every θ" is corrected (§12.6). |
| 3. The crop | **Proved**, which goes beyond the request (Lemma Crop, §9). A cheap argument gives only "3 × the cut bound", which is not enough: the crops propagate through the recursions, and the entrywise bound exceeds TRUNC × cut(215) by up to 13× in some h ← h entries. What covers it is cut(N) in the same matrix: the excess over the matrix the run uses is at most 3.9×10⁻²¹ relative, below every outward factor of the program (1 + 10⁻¹²). The review's `trunc` in balls is quoted with its numbers as a confirmation. |
| 4. H2x | **Partly as asked.** In float64 the count does not need H2x (the review's finding 1 is right; I reproduced `flatrun`: 2.4630e-3, five outside). But **t5's ball run used the envelope, and its closing needs Lemma H2x**; the note says so, and says the certificate cites that run. A ball run in the flat, weightless configuration would remove H2x; it needs a one-line change of `mode_tail.tail_terms` (programs are not to be changed here) and the 2.3-core-hour reassembly. I did not make it. §10.5 gives the three statements, `flatdom` compares the tail terms of the two configurations (d lower or equal everywhere; Δ higher by at most 3.5×10⁻⁶ relative in a component). That is evidence, not a proof. |
| 5. Second circle | **Written** (§14): every place where r enters (a₂₁, a₂₂, the Schur order, the poles of R₁₁, the Neumann series of T₂₂, the column bounds), the conclusion from the two counts, with `TODO(t5)` for the run. At r₂ the exact multiplier −1 moves to T₂₂, so ρ(T₂₂)/r goes from 0.468 to 0.688 and K₀ from 36 to 50 (float64): the program's K₀max = 400 is not near. Float64 forecast: 4 outside, \|R\| 6.5×10¹⁰ (22× smaller), left side 8.4×10⁻⁴. Conclusion: exactly one multiplier in −0.1 < Re λ ≤ 0.5, which is the exact λ = 0 (so it is simple); four with Re λ > 0.5; growing modes besides the two shifts (λ = 0 and λ = 1) number three with multiplicity, whatever m(1) and m(2) are (the quotient is 4 − 1). λ = 2 is not a gauge mode. |
| 6. Status | **Written** (§15). The count of five multipliers outside r₁ is *certified* with the trusted code named, given H2x through the envelope of the run. Five modes with Re λ > −0.1 follow by Lemma I. "Three growing modes besides the two shifts" is *conditional* on t5's run at r₂ and on nothing else. |

New checks (each with a mutation that fails): `dyson`, `jordan`, `moments`, `weights`, `exactmodes`, `crop`, `flatdom`,
`circle_pilot`, `circle_run`. `exactmodes` is a check of the conventions on the real system: the value at θ = 0 of each
exact mode (λ = 0, 1, 2) is an eigenvector of the float64 head monodromy with ν = −e^(λπ/ω) to 1.3×10⁻¹⁰, 3.3×10⁻¹⁰ and
6.9×10⁻¹⁰, and the wrong multipliers give 2 to 531.

## The branch's commits

```
b4e7e52f1 proof: mark the first state paragraph as superseded
fbc760bf6 proof: state the strip bijection of Lemma I
6b45ac217 SOFTWARE: list ball_ident_check.py
f1bc11bd7 proof: add the commands and controls of the missing lemmas
65a228e74 ball_ident_check: crop bound; proof: Lemma Crop for the cut of the ball fields
7fe45ed72 proof: tighten the identification and second-circle sections
e1ee6fc9a ball_ident_check: exact modes against the head's monodromy
3af724cab proof: write the missing lemmas of solution 2's mode count
ab6ba80f0 ball_ident_check: circle forecasts, flat against envelope tail terms
54f2c12b2 ball_ident_check: Dyson constants, Jordan structure, moments, weights
```

Not pushed (no credentials): t5 copies the branch.

## Commands run, with exit codes

From `solver/inner_conv`, `OMP_NUM_THREADS=1`, `nice -n 10`, under `ulimit -v 4500000`; CENTRE = `~/in361b/centre_36_m131.json`
(read only). FLAT.npz = `~/outballrev2/flat/flat.npz` (the reviewer's cache). Log: `~/outballident/controls2.log`; the
script is `~/outballident/run_controls.sh`.

| command | exit | decisive line | s |
|---|---|---|---|
| `ball_ident_check.py dyson` | 0 | PASS dyson (closed form against recursion 1e-57 in balls; planted ratios 0.59, 1.000, 0.33) | 1 |
| `… dyson --mutate=exponent` / `shrink` / `energy` / `nowendel` | 1 / 1 / 1 / 1 | FAIL dyson (ratios 1.05, 237, 10.9; Wendel 1.25) | 1 to 2 |
| `… jordan` | 0 | PASS jordan (nullities 1,2,3,3 / 3,3,3,3 / 1,2,3,4,4, the same on both sides) | 1 |
| `… jordan --mutate=nu` / `sign` | 1 / 1 | FAIL jordan (M − ν invertible) | 1 |
| `… moments CENTRE` | 0 | PASS moments (0.696, 0.570, 0.856, products 1.000) | 4 |
| `… moments CENTRE --mutate=weakA` / `noB` / `halfmoment` | 1 / 1 / 1 | FAIL moments (2.79, 1.14, 2.00) | 4 |
| `… weights` | 0 | PASS weights (Peetre, constant 1, ratio 1.0000) | 0 |
| `… weights --mutate=halfexp` | 1 | FAIL weights (ratio 11.2) | 0 |
| `… exactmodes CENTRE` | 0 | PASS exactmodes (1.3e-10, 3.3e-10, 6.9e-10) | 8 |
| `… exactmodes CENTRE --mutate=nu` | 1 | FAIL exactmodes (21, 531) | 7 |
| `… crop CENTRE` | 0 | PASS crop (planted ratio 2.8e-3; excess 3.9e-21; review's balls below the bound) | 16 |
| `… crop CENTRE --mutate=big` | 1 | FAIL crop | 16 |
| `… flatdom CENTRE` | 0 | PASS flatdom (Δ excess 3.5e-6, d_B − d_A ≤ 0) | 7 |
| `… flatdom CENTRE --mutate=keepweight` | 1 | FAIL flatdom (d_B = 3e50) | 6 |
| `… circle_pilot CENTRE --J=80 --N=101 --K=256` | 0 | PASS circle_pilot (5 outside at r₁, 4 at r₂, \|R\| 1.455e12 and 6.505e10) | 16 |
| `… circle_pilot … --mutate=samecircle` | 1 | FAIL circle_pilot (5 outside at both) | 19 |
| `… circle_run CENTRE FLAT.npz --J=80 --N=101 --K=400` | 0 | PASS circle_run (r₁ 2.4630e-3, 5 outside; r₂ 8.3990e-4, 4 outside) | 127 |
| `… circle_run … --mutate=samecircle` | 1 | FAIL circle_run | 122 |
| `… circle_run CENTRE ~/outballident/flat_mine/flat.npz …` (cache made again here) | 0 | the same two lines to every digit (`circle_run_mine.log`) | 128 |
| `review_ball_close.py flatrun CENTRE ~/outballident/flat_mine` | 0 | `flat r_t, weight dropped: tail sound True, count outside 5, left side 2.4630e-03` | 57 |
| `ball_ident_check.py circle_pilot CENTRE --J=56 --N=61 --K=200` | 0 | PASS (K₀ 36 → 50) | 8 |

Lints, from the root: `wrap_prose.py --since 2a5e9a117` exit 0 ("0 of 262 files gained prose lines over 120"),
`proof_status_lint.py` exit 0, `check_links.py` exit 0 (2300 links, 0 broken, 0 split table rows),
`make_doc_index.py check` exit 0 (after `make_doc_index.py write`, which changed only SOFTWARE.md), `solver/proof/check_la_sites.py` exit 0 (0 left, 0 stale),
`check_csv_makers.py` exit 0 (no CSV added). `check_numbers.py --selftest`: the note's numbers are not pinned there (no
mention of A_all_modes_cut.md); the run's exit code is in `~/outballident/check_numbers_selftest.log` (see the end of this
report).

The forecast of the one multi-minute run (`circle_run`, 3 to 6 minutes per radius, result between 1e-4 and 2.5e-3) was
met: 127 s for both radii, 8.4e-4 (`forecast.md`).

## What is not done

- The numbers of t5's run at r₂ (`TODO(t5)` in §14.2, §14.3 and §15). Until they exist, "three growing modes" is
  *conditional*. The float64 forecast says the run closes with a margin of ten or more.
- A ball run in the flat, weightless configuration: H2x stays in the chain of the count (§10.5, §15).
- The programs of t5's branch (b3f89ff5b, `--circle`) are not reviewed; its controls at r₂ are not.
- The join of r_t = 1.37×10⁻²⁰ with the count (review finding 8): not re-checked, the raw log is not on this sprite.
- Gohberg–Sigal multiplicity of 1 − K(λ) equals the root-space dimension of L: *quoted* (§13.1), not re-proved. The
  Lemma I statement is for the root space, which is what a physical growing mode is.
- That a mode analytic through the past light cone is in 𝒜₁ (A_all_spacetime_review.md §7, item 6): open there, not
  needed here.
- Completeness (the growing perturbations are spanned by the modes) and finite D (Theorem M): not claimed.
- The dependence of the float64 left side on (Δ, d) is argued by monotonicity and observed to the printed digits, not
  bounded in balls.

## Anything wrong in the notes

1. **The brief says "Rewrite section 11"; H2x is §10.4 and §10.5** (section 11 is H3). I rewrote 10.4 and 10.5 and left 11.
2. **The review's finding 1 ("Lemma H2x is not needed") holds for the float64 pipeline, not for t5's ball run**, which was
   made with the envelope and the weight kept. It needs a rerun to be dropped (§10.5).
3. A_all_modes_cut.md (before this version): "γ = 169.5 for every θ" was not a bound for the true solution (corrected in
   §12.6); the "e^(−18)" of §10.4 should read e^(−15.1) from the envelope's start (review finding 5: corrected); the
   Tanabe–Sobolevskii route and its unverified theorem numbers are replaced; "Enclosed in balls: the fields of the centre"
   (§9) meant fields cropped at 215 (corrected).
4. A_all_modes_second.md §3 and §7 item 5 ("Floquet theory for the infinite system is quoted, not proved"): now proved in
   A_all_modes_cut.md §13 (not edited there, as instructed). Its §2 says the mode λ = 2 "is not a plain symmetry"; this
   report's §14.3 relies on A_all_spacetime_review.md §5 item 4 and Theorem M to call λ = 0 and λ = 1 the shifts and keep
   λ = 2 as the physical growing mode.
5. A_all_modes_cut_review2.md §7: "one more application of (★★) at a radius in (1, 2.113), say r₂ = 1.5, with the count
   four": the radius t5 uses is 1.4535; the argument is the same. Its §6 says "γ is finite by the moment argument … needs
   c\* ∈ ℓ¹": that is the m = 0 line of Lemma Mom. Its review of the chain "(M̃ − 1)z_k = an expression of z₁ … z_(k−1)" left
   the solvability open; §13.3 closes it by the explicit w_z.
6. Peetre's inequality has constant 1, not 2^|s|, for the norm 1 + j + |μ| (the mutation of my first draft of the check
   did not fail until I corrected this).
7. The `mode_cut.py` comment at line 310 says what the crop leaves out of an entry is below TRUNC × the cut bound at
   N = 215. The review's balls support that (remainders 10⁻³² against 3×10⁻²⁵). The majorant bound of Lemma Crop
   does not prove it entry by entry (ratio up to 13 in some h ← h entries); it proves that the crop is covered by the
   matrix the run uses, cut(N) + TRUNC × cut(215). No code change is needed.

## A proposed findings row

`2026-12-25,<host>,"<path>",tool-gap,"mode_cut_ball.py has no radius argument on the task branch (--circle lives on t5's b3f89ff5b): second-circle controls (plant, rescheck) cannot be reviewed from the branch. [status: conditional on t5's run]"`

(The first two rows were already added to `~/.claude/findings/log.csv`: the missing `--circle`, and the brief's section
number that did not match the note.)

## A proposed issue comment (for #361)

> **P13, the missing lemmas of solution 2's mode count** (branch `wip/i361-ball-ident`, `proof/A_all_modes_cut.md` §12 to 16,
> `solver/inner_conv/ball_ident_check.py`).
>
> H1 is proved with a Dyson series in the semigroup of D and a moment argument for γ: no cited theorem, no Hölder
> condition. The multipliers of the monodromy are the modes of the physical problem, with multiplicity and Jordan structure
> (Lemma I, both directions; the exact modes λ = 0, 1, 2 are eigenvectors of the head's monodromy with ν = −e^(λπ/ω) to
> 7×10⁻¹⁰). The crop of the ball fields at |μ| = 215 is covered (Lemma Crop). The count of five multipliers outside
> |z| = e^(−0.1π/ω) is certified with the trusted code named in §15; it rests on Lemma H2x through the envelope of t5's ball
> run (float64 does not need it; a ball run without the weight would remove it).
>
> | scenario | expected behavior |
> |---|---|
> | count at r₁ (t5, ball) | 5 outside, left side 3.154×10⁻³ |
> | count at r₂ = e^(0.5π/ω) | 4 outside expected (float64: left side 8.4×10⁻⁴, \|R\| 6.5×10¹⁰, K₀ 50); **TODO(t5)** |
> | the five | λ = 0, 1, 2 and two more (float64: 2.2070 ± 1.1874 i) |
> | with both counts | λ = 0 alone in −0.1 < Re λ ≤ 0.5 (simple); 4 growing modes; 3 besides the two shifts |
>
> The words "three growing modes" wait for the run at r₂. Not claimed: completeness, finite D.

(The comment names no tool or author, per the repository's rule.)

## check_numbers.py --selftest

Run at the end, `exit 0` (`~/outballident/check_numbers_selftest.log`; its last lines: "34 of 34 input mutations rejected",
"6 of 6 own starting precisions are needed", "0 items differ from the natural run when every check starts at 100
digits"). Two lines about `float64_audit_fresh` ("1 checks whose rows differ in number from their items:
lemma_lc_theta" and "1 audited rows whose margin is not margin(unit, quoted, err): b7_flow_chain") were printed too;
they concern checks this branch did not touch. The note's numbers are not pinned in `check_numbers.py`.
