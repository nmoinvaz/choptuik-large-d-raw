# REPORT: a bound on the cut of the mode monodromy that uses the computed head (#361, P13)

Branch `wip/i361-modes-ehh` (worktree `~/w361ehh`), started 2026-12-25 11:02 UTC, finished 13:40 UTC (`date -u`).
Everything is float64: *numerical evidence*, with the hypotheses named below. Notes: `proof/A_all_modes_cut.md` (150
lines), program `solver/inner_conv/mode_cut.py`, tables `solver/inner_conv/data/mode_cut.csv`, `mode_cut_blocks.csv`,
`mode_cut_blocks_cert.csv`, `mode_cut_cost.csv`. Forecast and its score: `~/out361ehh/forecast.md`.

## Verdict

The idea works, with two repairs of my own (below). The cut of the monodromy of solution 2 (5 multipliers outside the
circle |z| = 0.92793) is bounded by a criterion whose left side is **7.2e-2 at J = 68, N = 91**, 6.6e-3 at J = 72, N = 101,
1.6e-3 at J = 80, N = 101, 2.2e-4 at J = 126, N = 121, with 1 allowed. The old bound was 3.5e-11 against 2.3e-11 at its best
(J = 126, N = 121). H2 is the certificate's radius 1.37e-20 and H3 is the proved decay 0.80 (a_f = 0.2); the unproved 0.70
is not needed. Smallest head with a factor 10 to spare (left side at most 0.1): **J = 68, N = 91** (J = 64: 1.4; N = 86:
0.99). The floors are the harmonics beyond N (4.9e-2 at N = 91, 1.2e-4 at 101) and the data slack (2.2e-4, flat in J).
What is left to prove is arithmetic, not analysis: the head's monodromy to 6.9e-14 in norm (0.1 / |R|, |R| = 1.46e12).
float64 is at 1e-9 here; 128 bits suffice. Solution 1 (test) passes the cut at J = 48 only with a hypothetical relative
slack 1e-14 (1.1e-3); with 1e-10 the data term is 5.5, and its stored radius 2.15e-15 makes the tail bound unsound.

How the idea held up, step by step:

1. One entry k_J ← h_(J+1) and E_hh = b ∫ g ρ_h: true. Checked against `lam_nu` (`check`) and against the measured block:
   b ∫ g ρ_h from the J = 120 system's own rows reproduces E_hh to 0.7 to 1.4 % at J₀ = 40 … 64 (the rest is the
   trapezoid in s). Right.
2. The resolvent applied to g instead of norms of whole propagators: |R g| is 1.08 at s = π and 1e-7 for s < π − 1, so the
   cut term is 1.3 ε_th at J = 80, not 4e9 times larger. But it is not small at lower heads: a₁/ε_th is 57 at J = 64 and
   1.2e5 at J = 56, because g reaches the modes' powers. That, and not ε_th, sets the smallest J.
   **Repair 1 (not in the task):** the first bound of R, by the Schur form with the triple product R11 T12 R22, was 1e16,
   10⁴ above the truth. The Sylvester form T11 X − X T22 = T12 gives (z − M)⁻¹ = Q [[R11, R11 X − X R22], [0, R22]] Qᴴ,
   and 1.46e12 against 1.29e12 sampled; no sampling in z is needed (poles of the 5 × 5 block, Neumann series with
   θ = |T22^K₀| r^−K₀ < 1 for the rest). Columns within 1.0 to 1.7 of the sampled maximum (`rescheck`).
3. The tail's propagator by the crude weighted log norm: yes, and it is now the dominant loss (1e8 above the measured
   |E_th| with a_f = 0.2 at J = 80), not the method.
4. Harmonics beyond N: the structure carries over (item 5). The first version, with |R| ε_Δ, needed N = 121 and failed; with the
   bilinear form c·B_Δ·(row norms) it needs N = 91. **Repair 2:** the rows of the true head block against the computed ones
   (η) were first bounded by e^I₀ = 6e3, which kept the data and harmonic terms at 1e-2 to 1e1; η from the coupling
   through the one entry (`eta_nodes`) brings them to 2e-4 and 5e-6 at N = 101, J = 80.
5. Between nodes: s by the Dyson majorant exp(h|A|) per cell (proved, K = 200, 400, 600 give a₁ = 1.1e-2, 6.3e-3,
   5.3e-3 at J = 72); z by Lemma 4 (no nodes).

