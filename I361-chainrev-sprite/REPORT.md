# REPORT: review of --chain (nk_point.py, 7ae929694) and A_all_truncation.md 9.3 (#361, P2)

Worktree `~/w361chainrev`, branch `wip/i361-chain-review` from b7898007a. Started 2026-12-24 20:51 UTC (`start.txt`).

## Verdict

**The claim stands for M = 3, 5 and 7, with the three changes as written.** No wrong bound; no ratio above 1.
Matrices formed in 256 bits (python-flint, my own code) against the float64 ones, 48 columns each at M = 3, 5, 7, three
weight sets (the real ones of `bounds`, unit, random): largest true error / program's bound 1.60×10⁻⁴ (M = 3),
1.50×10⁻⁴ (M = 5), 1.37×10⁻⁴ (M = 7). The bound is loose by 6 000 to 9 000.

Without the changes (M = 5): no `--chain` does not close (errors 9.4, Z = 9.78); change 3 alone left out does not close
(radius 3.2×10⁻¹¹, Z + Cr = 5327); change 2 left out still closes (w column 0.46 against Z = 0.7739). Changes 1 and 3 are
needed; change 2 is a sharpening.

Findings, ranked (none is a wrong bound; two are gaps):

1. gap, code: `--chain=0` switches the option on (`"chain" in kw`). First solution, M = 7: `--chain=0` and `--chain=1`
   give identical lines, different from no flag. Diff in the review §3, tested.
2. gap, test: `rounding_check.py` passes (exit 0) with `--mutate=gam_drop` and `--mutate=wt_one`, so "rounding_check.py is
   what tests that bound" is not so. The smallest test (charge check, 5 lines) is in the review §5, tested: exit 0, and
   exit 1 for `gam_drop`, `wt_one`, `gam`.
3. gap, argument: the proof of `gamma()` is one sentence. The counts (step depth len(v) + 2m + 4, room 1.5; after the
   steps room 16) and the rounding of ρ, w, b, a are not written. They hold with room (Part A, B).
4. to 7. wording: third solution's printed error 6.2×10² is 92% the constant 10⁻¹³ of `errf` (the matrices' bound is 41,
   so the conclusion stands); 4.1×10⁻⁴ and 410 reproduce as 3.9×10⁻⁴ and 391; Δ_err 9.34→9.35×10⁻¹⁹ (M = 5), 7.61→7.79
   (M = 3); "three minutes" is 71 s; "their ω/ω∞ are" are midpoints of the boxes; "625" is 624.2; Z is the `high`
   column, so `gam_drop` and `wt_one` leave Z unchanged.

