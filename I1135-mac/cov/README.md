# I1135-mac/cov: ci_review.py's coverage rule, every theorem printed and broken or listed (#1135)

Machine: Nathan's Mac (Apple M5, macOS 27.0.1). Lean v4.34.1, Mathlib v4.34.1 (d13f23b7), LEAN_NUM_THREADS=2,
nice 10. ci_review.py and the Python checks ran with Homebrew Python 3.14.5, check_numbers.py with venv-314 (3.14.7).

Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1135 (scope: `scope.md`, posted as issuecomment-7381413933)

Branch: wip/i1135-cov3 (338b16b7), three commits on main 0e141d6a. Its `lean/` tree is the one these runs used
(wip/i1135-cov2 28fd3396 on b5526afd, and wip/i1135-cov 94071388 before it, hold the same `lean/` tree).

## What the branch adds

- `lean/review/Theorems.lean` prints Lean's own list of the library's theorems: every theorem of a `DSS` module with a
  source range, without internal details and structure fields, so without the declarations Lean generates (`mk.inj`,
  `eq_def`, ...). 2679 theorems, none private (`theorems.out`).
- `lean/review/Axioms1135cov.lean` prints the 40 theorems that no Axioms file printed (`survey/notprinted.txt`); each
  depends on propext, Classical.choice and Quot.sound only (`ax_cov.log`).
- `lean/review/coverage.txt` lists 21 breaks named otherwise with their targets, one name that says control on a true
  lemma (`DSS.DarbouxH.control_of`), and the 397 theorems that no MustFail file breaks, each with a tag for its row.
- `lean/review/ci_review.py` fails unless every listed theorem is printed by an Axioms file and, unless it is a
  control, broken by a MustFail file or listed in coverage.txt; a list line that names no theorem or a covered one
  fails too, so the list only shrinks. Eight planted faults must each be caught.

## Runs

| run | command (from `lean/`) | exit | result |
|---|---|---|---|
| ci_review | `python3 review/ci_review.py` (`ci_review.log`, 14:33–15:01 UTC) | 0 | 120 files PASS, coverage of 2679 theorems PASS, 261 of 261 controls caught (8 of them the coverage controls) |
| check_numbers | `python3 check_numbers.py --selftest` from the root (`check_numbers.log`) | 0 | 2364 of 2364 pass; selftest 2364 of 2364 reject a shifted value |
| Lean's declarations | `indep/run_indep.sh` (`indep/run_indep.log`, 14:33–14:55 UTC) | 1 each, as a MustFail file must | 68 files, `DECL` lines in `indep/<file>.out` |
| independent compare | `python3 scratch1135/cov/indep/compare.py` (`indep/compare.log`) | 0 | part 1: no theorem Lean declares is missed by the parser; 4 parsed breaks Lean did not add; part 2: 21 of 21 mapped breaks closest to their target |
| its control | `compare.py --mutate=shift` (`indep/compare_shift.log`) | 1 | 19 of 21 shifted targets fail; the 2 that pass are Krawczyk checks alone in their module (below) |
| first compare | (`indep/compare_v1.log`) | 1, then a KeyError | controls among the candidates; a break Lean did not add crashed it |
| per break | `bash scratch1135/cov/indep/run_perbreak.sh` (`indep/perbreak_cov.log`) | 63 files 0, 5 files 1 | the 5 are below |
| its control | errors of zd's first break dropped (`indep/perbreak_open_drop.log`) | 1 | the break without an error is named |

`indep/perbreak_all.log` is an earlier run of the unpatched script (`b6p/final/perbreak_zv.py`), which stops on the
`noncomputable section` that zd, ze, zf, zp and zq leave open at the end of the file (legal in Lean);
`indep/perbreak_cov.py` allows an open section, not an open namespace (`indep/perbreak_open.log`: the five exit 0).

## The independent check and what it shares

Part 1 runs each MustFail file through Lean with `indep/tail.lean` appended, an `#eval` that prints every theorem the
file added, and compares that list with the names `ci_review.break_targets` parses from the source. Part 2 diffs each
break's statement (from Lean's line) against its target's (from Theorems.lean's line) with difflib, among the
theorems of the target's module that are not controls. Controls are left out because no break may target one, and a
control restates its break's mutated statement under a negation, so it is closer than the true theorem by
construction: the first run failed wrongCentre and wrongRowGp on centre_rows_control and hasDerivAt_rowGp_control.
This changes the candidate set, not a threshold.

Shared with ci_review: the MustFail files, Theorems.lean's list and coverage.txt's target lines. Not shared: part 1
takes the names from Lean, not from a parser; part 2 does not use the `wrong_` rule for the 21 mapped breaks. Over the
2013 breaks mapped by the `wrong_` rule, 1988 have their target as the closest statement; the 25 others are listed in
`indep/wrong_rule_misses.txt` (reported, not judged; the five worst read by hand are mutations that resemble a
sibling, such as an order reversed).

`indep/handcheck.txt`: MustFail.lean and MustFail1130.lean name their breaks without `wrong_`, so the per-break
script does not read them; by hand, each of their 3 and 5 errors lies in the proof of a distinct break. The three
Krawczyk checks are each the only theorem of their module, so part 2 cannot tell them apart; their breaks name
M1capd, M3cert and M5cert in their statements.

## Breaks that do not meet the review rules

| file | break | its only errors | its target |
|---|---|---|---|
| MustFail1135d (row 5) | `DSS.Proposition2.wrong_wrV_continuousAt` | a deterministic timeout at `isDefEq` (165:0); Lean does not add it | `wrV_continuousAt` |
| MustFail1135zc | `DSS.Route3Split.wrong_sum4_comm` | in its statement: `Fintype (?m p)` stuck, since `G k p p r` leaves `q` untyped; Lean does not add it | `sum4_comm` |
| MustFail1135o (row 14) | `DSS.LemmaB8.wrong_lemmaB81` | invalidField `Real.le.le` (3 errors) | `lemmaB81` |
| MustFail1135o (row 14) | `DSS.LemmaB8.wrong_lemmaB81_log` | invalidField `Real.le.le` (3 errors) | `lemmaB81_log` |

ci_review judges a MustFail file as a whole (its error count, no unknown-name error, no error cap), so it passes these;
its unknown-name rule does not match invalidField, which occurs in 9 files, mostly in breaks with other errors. Their
four targets count as broken in the coverage rule. `wrong_mem_Ev_neg` (za) and `wrong_mem_Od_neg` (zg) are also absent
from Lean's list, but they fail in their proofs and the kernel then rejects them ("declaration has metavariables"),
which meets the rules.

## Files

- `scope.md`: the posted scope. `ci_review.log`, `check_numbers.log`, `theorems.out` (Theorems.lean's output),
  `ax_cov.log` (Axioms1135cov.lean's output).
- `survey/`: the survey that found the 40 unprinted and 397 unbroken theorems (`Enum.lean`, `enum.out`, `cov.py`,
  `notprinted.txt`, `notbroken.txt`), the harness that developed the parser before ci_review had the printed names
  (`dev.py`, `dev_errs.txt`, empty) and the 21 target lines (`targets.txt`).
- `indep/`: `tail.lean`, `run_indep.sh`, `run_indep.log`, the 68 `<file>.out`, `compare.py` and its logs,
  `wrong_rule_misses.txt`, `perbreak_cov.py`, `run_perbreak.sh` and their logs, `MustFail1135zd_drop.out` (the
  control's input), `handcheck.txt`.
