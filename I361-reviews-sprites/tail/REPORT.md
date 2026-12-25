# REPORT: the tail of the mode determinant's monodromy (#361, P13)

Started 2026-12-25 07:27 UTC, finished 09:00 UTC. Branch `wip/i361-modes-tail`, patches in `~/out361tail/patches/`.

## Verdict

**Conditional, and not enough at J = 80.** Beyond power J and harmonic N the monodromy is bounded for every theta (sums of
moduli of the fields, plus the largest eigenvalue of weighted Hermitian parts of the matrices, plus a Schur complement
for the tail). The inequality the winding number needs is (★) of the note §2: ε_hh + ε_ht ε_th/(1 − ε_tt) ≤ δ_budget.

- Solution 2, J = 80, N = 61 (budget 2e-8, the task's number): the left side is **8.7e-4**, 4e4 too large. 4.0e-5 comes from
  the powers beyond 80 (ε_hh² = 4.0e-5, ε_th = 2.1e-6), 8.3e-4 from the harmonics beyond 61.
- It first passes at **J = 112, N = 101: 2.8e-9** (J = 104: 2.7e-8, just above). So a head of 113 powers and 101 harmonics
  would make the count 3 (solution 2) hold, conditional on H1 to H4 of the note and on the head's arithmetic.
- Solution 3 (ρ = 1/45): nothing passes at J ≤ 128. Fields fall by 0.743 per power, so the weight slope is ≤ 0.15; at J = 120
  ε_th = 1.1e-3, ε_hh² = 1.9. J near 200 would be needed, beyond the 130 stored powers.
- The unproved items, besides the head's arithmetic: H2 (the centre's sums of moduli good to 1e-4 relative at every power;
  κ = 1e-3 gives 6.1e-7 at J = 112, κ = 1e-2 gives no bound) and H3 (decay Q = 0.70 beyond the stored powers; Q = 0.72 changes
  nothing to 3 digits). H3 is a hypothesis about the true solution, not shown.

## Commits (4, base 5536c82bf)

    be5b51253 mode_tail: comparison-matrix draft for the tail of the monodromy (#361)      (superseded approach, kept in history)
    e11e21dab mode_tail: weighted log-norm bounds of the tail, planted checks
    8a802b744 mode_tail: bounds for solution 2 and 3, check, measured blocks, CSV
    536fd622c proof: bound the tail of the modes' monodromy beyond the kept powers (#361)

Files: `proof/A_all_modes_tail.md` (170 lines), `solver/inner_conv/mode_tail.py`, `solver/inner_conv/data/mode_tail.csv` (54 rows),
`notes/README.md` and `SOFTWARE.md` (regenerated index). mode_second.py and its note are not edited.

## What the forecast got right and wrong (`forecast.md`)

First forecast (sums of moduli with a comparison matrix): the growth e^55 against the true e^8.4; wrong by 1e20 or more. A
second try with the actual fields' sums gave e^38. Only weighted log norms of the actual matrices work (∫μ = 8.7 against
the true |M| = 4443 = e^8.4). Production forecast: "(★) below 2e-8 first at J about 104 to 112 for N = inf; N ≥ 101": right
(2.7e-8 at 104, 2.4e-9 at 112; N = 101 needed).

## Commands (from `~/w361tail`, OMP_NUM_THREADS=1, all under `nice -n 10`)

| command | exit | decisive line |
|---|---|---|
| `mode_tail.py selftest` | 0 | planted 1: e^I = 4.266246e3 = \|exp(πA)\|; planted 3: 3.76 ≤ 14.6 |
| `selftest --mutate=halve` | 1 | log norms halved: bound below the true norm |
| `selftest --mutate=noschur` | 1 | planted 3: bound 1.00 against 3.76 |
| `mode_tail.py /tmp/c2.json check` | 0 | h←k and k←h ratios 1.000, h←h 0.52, no entry above |
| `check --mutate=nosuper` | 1 | 40 entries above the bound |
| `check --mutate=halve` | 1 | h←k halved: entries above the bound |
| `mode_second.py /tmp/c2.json blocks --J=80 --N=80 --K=40 --direct=1 --out=blocks/` | 0 | \|M_th\| = 8.1e-5, 3.6e-6, 1.6e-7, 6.6e-9 at J₀ = 40..64 |
| `mode_tail.py CENTER measured --measured=blocks/blocks_J80.json --Js=J0` (4 runs) | 0, 0, 0, 0 | bound above measured by 3e2 to 7e6 |
| `mode_tail.py CENTER bound --Js=96,104,112,120 --Ns=inf,81,101,121 --nth=1200 --JM=128 --af=0.3 --B=0.4` (4 runs) | 0 | J = 112, N = 101: (★) 2.8e-9 |
| the same, `--Js=80` and `--Js=88`, `--Ns=inf,61,71,81,91,101,121` | 0 | J = 80, N = 61: 8.7e-4 |
| sensitivity, J = 112: `--q=0.72`, `--kappa=1e-6`, `--kappa=1e-3`, `--kappa=1e-2` | 0 | 2.8e-9, 1.9e-9, 6.1e-7, no bound |
| solution 3, `--q=0.75`, (a_f, B) = (0.25, 0.4), (0.15, 0.2), (0.2, 0.15), J = 104 and 120 | 0 | nothing passes |
| `mode_tail.py merge data/mode_tail.csv RUN.csv...` | 0 | 54 rows |
| `wrap_prose.py --since 5536c82bf`, `proof_status_lint.py`, `check_links.py`, `make_doc_index.py check`, `check_csv_makers.py`, `solver/proof/check_la_sites.py` | 0 each | |