## Commits (`~/out361chainrev/patches/`, 4 patches)

    c… chain_review_check.py: independent 256-bit check of the --chain bounds
    …  chain_review_check.py: wiring check runs bounds twice, keeps w
    …  chain_review_check.py: part D tolerance scaled to Z
    …  proof: A_all_truncation_chain_review.md, review of --chain and 9.3        (189 lines; SOFTWARE.md's folder list)

(`git log b7898007a..HEAD` has the hashes; the history was rewritten once to shorten two titles to ≤ 72 characters.)
`forecast.md` (with its scoring) is in `~/out361chainrev/`, not in the repository; no run took longer than 5 minutes.

## Commands (all from `solver/inner_conv`, logs in `~/out361chainrev/run/`)

| command | exit | decisive line |
|---|---|---|
| `conv.py zero second 70 0.0278889 5` (M = 3: 0.029529, 3; M = 7: …5,7) | 0 | `conv5.log` |
| `nk_point.py START inf 125 5 --Jc=175 --Mc=5 --cut=5 --M2=5 --chain=1 --rho=1/36 --goal=1e-28 --dN=160 --d1=70` | 0 | CLOSES, Z 0.7739, 2.5e-18, Δ 1.490419064908381678 ± 9.35e-19, 61 s |
| the same, M = 3 (`inf 150 3 --Jc=200 … --rho=1/34 --dN=180`) | 0 | CLOSES, Z 0.7646, 1.6e-18, Δ …988900 ± 7.79e-19, 56 s, 97 MB |
| the same, M = 7 (`inf 125 7 --Jc=175 --Mc=7 --cut=7 --M2=7`) | 0 | CLOSES, Z 0.8948, 9.3e-18, Δ 1.49755626780782508 ± 7.20e-18, 90 s, 157 MB |
| `rounding_check.py START 1/36 14 5 5 --cut=5` | 0 | PASS, 3.908e-04 |
| the same with `--mutate=gam` | 1 | FAIL, 3.908e+02 |
| the same with `--mutate=gam_drop`, and with `--mutate=wt_one` | 0, 0 | PASS, 3.908e-04 (not caught) |
| M = 5 closing with `--mutate=gam_drop`; with `wt_one` | 0, 0 | CLOSES, Z 0.7739, Z + Cr 0.7743 |
| M = 5 closing with `--mutate=shift`; with `--mutate=inverse` | 1, 1 | Z + Cr = inf; 2.4153 |
| M = 5 closing without `--chain`; with change 3 removed (patched copy); with change 2 removed | 1, 1, 0 | Z 9.7830, errors 9.4; Z + Cr 5326.975; CLOSES |
| `trunc_cut_table.py LOGS out.csv --against=data/theorem_A_frequencies_second.csv` (my logs of M = 3, 5) | 0 | agree, agree |
| the same with `--mutate=unit` | 1 | DIFFER, DIFFER |
| first solution M = 7, `nk_point.py START inf 60 7 --Jc=130 --Mc=7 --cut=7 --M2=16 --rho=41/1024 --goal=1e-20`, old file against new | 0 | `diff` empty, 7 lines |
| the same with `--chain=0`, and with `--chain=1` | 0, 0 | identical to each other, errors 6.2e-06, Z 0.6853; no flag: 8.4e-05, 0.6854 |
| the new file with the proposed flag diff and `--chain=0` | 0 | `diff` against the old file empty |
| third solution, M = 3, ρ = 1/38, J = 180, J_c = 230, dN = 180 | 1 | DOES NOT CLOSE, Z 624.2, errors 6.2e+02, ‖X′A‖ 2.0e11 |
| `chain_review_check.py c5.json 1/36 125 5 5 --Jc=175 --Mc=5 --dN=160 --d1=70` (M = 3: c3, 1/34, 150; M = 7: c7, 125) | 0, 0, 0 | PASS, 150 s, 126 s, 214 s |
| `chain_review_check.py c_third.json 1/38 180 3 3 … --only=D` | 0 | PASS; the largest charge (gamma × chain) 41.27 |
| `chain_review_check.py … --mutate=bound_div`, `gam_small`, `ref_shift`, `v_flip`, `chain_flat`, `gam_drop`, `wt_one` | 1 each | FAIL (B, A, B, B, C+D, D, D) |
| `wrap_prose.py --since b7898007a`, `proof_status_lint.py`, `check_links.py`, `make_doc_index.py check`, `check_la_sites.py`, `check_csv_makers.py` | 0, 0, 0, 0, 0, 0 | all pass (`wrap_prose` 0 of 219 files gained long lines; `check_links` 0 broken; `check_la_sites` 0 left) |

My own scratch checks (not in the repository, `scratch/`): `c3_scalar.py`, 200 random scalar cases of change 3: the
difference of c for a perturbation Ee of E is at most 0.33 of (ρ/2)e^(2x)Ee, the tail at most 0.002 of the weighted bound.

## What shares what (independence)

`chain_review_check.py` shares with the program: the float64 fields (`Matrices.f`) and the centre, via `Point`; it tests
`Matrices.V`, `weighted`, `gamma`, `bounds`. It shares no code with `sweep`, `propagate`, `weighted` or `gamma`: the exact
matrices are formed again in python-flint at 256 bits from the equations dK = A(Z δc + c δZ) etc., b and a exact; the
chain on moduli is rewritten in numpy; the count of rounding is my own (Higham's standard model). It does not read the
program's `Norms` except in Part D (wiring). Both read the same equations, so an error in the equations themselves is
not found by it (9.2 and A_all.md check those).

## Not done

- `rounding_check.py` at M = 3 and 7; change 2 left out at M = 3 and 7 (M = 5 only).
- The constant 10⁻¹³ in `errf` (72 to 92% of the printed "errors") is not derived. My check shows that the rounded inputs
  (ρ, b, a) are 10⁻⁴ of `gamma` and so below it, nothing more.
- The M = 5 closing's peak memory (M = 3: 97 MB, M = 7: 157 MB).
- The third solution in more than double precision: a run of hours, not for this machine. `errV` there is 41, so even
  the tighter count (15 times) leaves 2.7.

## Anything wrong in the notes

- 9.3: "`rounding_check.py` is what tests that bound" (finding 2); "off by default" and the flag (finding 1); 4.1×10⁻⁴ and
  410 (3.9×10⁻⁴ and 391 here); Δ_err of M = 3 and 5; "three minutes"; "Their ω/ω∞ are …"; "Z = 625"; the third
  solution's J_c and dN are not given. "Not reviewed" stands above 9.3 and should point to the review.
- The comment at the end of the `c.e +=` line of `cut_exponential` is 252 characters on one line; it is right.
- The docstring of `gamma` says "(g/RISE)((1 + RISE)^p − 1)"; the code uses 1.01·g4/RISE for the second term and 12 g4
  for the first. Same thing, two roundings of the slack.

## Proposed findings row (≤ 400 characters)

`nk_point.py --cut=M --chain=1`, second solution at M = 3, 5, 7: the matrices' rounding bound (gamma × chain on moduli, each
step raised by 1.5) holds against 256-bit matrices in 48 columns each (largest error/bound 1.6e-4), so the closings of
9.3 stand. Changes 1 and 3 are needed, 2 is not. `--chain=0` turns the option on; rounding_check misses gam_drop and
wt_one. Status: *numerical evidence* (the check), *certified* (the closings).

## Proposed issue comment

Review of `--chain` and 9.3 (branch `wip/i361-chain-review`, `proof/A_all_truncation_chain_review.md`): the claim stands
for M = 3, 5, 7. I derived the three bounds myself and found no error (the convexity step holds for every p separately; the
remainder of E is counted once). I reran the closings (Z 0.7646, 0.7739, 0.8948) and formed 48 columns of V in 256 bits
at each M: the true rounding error is at most 1.6×10⁻⁴ of the program's bound. Two gaps: `--chain=0` switches the option on
(`"chain" in kw`), and `rounding_check.py` exits 0 with `--mutate=gam_drop` and `--mutate=wt_one`, so it does not test that
`bounds` uses the bound; a 5-line charge check fixes that and is in the review. The rest is wording (4.1×10⁻⁴ is 3.9×10⁻⁴
here, "their ω/ω∞" are box midpoints, the third solution's error is 92% the constant 10⁻¹³).
