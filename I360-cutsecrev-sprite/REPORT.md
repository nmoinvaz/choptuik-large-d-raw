# REPORT: independent review of nk_cut_second.py and A_cut_second.md (#360, P2 and P3)

Started 2026-12-24 20:00 UTC (`start.txt`), finished about 22:15 UTC, by `date -u`. Branch `wip/i360-cut-second-review` from 2e8b3c26f.

## Verdict

**The claim is proved at M = 9 by the text and the program.** I found no error in a formula, an inequality, a number or the
program that changes it. At M = 9 the cut system has a solution with a convergent center series within 6.7×10⁻¹⁸ of the stored
center (the note's weighted norm), no other within 3.5×10⁻¹⁰, and without c no other with ‖Y − Ȳ‖ + |ω − ω̄| ≤ 1.25×10⁻¹¹.
Status word: *certified*, the trusted code being python-flint/FLINT balls and numpy's matrix product under the rounding
model of §5.1 (which I measured on OpenBLAS x86-64: entries 0.024 and products 0.002 of the allowances). I did not review §12
of the note (the step to Theorem A and Braaksma's theorem).

What I did not find is a bug. What I did find is documentation that reads weaker or different from the code (list below), a
dead weight in the code, and a set of 12 of 26 one-fault copies that nothing catches, none of which changes a printed number
beyond 5×10⁻⁹ relative at M = 9.

## Branch commits (`git log 2e8b3c26f..HEAD`, patches in `patches/`)

```
efac6a895 cut_second_review_check.py: Lemma M by exact rationals
dadd0a14e cut_second_review_check.py: columns, Y0 and original checks
c7a255fa3 cut_second_review_check.py: derivative check, F on the series
465ff2b74 cut_second_review_check.py: K check and a selftest
cc50f1bc9 proof: review of the second program for M harmonics (#360)
72f2eb1a6 notes: regenerate the software folder list
6aff63516 proof: add a rounding check and M = 25 to the second-program review
```

Files: `proof/A_cut_second_review.md` (199 lines), `solver/inner_conv/cut_second_review_check.py`,
`solver/inner_conv/cut_second_review_faults.py`, `SOFTWARE.md` (folder list). `nk_cut_second.py` is unchanged. Raw output (logs, the
26 fault results, forecasts): `~/out360cutsecrev/raw/I360-cutsecrev-sprite/` (288 KB, README.md first line as AGENTS.md asks); t5 should
copy it to the raw-data repository under that name or another `I360-…` one. I could not push.

## Commands, exit codes, decisive lines

All from `solver/inner_conv`, one BLAS thread. Exits are from `final_exits.log` unless said.

| command | exit | decisive line |
|---|---|---|
| `nk_cut_second.py table --Ms 1,3,5,7,9,11,13 --dir fresh2 --probe 3` (no stored center) | 0 | rows byte for byte `data/nk_cut_second.csv` lines 2-8 (diff exit 0), program hash included; M = 9: `CLOSES: one zero within 6.683e-18 … no other within 3.548e-10`; `probe passes` at every M |
| the same, `--Ms 15,…,25` | 0 | rows identical to lines 9-14 (diff exit 0) |
| `verify --centre centre_M9.json --probe 3` | 0 | `probe passes`; block ≤ 0.657, window ≤ 0.885, far ≤ 0.799 |
| `verify … --mutate wshift` / `ainv` / `drop` / `early` / `late` | 1 each | `does NOT close`: Y0 1.78×10⁻³; Z ≥ 1 (1.69); Y0 3.9; 1.17; 2.0 |
| `verify … --probe 3 --mutate tabs` / `farj` | 1 each | `probe: 31 failures` / `probe: 7 failures` (the note's counts) |
| `nk_cut_second_compare.py` / `--mutate shift` | 0 / 1 | `30 of 30 comparisons meet` / `0 of 30 meet` |
| `cut_second_review_check.py lemma --M 1,3,5,9 --N 9 --trials 3` | 0 | `lemma M holds`; z-form, ξ-form, (Y, Z, c) and F of §2 agree in all coefficients; `rhs_gen_M` difference < 10⁻¹⁰⁰ |
| `lemma --M 9 --mutate swap` / `oneshot` / `ximix` / `cutlate` / `vshift` / `frho` | 1 each | 206 / 202 / 206 / 216 unequal coefficients; vshift: difference 9.7×10⁻⁴⁶; frho: F nonzero |
| `y0 --centre centre_M{3,5,7,9,11,13,15,…,25}.json` | 0 | own F against the program's: ≤ 6.5×10⁻²¹⁰ per coefficient; Y0 ratio 0.999999999 (= 1/(1 + 10⁻⁹)); `--mutate dropend`: 1 |
| `original --centre …` M = 3 to 25 | 0 | r_orig equal to 5 digits (M = 9: 1.2565×10⁻¹¹); planted c-map ratio ≤ 0.0156; `noexp`, `tight`: 1 |
| `deriv --centre …` M = 3, 5, 7, 9, 11, 13 | 0 | central difference of exact F against own DG: ≤ 2.2×10⁻¹⁹; `--mutate plant`: 1 |
| `columns --centre centre_M9.json --all-window` | 0 | 2472 columns (1282 block, 1052 window, 138 far), none above its bound; window Y 0.840 to 0.885, block c ≤ 0.732; rounding model 0.024 / 0.002 |
| `columns` M = 5, 7, 11, 13 (40 or more per class; exit in `run5_ownM.log`) | 0 | block c ≤ 0.77, 0.75, 0.75, 0.865; window Y ≤ 0.890 |
| `columns` M = 25 (30 per class; `run7_columns_M25.log`) | passes, exit not captured (the script exits 0 on `passes`) | block c ≤ 0.880, window Y ≤ 0.861, far ≤ 0.829 |
| `columns --mutate plant` / `tightround` | 1 each | 606 violations / `ROUNDING MODEL VIOLATED` |
| `kcheck` M = 3, and M = 9 with `--only "omega+;c(1,0);Y(0,1)"` | 0 | ratio ≤ 0.0016 of Aop K r; `--mutate tightK`: 1 |
| `selftest --dir fresh2` | 0 | 20 lines `ok`, 0 `BAD` (every check and each of its controls) |
| `cut_second_review_faults.py --work … --procs 3` | not captured (nohup); it printed its full table | 26 faults plus the unfaulted copy: see §4 of the note; the unfaulted copy passes everything |
| `wrap_prose.py --since 2e8b3c26f`, `proof_status_lint.py`, `check_links.py`, `make_doc_index.py check`, `check_csv_makers.py`, `solver/proof/check_la_sites.py` | 0 each | `0 of 219 files gained prose lines`, `0 lines listed`, `0 broken`, `check: pass`, … |

The first-time runs of table, controls and columns (`run1`, `run2`, `run3`, `run4`, `run5`, `run6`, `run7`) gave the same numbers.

## The seven items of the task

1. **Mathematics.** My formulas are in `forecast.md` (written before sections 3 to 8 and the code): same norm, same derivative blocks, the same
   far-column sums, the same six pair bounds of K, form (a) of the radii polynomial. Where the note is smaller than my rough bound: the ω column
   (it forms its tail rows from the center's arrays) and the block columns (exact). Where mine is smaller: the Y column (my c is the harmonics the cut
   keeps) and A′ (1/(2ω) against 1/ω); I needed a third derivative, the note does not. The weight 4 / 16 on c makes the c→Y entries 4 or 16 times smaller
   and leaves the Y→c entries 4 or 16 times larger; both are needed for Z = 0.667.
2. **Uniqueness without c.** `Bounds.original` is right: the c map is the triangular solve of c = 1 + ¼𝒞[c[YY]], its resolvent is bounded by exp(ρN²/4)
   because 𝒞 raises the power, the center's c̄ is not the true c (F_c(x̄) is in), and the truncation of the series is in the ℓ¹ sum. Own bisection: same r_orig.
3. **Lemma M.** Done by exact rationals with my own recurrences, for the z-form (`[[CÊ]P]`, the code's order), the ξ-form and the (Y, Z, c) system. A_lemmas_M.md §1's
   `[CÊP]` is [[CÊ]P] in `SysUM`, `rhs_gen_M`, `SysXiM` and `inner_np.py`; [C[ÊP]] and the single cut differ from M = 1 and M = 3 on.
4. **Arithmetic.** Float64 enters at: the center → float; α, β; mids of balls; the block matrices; `np.linalg.inv` (any matrix is allowed); `Aw @ DFw`;
   every column sum of moduli (INF = 1 + 10⁻⁹); `upper()`; the final p(r) in float. Each is covered (§3 of the review note). `fftconvolve` is only in
   `newton` (the start), not in a bound. Y0: own residual from the integers on the grid 2⁻¹²⁸, nothing outside the grid, rows to 3J + 1.
5. **Probe.** My own columns by 80-bit convolution, every block, window and far class (≥ 30 each), plus central differences of the exact F; the planted
   column (c × 1.25) is caught.
6. **Faults.** 26 copies, one fault each (table in §4 of the review note). Caught by nothing: `w_block_c`, `rows_short`, `K_cw`, `K_gamma`, `INF_one`,
   `gam_quarter`, `y0_tail`, `y0_cw`, `far_Y2`, `far_j_Y`, `upper_rad`, `radii_w`; their effects are 0 to 5×10⁻⁹ relative on Z, Y0, r_max, except
   `far_Y2` (far Y bound − 17%, still above the true far Y column 0.263) and `gam_quarter` (the ω-column rounding term − 75%, inside 1.6×10⁻⁹).
7. **Rerun.** M = 1 to 25 byte for byte; the seven controls give the note's counts.

**What the agreement of the two programs shows.** They share the equations (one map F_M, by Lemma M), python-flint and numpy, the phase gauge, the start
values and the task's reading of Theorem A; they differ in space, ρ and code. The overlap of Δ and ω at 13 values of M shows that no coding error in
either moves the zero by more than its radius (10⁻¹⁸ to 10⁻¹⁴): a wrong cut or sign moves ω by 10⁻³ or more. It does not show that the model is the physics's, and
it says nothing about Z, Y0, K or the radii of uniqueness: a wrong bound does not move the center, and the comparison caught only 2 of the 26 faults, both
already caught by the program.

## Anything wrong in the notes

1. A_lemmas_M.md §1 (line 81): `[C\hat E P]` should read `[[C\hat E]P]`. Code and the other notes use that order.
2. A_cut_second.md §9: the `table` command has no `--probe`; the probe has not been part of the documented rows (M ≠ 9 never probed in the note).
3. §7: "x̄, A† 's domain and the norm are S-invariant": A† (a float inverse) is not; only F(Sx) = SF(x), Sx̄ = x̄ and the ball's invariance are used.
4. §5.2 does not say that no window column reaches a block c row, so the weight κ_in in `Bounds.columns` is dead code.
5. §11 says the programs share "the model's equations, python-flint and numpy": also the start values from `conv.py`, and the comparison sees Δ and ω only.
6. Not wrong, but weak: K is 600 times above every sampled value and the c map 65 times, so the stated radii are small by design.

Nothing in the numbers of §9, §10, or the CSV disagrees with a rerun.

## Not done

- M above 25; §12 and §13 of the note (Theorem A, Braaksma); `nk_point.py` and the first program's definitions are not read (Lemma M is shown from the equations).
- Columns at M = 15, 17, 19, 21, 23 (only M = 25 and M ≤ 13); the faulty copies at M = 9 only; far columns above 2200 powers (their bound is algebra, not sampled).
- K is tested at ten points per M (3 and 9): a necessary check, not a proof. The BLAS rounding model measured on OpenBLAS x86-64 only; the author's runs were on arm64 macOS.
- The fault runner's and the M = 25 columns' exit codes were not captured; both printed their full result.
- No raw-data repository push (no credentials).

## Proposed findings row (394 characters)

M = 9 cut system (Theorem A's model, Lemma M): one solution with convergent center series within 6.7×10⁻¹⁸ of the stored center, no other within 3.5×10⁻¹⁰ (1.3×10⁻¹¹ without c); ω/ω∞ = 0.99999944435229691 ± 3.5×10⁻¹⁸. *Certified* (nk_cut_second.py, python-flint, numpy rounding model); reviewed in A_cut_second_review.md: own columns, own Y0, 26 faulty copies. Link to Theorem A is conditional.

## Proposed issue comment

Review of `nk_cut_second.py` / `A_cut_second.md` (branch `wip/i360-cut-second-review`, `proof/A_cut_second_review.md`): the M = 9 claim stands, *certified*.
No error found. Rebuilt M = 1 to 25 from no stored center: `data/nk_cut_second.csv` is byte for byte the same. Lemma M re-derived by exact
rationals with my own recurrences at M = 1, 3, 5, 9 (the certified order is [[CÊ]P], and the other orders are other systems). Own Y0 (python-flint,
integers on 2⁻¹²⁸) equals the program's; own 80-bit columns of I − A†DF (all 1282 block, 1052 window, 138 far columns at M = 9) are all below the printed
bounds (window Y at most 0.885 of them), and DG equals a central difference of the exact F. 26 one-fault copies: 12 are caught by nothing and change
nothing beyond 5×10⁻⁹ relative, 6 only by my checks (`original`, `y0`, `columns`); the comparison with the first program catches 2, which the program catches
itself. Documentation points: A_lemmas_M.md §1 writes `[CÊP]` for [[CÊ]P]; the `table` commands of §9 run without `--probe`; §7 says A† is S-invariant (it is not, and
it is not needed). Not reviewed: §12 (the step to Theorem A).
