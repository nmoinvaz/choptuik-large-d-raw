# I1158-dh370: before and after logs of the certificate guards' review items, and a step-5 rerun at the branch head

Machine: dh370-fedora (Fedora, i7-8700). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1158

Branch `wip/i1158-guards` of nmoinvaz/choptuik-large-d, from origin/main 3b0f778e. Python 3.14.10, numpy 2.5.4, python-flint 0.9.0,
FLINT 3.6.0. Times are UTC, 2026-12-03.

"Before" is the mutated input run against the code of the commit's parent: it passes silently or is masked. "After" is the same
input at the commit: the guard or refusal catches it. The controls are in `solver/proof/fixed_point_guards.sh` (`ONLY=<regex of
labels>` runs a subset) and `lohner_guard_check.py`.

| item | commit | before | after |
|---|---|---|---|
| 1 `b7_adjoint.AdjLohner.step` guards the centre | 72b10cec | `before_1.log` | `after_1.log`, `b7_adjoint_after_1.log`, `b7_adjoint_point_after_1.json` |
| 2 `orders_problem` counts an unrecorded run | 8a131628 | `before_2.log` | `after_2.log` |
| 3 `--load-B` refuses a B without `lohner_order` | bc09120e | `before_3.log`, `before_3_keyless.json`, `before_3_mutations_M.log` | `after_3.log`, `after_3_mutations_M.log` |
| 4 a firing Lohner guard is not swap's expected failure | 6bd7d5dc | `before_4.log` | `after_4.log` |
| 5 guard 3: G0's angle from `lemma6b1_cover`, h by an exact bound | 4497c2c9 | `before_5.log` | `after_5.log` |
| 6 `c1check`'s tolerance scales with h (#1081 item 2) | ba59bd7a | `before_6.log` | `after_6.log`, `after_6_nov_exc1.log`, `after_6_nov_exc2.log` |

Item 1 also: `b7_adjoint_head.log` and `b7_adjoint_point_head.json` are the adjoint run at the parent, which equals the run at the
commit (the guard changes no bits). Both differ from the stored `solver/proof/b7_adjoint_point.json` of 2026-10-23 (state radius
9.145e-12 stored, 9.041e-12 here; 196 steps in both). Not investigated.

Item 6 runs on the stored C^1 rays of the excited zeros (raw `I1079-macm3/h2/lemma6b1_runs_M3_exc1` and `_exc2`), at h = 1e-11.

## Full guards run

`after_all_guards.log`: `fixed_point_guards.sh` unfiltered at ba59bd7a, every control as expected, exit 0 (started 21:36). RAW was
a directory of links to `I103-macm3`, `I184-macm3` and `I1079-macm3` of the raw-data repository at origin/main e095a3298.

## Step-5 rerun, `step5/`

Commit under test ba59bd7a (`git archive`, see `step5/README.md`). Steps rerun with `step5_run.py`, 21:36 to 21:59:

- stage 2 (`step5_run_stage2.log`, 19 of 19 as expected, jobs 4): `cover_M3_ray`, `cover_M3_row0` to `row11`, `cover_M3_check`,
  `cover_M3_c1check`, `cover_M3_c1check_nov`, `jump_M3`, `jump_M3_partial`, `jump_M3_coords`.
- stage 3 (`step5_run_stage3.log`, 9 of 9 as expected, jobs 3): `jump_M5`, `jump_M5_partial`, `jump_M5_coords`, `jump_M5_swap`,
  `cover_M5_check`, `cover_M5_drop`, `cover_M5_g0`, `cover_M5_c1check`, `cover_M5_c1check_nov`.

Not rerun: `cover_M5_ray` and `cover_M5_row0` to `row17` (about 2.3 h; the diff does not touch `ray_run_c1`, `row_run` or what they call
in `lemma6b1_cover_M.py`) and every other step. The folder was seeded from `I1159-dh370/step5-F3` (commit 2ab9d5f4) without the
rerun steps' rows, outputs and logs, so the other steps' outputs and logs in it are F3's copies, and a rerun step reads its upstream
outputs from them.

Comparison with F3, `step5_compare.py compare --stage=N --sha=1f1945fa8089f4b1 I1159-dh370/step5-F3 I1158-dh370/step5`
(`step5_compare_stage2.log`, `step5_compare_stage3.log`):

| stage | JSON leaves compared | leaves that differ | problems |
|---|---|---|---|
| 2 | 46212 | 0 | 1: `step_logs/cover_M3_check.log` |
| 3 | 113791 | 0 | 2: `step_logs/cover_M5_check.log`, `cover_M5_drop.log` |

Each problem is the one new line of `check`, `Lohner order: 12, N of N runs record it` for `Lohner order: ray.json 12, the rows' agree
(ORDER = 12)` (item 2). No certificate output changed; the `c1check` logs (item 6), the jump logs and `cover_M5_g0.log` are equal.