## Commits (`git log 0014e096b..HEAD`; patches in `~/out361ehh/patches/`)

    923c6c7d3 mode_cut: the cut of the mode monodromy after the head's resolvent (#361)
    2a309f2d8 mode_cut: Sylvester form of the head's resolvent, plant command
    2d45b4e0d mode_cut: check, blocks and cost commands (#361)
    a27a0ae82 proof: the cut of the mode monodromy after the head's resolvent (#361)
    406573761 proof: wrap A_all_modes_cut; refresh the folder list
    d6bae2580 mode_cut: identity check of the cut, resolvent check, blocks tables (#361)
    4050b0336 mode_cut: cell-size rows in the table, a stronger shrink control (#361)

## Commands (from `~/w361ehh`; CENTRE = `~/in361b/centre_36_m131.json`, sha256 `59812453…`; OMP_NUM_THREADS=1, nice 10)

| command | exit | decisive line |
|---|---|---|
| `mode_cut.py selftest` | 0 | PASS: bound 1.4 to 1.5 × the truth with the true tail row; 8e2 to 9e3 × with the log norm; all ≥ truth |
| `selftest --mutate=shrink` / `--mutate=nosuper` | 1 / 1 | FAIL selftest |
| `check CENTRE` | 0 | scaled entry 30.594117082 = s_J at J = 12; nothing else in column J + 1 |
| `check CENTRE --mutate=wrongb` | 1 | FAIL |
| `rescheck CENTRE` | 0 | bound / sampled 1.00 to 1.66; \|R\| 1.457e12 against 1.287e12 |
| `rescheck CENTRE --mutate=halve` | 1 | bound / sampled 0.53 to 0.80, FAIL |
| `plant CENTRE --J=80 --N=60` | 0 | change 5.06e-11; multipliers outside 5, 5, 6, 7; all four refused (bound ≥ 1 and ≥ true) |
| `plant CENTRE --J=80 --N=60 --mutate=noresolvent` | 1 | bound 5e-11, accepted, FAIL |
| `blocks CENTRE old_D.npz --J=120 --J0s=40,48,56,64 --old=data/mode_tail.csv` | 0 | plain bound 0.56 … 3.6e-4 above measured, 15 to 20 × below the old one |
| `blocks … --J0s=68,72,80 --old=/dev/null` (proved hypotheses) | 0 | plain bound 1.3e-2, 5.8e-3, 1.1e-3; a₁ 2.3e-2, 6.3e-3, 1.2e-3 |
| `blocks … --mutate=shrink` / `--mutate=nosuper` (J₀ = 48, 64) | 1 / 1 | FAIL (shrink is × 1e-7: × 1e-3 left the bound above the measured value, so it did not fail; I changed it) |
| `logprofile` (7 runs, 3 to 6 min each), `run` (10 runs), `merge` | 0 | `data/mode_cut.csv`: 93 rows; sd = 5 (solution 2) and 3 (solution 1) in every row |
| `cost CENTRE --J=80 --N=101 --m=8` / `--J=126 --N=121 --m=6` | 0 | 139 s and 412 s a step at order 36, 128 bits |
| `wrap_prose.py --since 0014e096b`, `proof_status_lint.py`, `check_links.py`, `make_doc_index.py check`, `check_la_sites.py`, `check_csv_makers.py` | 0 each | after `make_doc_index.py write` (SOFTWARE.md count 148 → 149) |

Solution 1's centre was not on the sprite: it came from the raw-data repository by a blobless sparse clone into
`~/out361ehh/rawc` (`I361-modes/center/inf130.json`, sha256 `b8c874d4107d…`), copied to `~/in361b/centre_sol1_inf130.json`.

## Numbers asked for

- Left side, solution 2 (rows J, columns N): `data/mode_cut.csv`; the note's §3 has J = 56 … 126 × N = 86 … 121.
- Step 5: |R| = 1.46e12 so ε_num ≤ 6.9e-14. n = 2(J + 1) = 138 (J = 68), 162 (80), 254 (126); 183 to 243 harmonic matrices.
  One step (Taylor order 36, h = π/256, N·h = 1.5) in python-flint at 128 bits, one thread: 139 s at J = 80, N = 101
  and 412 s at J = 126, N = 121 (assembly 31 and 87 s, 666 products 108 and 325 s; measured at order 8 and 6, extrapolated in
  the order). 256 steps on 12 threads: 0.8 h and 2.4 h. 0.06 to 0.15 GB per step. The column bounds of R Ψ in ball arithmetic
  (400 nodes × about 150 products): about 0.2 h on 12 threads at J = 80, from the product time, not run.
- Step 6 (H1 to H4): in §7 of the note.

## What is not done

- No ball arithmetic: the head's monodromy, Ψ, the rows, the Schur and Sylvester data and the log-norm cells are float64.
  The integrator (fourth-order Magnus, Richardson K = 400/200) has no error bound, and the head's error 1e-9 is above 6.9e-14.
- The measured sup |R E_hh| at J₀ = 64 … 80 is 1.3e-3 at every J₀: float64 noise times |R|, not the criterion. The criterion
  is therefore measured only at J₀ = 40 … 56 (2.3e6, 3.8e3, 1.5), where it fails as the bound says.
- H2 for the weighted sums (σ ≤ 0.6) and for harmonics above 131 has no certificate (F5 of the review, unchanged).
- Solution 1: the J grid is 32 … 80 with N = 81, 101, 121 for the κ = 1e-14 rows; no run with a certificate radius.
- J = 48 and J = 40 for solution 2 were run with an earlier version of the code (a₁ 4.7e7), not with the final one; they are
  not in the table. J = 68 has no N = 111, 121 rows.
- Planted (a): "within 100" holds for the structure (1.4 to 1.5) with the true tail row, not with the log norm (8e2 to 9e3).
- The code shares the system, the fields and the log norm with `mode_second.py` and `mode_tail.py`; the planted systems, the
  Sylvester bounds and the measured blocks do not, but no second implementation of the criterion was made.

## Anything wrong in the notes (reported, not fixed)

- `A_all_modes_tail.md` §2 and `mode_tail.py`: nothing wrong found in the lemmas. I reproduced eps_th = 2.116e-6 (J = 80, old
  hypotheses) and the review's blocks (|E_hh| 1.8e-5 … 1.4e-9, |E_ht| 3.2e-4 … 9.7e-13, |E_th| 8.2e-5 … 6.6e-9).
- My measured |E_hh| at J₀ = 80 (3.7e-12) is noise: b ∫ g ρ_h differs from it by 100 %. E_hh is resolved to about 1e-10 here.
- `A_all_modes_second.md` §6 gives the circle 0.9210 (solution 1, ω = 3.822); for solution 2 (ω = 4.200) it is 0.92793 (the review
  scales by e^(0.1π/ω) = 1.078 on the line). Not an error; the tail note's F7 (scale missing in the code) is in `a₂₁ = ε/r` here.

## Text changes for the other notes (not made)

1. `A_all_modes_tail.md` verdict: add "[A_all_modes_cut.md](A_all_modes_cut.md) replaces (★) by a criterion with budget 1 on the
   head's resolvent applied to the cut: 7.2e-2 at J = 68, N = 91 for solution 2 (*conditional*, float64)".
2. `A_all_modes_tail_review.md`: F1 to F3 and F8 are answered for the cut (the margin 2.3e-11 does not apply to this criterion);
   F4 needs no split of the pair; F5 and F6 stay (weighted sums; head arithmetic 6.9e-14, i.e. 128 bits).
3. `A_all_modes_second.md` §7 item 1, last sentence of the item and the second-solution paragraph "nothing bounds the part beyond
   the block": "bounded, *conditional* on H2 (weighted sums, harmonics above 131) and on the arithmetic of A_all_modes_cut.md §6".
4. `notes/PROOF_QUEUE.md` P13: the open item becomes "the head's monodromy and the resolvent bounds in ball arithmetic".

## Proposed findings row (≤ 400 characters)

F-cut: solution 2 (D = infinity): the cut of the mode monodromy is bounded after the head's resolvent. Left side 7.2e-2 at J = 68, N = 91 (1 allowed; old weighted-norm bound 3.5e-11 vs 2.3e-11 at J = 126), H2 = certificate radius 1.37e-20, H3 = proved 0.80. Head's monodromy needed to 6.9e-14. Conditional, numerical evidence (float64). proof/A_all_modes_cut.md

## Proposed issue comment

> #361, P13: the cut of the mode monodromy, bounded after the head's resolvent (`proof/A_all_modes_cut.md`, `solver/inner_conv/mode_cut.py`,
> branch `wip/i361-modes-ehh`). The system has one entry that goes down in power, k_J ← h_(J+1), so E_hh = b ∫ g ρ_h with
> g = Φ_J(π, s) e_(k_J); with the resolvent of the computed head applied to g (Schur–Sylvester bound valid on the whole circle, 1.46e12 against
> 1.29e12 sampled) the criterion's left side for solution 2 is 7.2e-2 at J = 68, N = 91 and 1.6e-3 at J = 80, N = 101 (1 allowed), with H2 = the
> certificate's radius and H3 = the proved 0.80. The old bound was 3.5e-11 against 2.3e-11 at J = 126. Planted checks pass, controls exit 1.
> *Conditional*, float64 numerical evidence. Open: the head's monodromy to 6.9e-14 (128 bits; one step 139 s at J = 80, N = 101, 0.8 h
> on 12 threads), H2 for weighted sums, enclosures. Solution 1 passes the cut at J = 48 with a hypothetical relative slack 1e-14, not with its stored radius.
