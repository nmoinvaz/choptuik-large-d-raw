# REPORT: independent review of the zero at M = 9 (#360), proof/A_every_M.md

Written 2026-12-25 04:15 UTC by the review agent. Start 02:01 (start.txt). Worktree `~/w360everyrev`, branch `wip/i360-every-m-review`,
base 3fa9736fb. Nothing was pushed (no credentials); `~/out360everyrev/patches/` holds `git format-patch 3fa9736fb..HEAD`.

## Verdict

**The chain from "the program closes at M = 9" to "S has a simple zero at a*" stands, conditional as proof/A_every_M.md says. I found no error in
the mathematics.** What I found:

| # | finding | kind | where |
|---|---|---|---|
| 1 | "S = 𝔐·J_D with 𝔐 invertible" is lemma 6a's content (injectivity of g ↦ J_D(g)(ξ₁)); M = 9 has no lemma 6a and no continuation of y⁺ to ξ₁ | gap | A_every_M:29–32, A_simple_zero:59–61 |
| 2 | Levinson is listed among the conditions and is not used; u₁ ≤ 1/(16K) and real data (Z⁻ = σZ⁺) are used and not listed | wording | A_every_M:43 |
| 3 | `box --mutate=transcribe` exits 0, not 1 (the fault exists in `old` only) | wrong | A_every_M:129, every_m_compare.py:102 |
| 4 | r_max "7.5×10⁻¹⁰ to 3.3×10⁻¹⁰" contradicts the note's own table (M = 3: 1.1×10⁻⁹) | wrong | A_every_M:51 |
| 5 | `box` enforces the inner inclusion at M ≤ 3 only; "all four balls inside" needs `--require_inner`, which no command gives | wording | every_m_compare.py:171, A_every_M:70–87 |
| 6 | "both programs" at M ≤ 7: only the second's ball is tested against X_c; the first's ω alone | wording | A_every_M:18 |
| 7 | `m9` pairs the fine centre with the stored r_min: a loose gate; the content is 2.7×10⁻²⁴ against a Newton iterate | wording | A_every_M:106–111 |
| 8 | the chart's tilt and Γ change nothing in `box` (centre = p̂ to 7×10⁻⁴³ at M = 5, 3×10⁻⁴⁹ at M = 7) | info | every_m_compare.py:145–153 |

**The missing radius** (step 5): no short argument gives it. The map a ↦ Ŷ(a) has no modulus (Σ|ΔY_j|ρ^j at B₃ + 10⁻⁶ is 1.7×10¹¹ at j = 40 and 7×10⁷³ at
j = 120), and DS(a*) is nonsingular with equilibrated singular values 2.46 down to 1.1×10⁻¹⁹ (condition number 2×10¹⁹; the last four checked by probes
to 1.5×10⁻⁹). The Newton–Kantorovich radius of the quadratic model along the weakest directions is 3×10⁻¹⁹ (B₉, B₇), 4×10⁻¹⁷ (ω), 1×10⁻¹², 4×10⁻¹¹ in the data
(not enclosures). **#360 can close under "or the obstruction named", not under "a certified simple zero at M = 9".**

## Branch's commits

```
6ffad0e1a proof: review A_every_M, the zero at M = 9 and the missing radius
42efd0b36 every_m_second_look: add a second look at the M = 9 zero
```

Files: `proof/A_every_M_review.md` (150 lines), `solver/inner_conv/every_m_second_look.py`, `every_m_review_faults.py`,
`solver/inner_conv/data/every_m_review_{sum,growth,jac,weak,faults}.csv`, `SOFTWARE.md` (folder count, by `make_doc_index.py write`).
Raw output: `~/out360everyrev/raw/I360-everyrev-sprite/` (README first line as AGENTS.md asks); to be copied to the raw-data repository by t5.

## Commands, exit codes, decisive lines

Raw data: `git clone --filter=blob:none --sparse https://github.com/nmoinvaz/choptuik-large-d-raw` (exit 0), `I360-everyM-dh610`, `I360-macm3`.
From `solver/inner_conv`, `R` = `I360-everyM-dh610`:

| command | exit | decisive line |
|---|---|---|
| `every_m_compare.py old --centres $R/fine --csv_in $R/fine/nk_cut_second_fine.csv` | 0 | ALL INSIDE; CSV equal to data/every_m_compare.csv |
| `... box --centres $R/fine --csv_in ...` | 0 | outer: all inside; M = 7 inner ratio 1.42e-07; CSV equal |
| `... box --centres $R/cut2 --csv_in $R/cut2/nk_cut_second.csv` (stored) | 0 | M = 5 inner 4.84e+08 NOT inside; M = 7 2e+15 NOT inside |
| `... box` at `cut2_J100` | 0 | M = 7 inner 893 NOT inside |
| `... m9 --centre $R/fine/centre_M9.json --selection newton_p3_320.json` (also cut2_J130, cut2_S160, cut2) | 0 | SAME ZERO; CSV equal |
| `... programs`; `programs --first_log cut1c_nk_point.log --second_json centre_M9_verify.json` | 0, 0 | PROGRAMS AGREE; |difference| 1.56e-22, radii 2.12e-22; CSVs equal |
| `every_m_fine.py cut2_J130/centre_M9.json ... --S 160 --Jw 200` | 0 | r_min 1.496e-40, Z 0.2831; row byte for byte equal (44 s) |
| author's mutations (`author_mutations.out`): old/box × shift, sign, swap, transcribe; m9 × plant, m7, shift, sign; programs × shift (two forms) | 1 each, but `box transcribe` | box transcribe: exit 0, "outer: all inside" |
| `every_m_review_faults.py --fine $R/fine --stored $R/cut2 ...` | 0 | 19 faults + 7 baselines, all outcomes as predicted; `--mutate baseline`: exit 1 (7 differ) |
| `every_m_second_look.py sum --centre $R/fine/centre_M9.json` | 0 | worst residual 1.39e-37 (limit 1e-30) |
| `... sum --mutate swapcut, oneshot, omega, coef, drop, cswap` | 1 each | residuals 1.41, 0.22, 4.7e-8, 4.6e-16, 6.6e-15, 76.6 |
| `... recur --N 130 --shifts 1e-6 1e-12` | 0 | ok; Σ\|ΔY_j\|ρ^j 7e73 at j = 120 for 1e-6 |
| `... recur --mutate sign`, `shiftw` | 1, 1 | FAIL |
| `... jump --conv` at M = 9, rs 0.004, r0 0.03, arg 3π/4, K 100 | 0 | max \|J\| 1.4e-26 (with balls; later runs keep midpoints) |
| `... jump` rs 0.004, r0 0.008, arg 1.67, K 100: centre / A + 1e-7 | 0 | 2.0e-49 / 1.6e-13; same to 6 digits under rs 0.0035 K 110 step 0.04 |
| `... jac` (29 jumps, three invocations of 9, 9, 9, 2) | 2, 2, 2, 1/0 | S(a*) 2.1e-49; moved \|S\| 1.6e-12 to 3.4e-7 |
| `... jac --fd_only --habs --h 1e-16` (21 jumps) and `--h 1e-20` | 0 | equilibrated σ: 2.459 1.988 2.19e-4 2.00e-4 2.12e-8 1.90e-8 1.73e-12 5.89e-14 1.756e-18 1.147e-19 |
| `... weak --t 1e-16 --nweak 4` (and with rs 0.0035, K 110) | 0 | linear part = σ to 1.5e-9; quadratic 2.5e3 to 8.6e3 |
| `... jac --mutate dupcol`, `floor` (analysis); `--only_s --mutate shift`, `sign` (jumps) | 1 each | Newton step singular; S(a*) not small; 3.7e-12 vs 1.0e-7; 5.08 |
| `wrap_prose.py --since 3fa9736fb`, `proof_status_lint.py`, `check_links.py`, `make_doc_index.py check`, `solver/proof/check_la_sites.py`, `check_csv_makers.py` | 0 each | lints.txt |

## What is not done

- No lateral integration at M = 9 by a certified method (not asked). My jump is midpoint arithmetic at 400 bits; it is not an enclosure.
- The singular values of DS come from one integrator setting for the columns; the probes at other rs, K and step agree to the printed digits, but I did
  not repeat the 21 columns with those settings (the run was stopped to save time; the probes cover the four weakest directions).
- Step 5 route 2 (the inverse of DF_r at small r) is not computed.
- The first program (`nk_point.py`) was not rerun at M = 9; the programs' agreement is the stored Δ (`every_m_compare programs`).
- The criterion floor 1e-21 of `jac` was chosen after the values were seen (stated in the review).
- `hier.py`'s zero was not refined: its 2.7×10⁻²⁴ distance from the centre at M = 9 is far above the 7×10⁻⁴³ (M = 5) and 3×10⁻⁴⁹ (M = 7) of the charts' p̂;
  a refinement of the M = 9 selection to 10⁻⁴⁰ would sharpen the numerical identification.

## Anything wrong in the notes

A_every_M.md:129 (`box transcribe` exit), :51 (r_max range); the diffs are in the review. Also A_every_M:96's M = 9 run time (93 s) is machine-dependent (44 s here).
A_simple_zero:59–61 asserts the equivalence with Theorem A's J_D at an invertible 𝔐 for every S; at M = 9 that is unproved (finding 1).

## Proposed findings row (status *conditional*; 399 characters)

At M = 9 the zero a* of the M-harmonic system (convergent series, two programs, the second reviewed) is an isolated zero of the Stokes jump's fast part, DS(a*) nonsingular, *conditional* on Braaksma's theorem for the system and its doubled system and on B4.P; own sums and jump agree. No radius in the data: the series of every nearby datum diverges; DS(a*) has equilibrated condition number 2×10¹⁹.

## Proposed issue comment (#360)

> Review of proof/A_every_M.md (branch wip/i360-every-m-review, proof/A_every_M_review.md). The chain from the closing program at M = 9 to a simple zero of S stands,
> *conditional* on H1, H1 for the doubled system and B4.P. My own code (python-flint, mpmath; no code of the programs) re-finds it: the centre's series satisfies the
> 9-harmonic equations to 1.4×10⁻³⁷ at five points; the lateral jump is 2×10⁻⁴⁹ at the centre and 10⁻¹² to 10⁻⁷ at data moved by 10⁻⁶; DS(a*) has rank 10 with
> equilibrated singular values 2.5 down to 1.1×10⁻¹⁹. The comparison code's reruns equal the stored CSVs; 19 planted faults, outcomes in the review.
> Not shown, and to be said when closing: (1) no radius of uniqueness in the data at M = 9 (a ↦ Ŷ(a) diverges for every datum off a*; the quadratic model's radius is 3×10⁻¹⁹
> along B₉/B₇, not an enclosure); (2) H1, H1 doubled and B4.P are used, not proved; (3) S is the fast part at one u₁, not Theorem A's jump J_D, which needs lemma 6a (M ≤ 7 only);
> (4) the identification with `hier.py`'s zero is numerical (2.7×10⁻²⁴); (5) 44 odd M below 135 have no run. Close as "obstruction named" at M = 9; M = 7 is Theorem A(7).
> Corrections to A_every_M.md: line 129 (`box --mutate=transcribe` exits 0), line 51 (r_max range), lines 29–32 (𝔐), item 5 (Levinson not used), `--require_inner` in the commands.
