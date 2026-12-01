# I1135-mac: Lean 4 proofs of the math paper's results, build and review logs

Machine: Mac (Apple M5, macOS 27.0.1). Lean 4.34.1, Mathlib v4.34.1. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1135

## row6/ (FORMAL.md row 6: Proposition 1 and Lemma B1(M))

Logs of the checks of `lean/DSS/Proposition1.lean` at choptuik-large-d commit d24790ad (branch wip/i1135-lean-paper),
run from `lean/`:

- `build.log`: `lake build DSS`, exit 0.
- `mustfail1135.log`: `lake env lean review/MustFail1135.lean`, exit 1 with 23 errors (13 mutated statements), none
  an unknown name.
- `axioms1135.log`: `lake env lean review/Axioms1135.lean`, exit 0; 218 theorems, 210 on propext, Classical.choice and
  Quot.sound, 8 on propext and Quot.sound.
- `ci_review.log`: main's `lean/review/ci_review.py` (5381c8ca) over every review file, exit 0, every control caught.
- `check_numbers.log`: `check_numbers.py --selftest` after the FORMAL.md edit, exit 0.
- `versions.txt`: the time, commit, toolchain and Mathlib revision.

## row21/ (FORMAL.md row 21: P6 route 3, the tail bound and the head)

- `route3_head_upper.json`: upper ends of H_mu(nu) for odd nu = 3..99 and the beyond-bounds at nu = 101, from
  `lean/tools/export_route3_head.py` (python-flint 0.9.0, FLINT 3.6.0), the input of `lean/DSS/Route3HeadData.lean`.
- `export_route3_head.log`: that run's output (exit 0, 8.9 s).
- `lake_build_DSS.log` (exit 0), `ci_review.log` (exit 0), `MustFail1135b.log` (exit 1, 41 errors, as required),
  `Axioms1135b.log` (74 theorems; propext, Classical.choice, Quot.sound only), `check_numbers_selftest.log` (exit 0):
  the checks of row 21 at choptuik-large-d `wip/i1135-lean-paper` 2e540e6f, 2026-12-01 04:37 UTC.
- `cmu_from_table.py`, `cmu_from_table.log`: C_μ = Σ S w + Cr P from §10.2's rounded table, exactly, with the note's Cr and with Lean's.

## row5/ (FORMAL.md rows 2-5: Proposition 2, row 5 without the connection formula)

Logs of the checks of `lean/DSS/Proposition2.lean` at choptuik-large-d `wip/i1135-lean-paper` 091bc35d (the Lean file
as at 08c2e59f), 2026-12-01 05:51 UTC, run from `lean/`:

- `lake_build_DSS.log`: `lake build DSS`, exit 0.
- `MustFail1135c.log`: `lake env lean review/MustFail1135c.lean`, exit 1 with 61 errors (52 mutated statements, each
  rejected at least once), none an unknown name.
- `Axioms1135c.log`: `lake env lean review/Axioms1135c.lean`, exit 0; 68 theorems, all on propext, Classical.choice and
  Quot.sound.
- `ci_review.log`: `review/ci_review.py` over every review file, exit 0, every control caught.
- `check_numbers_selftest.log`: `check_numbers.py --selftest` after the FORMAL.md edit, exit 0.
- `versions.txt`: the time, commit, toolchain and Mathlib revision.