The `bound` command exits 0 whether or not (★) passes (it reports); the pass/fail is in the printed lines and the CSV.
`/tmp/c2.json` and `/tmp/c3.json` are copies of `centre_36_m131.json` and `I361-modesdd-surface/center/s3.json`.
Raw logs: `~/out361tail/logs/`. Not pushed to the raw-data repository (no credentials); t5 copies `~/out361tail/`.

## What is not done

- A second implementation of the tail bound, and a review by an agent that has not seen the work.
- Solution 1 (the first centre is not in `~/in361b`), and the 80-bit head at J = 112, N = 101; so δ_budget for solution 2 is
  the task's 2e-8, not computed.
- Rigor of H2 and H3: nothing certifies them for solutions 2 and 3. The weighted norm enclosures of A_all.md §6 exist for
  solution 1 only.
- ε_hh² is 17 times ε_th; a better pairing of the two profiles might gain a factor. a_f = 0.35 was not run (slope limit 0.377).
- `bound` uses the stored fields' float64 values from `mode_second.fld` (shared code with the head's program).
- The 4-process cap was met; one early batch ran with thread oversubscription (load 32) and was killed and rerun at one
  BLAS thread, which cost about 30 minutes. A shell variable error lost another 10.

## Anything wrong in the notes

- A_all_modes_second.md §7 item 1 quotes blocks 2.4e-8 … 7.6e-19 (first centre). For the second centre my `blocks` run gives
  |M_ht| = 3.2e-4, 7.0e-7, 9.8e-10, 9.7e-13 and |M_th| = 8.2e-5, 3.6e-6, 1.6e-7, 6.6e-9 at J₀ = 40, 48, 56, 64, and the program's own
  bound on them is 5.4e-7: values below that are unresolved. The text says "tail-from-head 7.4e-8 … 2.4e-13" as if one centre; check.
- §7 item 1 says the cut "is harmless"; for solution 2 at J = 80 the cut in powers alone is 4e4 above the margin by this bound,
  while the measured blocks are small: the bound is loose by about 4e4 (ε_th against |M_th|), not a sign of a failure.
- The 1.7e-8 allowance for harmonics beyond 70 (§5) is 'read from the outer band'; here N = 61 for solution 2 costs 8.3e-4 and
  N = 101 costs 3.9e-10, a very steep dependence the band reading does not show.
- Text changes are listed in the note's §9 (not made).

## Proposed findings row (400 characters)

F1004 | P13 | *Conditional*: the part of the D = ∞ mode monodromy beyond power J and harmonic N is bounded for every θ (weighted log norm, `mode_tail.py`). Solution 2 needs J ≥ 112 and N ≥ 101 for (★) ≤ 2e-8 (2.8e-9; J = 80, N = 61 gives 8.7e-4); solution 3 passes nowhere at J ≤ 128. Rests on H2 (data 1e-4 relative), H3 (decay 0.70) and the head's arithmetic. | proof/A_all_modes_tail.md

## Proposed issue comment

#361 P13, the tail of the mode determinant (branch `wip/i361-modes-tail`, `proof/A_all_modes_tail.md`, 4 commits).

The part of the monodromy beyond power J and harmonic N is now bounded for every θ, by sums of moduli of the fields and
weighted log norms of the exact block with a Schur step for the tail. *Conditional* on: the centre's sums of moduli good to
1e-4 relative at every power (H2), the decay of the fields beyond the stored powers (H3), and the head's arithmetic.
Solution 2: at J = 80, N = 61 the left side of (★) is 8.7e-4 against a margin of about 2e-8; it passes first at J = 112,
N = 101 (2.8e-9). The bound is above every measured block, by 3e2 to 7e6. Solution 3 passes nowhere at J ≤ 128. Next: a head at
J = 112, N = 101 for solution 2 in 80-bit, and an independent review of the tail bound and of H2 and H3.
