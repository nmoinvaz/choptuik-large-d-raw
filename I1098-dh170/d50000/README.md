# I1098-dh170/d50000: D 50000's ladder record taken into the Delta tables, the checks of that change, and a README proposal

Machine: dh170 (Linux x86-64, i7-7700). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1098

The code branch is `wip/i1098-d50000` at 08b1fa3f: three commits on main ed75ba21 (the first push, eade05e9, was two commits
on 1e1d6e6c). The record is raw `I1098-mm5/ladder/D50000/record` (mm5, issue #1098); the tables were rebuilt by
`hp/update_delta.py` on a pinned raw tree (a4f16c63 plus overlays from raw origin/main 02be27a35, plus that record folder, which
the edited `hp/pinned_raw.sh` now overlays).

## Commits

| commit | change |
|---|---|
| 535db782 | `hp/data/err_kinds.csv`: the 12 line numbers of the registry's `ladder_record.py` citations, each found again by its anchor text (190 → 200, 160 → 170, 128 → 138, 169 → 179, 171 → 181, 45–51 → 46–52). main's err_classes check failed on these since dfd35a4b |
| 99b6f5db | `hp/export_delta_all.py`: DIRECT_DIRS takes `I1098-*/ladder/D*/record` (line-neutral: the registry cites the file by line); `hp/pinned_raw.sh`: the overlay list takes `I1098-mm5/ladder/D50000/record` |
| 08b1fa3f | one row each in `hp/data/delta_all.csv` and `delta_err_terms.csv`, D 50000 (`tables.diff`): Delta 1.6441012394726117959192000451… (M 48, err 2.2e-25, err_kind "ladder err_sum"), source `I1098-mm5/ladder/D50000/record/direct_s.jsonl:1`. Every other row of every table is unchanged |

The first version of the table commit, with a two-line DIRECT_DIRS, shifted every later line and failed the registry's C3
check with 37 problems (`logs/update_delta_run1_FAILED_37_citations.log`).

## Checks on 08b1fa3f

| check | result |
|---|---|
| `update_delta.py` (all steps) | exit 0, no FAIL, every table "0 new, 0 changed, 0 gone" (`logs/update_delta_rebased_head_08b1fa3f.log`) |
| `err_classes.py check`, `controls`, `check --table=data/gamma_all.csv` | exit 0, exit 0, exit 0 |
| `export_delta_all.py RAW --verify` | exit 0, 2539 of 2539 rows equal their sources |
| `ladder_record_check.py` on the record | 6 checks, 0 failed; control `--err_tail_max=1e-27`: 1 failed |
| `check_numbers.py` | exit 1, 2499 of 2501: "full solves with an error sum" computed 26 against the README's 25, "their highest D" 50000 against 20000. These two are the README numbers the proposal below changes |

Before the registry fix, `err_classes.py check` failed with the same 12 DIFFERS lines on clean main 1e1d6e6c and on the first
branch head (`logs/err_classes_*_main_1e1d6e6c.log`, `*_branch.log`).

## Proposals, not applied (a scratch worktree of the head, on main ed75ba21)

- `README_proposal.diff`: README.md lines 18, 93, 522–523, 894 and a new bullet after the "All 22 solves" bullet (the D 5×10⁴
  Δ and error sum; the error sums at D 10⁴, 2×10⁴ and 5×10⁴ are first-order estimates, not bounds, with no cross-check term),
  and the matching `check_numbers.py` entries (the count 25 → 26, the highest D, the D 5×10⁴ Δ and error sum, and the paper
  phrases). The README's line 875 of the earlier version is line 894 now.
- `paper_proposal.diff`: `paper/physics/main.tex:389` "reach from $D = 250$ to $2\times10^4$" and `paper/math/main.tex:102`
  "by full solves to $D = 2\times10^4$" both read $5\times10^4$. The far-points paragraph of the physics paper (lines 401–407)
  names the solves at D = 10⁴ and 2×10⁴ and does not name D = 5×10⁴; the README bullet's sentence can be added there.
- In the scratch copy: `check_numbers.py` 2503 of 2503 (exit 0); `--selftest` 2503 of 2503 reject a shifted value, 15 of 15 input
  mutations rejected; `mut_readme.py` (log `mut_readme.log`) changes six quoted phrases (the error sum 2.2 → 2.3, the Δ's last
  digit, the count 26 → 25, the wrapped "and 2.2×10⁻²⁵ at D = 5×10⁴", and the two paper phrases back to 2×10⁴) and each fails
  `full_solves`, with the unmutated control passing. The inline-math count stays 307 (`solver/simplify_math.py`).
- `FINDINGS_SENTENCE.md`: one sentence with its sources on the held-to-full pattern, for the findings log.

## Files

- `PROVENANCE.md`: the old D 50000 row's run, bounds, and the held-minus-full offsets at other D (D 2828 listed as unexplained);
  `held_vs_full.py`, `held_vs_full.log` (python with mpmath, `python held_vs_full.py <pinned raw tree>`).
- `tables.diff`: the two table rows. `README_proposal.diff`, `paper_proposal.diff`, `err_kinds_c3_fix.diff` (the registry fix as
  committed in 535db782): see above.
- `logs/`: every run named above, with the first-push logs (eade05e9) kept under their old names.
