# I1098-dh170/d50000: D 50000's ladder record taken into the Delta tables, the checks of that change, and a README proposal

Machine: dh170 (Linux x86-64, i7-7700). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1098

The code branch is `wip/i1098-d50000` at eade05e9 (two commits on main 1e1d6e6c). The record is raw
`I1098-mm5/ladder/D50000/record` (mm5, issue #1098); the tables were rebuilt by `hp/update_delta.py` on a pinned raw tree
(a4f16c63 plus overlays from raw origin/main 02be27a35, plus that record folder, which the edited `hp/pinned_raw.sh` now overlays).

## What changed

- `hp/export_delta_all.py`: DIRECT_DIRS takes `I1098-*/ladder/D*/record`, a line-neutral edit (the err_classes registry cites this
  file by line). The first, two-line version shifted every later line and failed the registry's C3 check with 37 problems
  (`logs/update_delta_run1_FAILED_37_citations.log`).
- `hp/pinned_raw.sh`: the overlay list takes `I1098-mm5/ladder/D50000/record`.
- `hp/data/delta_all.csv`, `delta_err_terms.csv`: one row each, D 50000 (`tables.diff`): Delta 1.6441012394726117959192000451…
  (M 48, err 2.2e-25, err_kind "ladder err_sum"), source `I1098-mm5/ladder/D50000/record/direct_s.jsonl:1`. Every other row of
  every table is unchanged.

## Checks

| check | on the branch (eade05e9) | on main 1e1d6e6c |
|---|---|---|
| `update_delta.py` | exit 0, FAILED: err_classes check, controls, gamma table (12 problems) | the same 12 |
| `err_classes.py check` | exit 1, 12 C3 problems | exit 1, the same 12 DIFFERS lines (diff empty) |
| `err_classes.py controls` | exit 1 | exit 1, output identical |
| `check_numbers.py` | exit 1, 2487 of 2489: README says 25 full solves and a highest D of 20000 | exit 0, 2489 of 2489 |
| `export_delta_all.py RAW --verify` | exit 0, 2539 of 2539 rows equal their sources | |
| `ladder_record_check.py` (record) | 6 checks, 0 failed; control `--err_tail_max=1e-27`: 1 failed | |

The 12 registry problems are citations of `hp/ladder_record.py` lines, which main's patch (dfd35a4b) moved by 10 lines (and by 1
for the err_steps to err_arith terms). They are not caused by this change.

## Proposals, not applied (scratch worktree of the branch head)

- `README_proposal.diff`: README.md lines 18, 93, 522–523 and a new bullet after line 894, with `check_numbers.py` entries for them
  (the 25 → 26 count, the highest D, and a new check of the D 5×10⁴ Delta and its error sum). In the scratch copy: check_numbers
  2491 of 2491 (exit 0), its selftest 2491 of 2491 plus 15 of 15 input mutations rejected. Mutations of the README text (the
  error sum 2.2 → 2.3, the count 26 → 25) each exit 1. Inline-math count unchanged (307). `paper/math/main.tex` line 102 ("by
  full solves to D = 2×10⁴") is not in the diff.
- `err_kinds_c3_fix.diff`: the 12 line numbers of `hp/data/err_kinds.csv`, each found by its anchor text in `hp/ladder_record.py`
  (190 → 200, 160 → 170, 128 → 138, 169 → 179, 171 → 181, 45–51 → 46–52). With it, in the scratch copy: `err_classes.py check`
  exit 0, `controls` exit 0 (control "line" trips C3), the gamma table check exit 0, and the whole `update_delta.py` exit 0 with no
  FAIL (`logs/update_delta_scratch_proposal_and_registry_fix.log`).

## Files

- `PROVENANCE.md`: the old D 50000 row's run, bounds, and the held-minus-full offsets at other D; `held_vs_full.py`,
  `held_vs_full.log` (python with mpmath, `python held_vs_full.py <pinned raw tree>`).
- `tables.diff`: the two table rows. `README_proposal.diff`, `err_kinds_c3_fix.diff`: see above.
- `logs/`: every run named above. `check_numbers_proposal_mutation_count.log` is the second of the two mutations only.
