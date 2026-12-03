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
9.041e-12 stored, 9.145e-12 here; 196 steps in both). The cause is under "b7_adjoint_point.json bisect" below.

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

## Item 3, the stored pilot B (`pilot_B*/`)

Question: did the run that made `solver/proof/lemmas_M_runs/lemma6a_pilot_M3_B.json` use `LOHNER_ORDER` 24, and does a rerun of its
command reproduce the file apart from the key? No record gives the order: the file has no key, the documented command
(`lemma6_jump_M.py --M=3 --pilot=1e-10 --save-B=...`) sets no `LOHNER_ORDER`, and the code default is 24. The rerun does not
reproduce the file, so the key is not inserted and the stored file is restored (commit 43c8c104); t5 then chose to regenerate it (below).

- `pilot_B/`: the command at ba59bd7a (`run_pilot.sh`, `commit.txt`, `exit.txt` 0), default la (flint). `compare_pilot_B.py` against
  the stored B (`lemma6a_pilot_M3_B_stored_4e987d15.json`): same keys but `lohner_order`, same M, xi, steps (389); 364 balls, all
  overlap, 209 of them inside the stored ball; the stored radius is up to 14.6 times the regenerated one (the stored file is the
  arb short form, which rounds midpoints into radii; later files are exact `[mid, rad]` pairs). Midpoints differ by up to 0.93 of the
  stored radius. Scalars (`pilot_B/lemma6a_pilot_M3_xi0.2.json`) against the stored `lemmas_M_runs/lemma6a_pilot_M3_xi0.2.json`:

| scalar | stored | regenerated, default la | regenerated, `DETLA_LA=numpy` |
|---|---|---|---|
| `H_max` | 10.722472161054611 | 10.717885911464691 | 10.721154019236565 |
| `Gslow_inv_max` | 1.1269910465925932 | 1.1269850954413414 | 1.1269845217466354 |
| `rho6a` | [0.03043539712 +/- 3.08e-12] | [0.03043281131 +/- 2.43e-13] | [0.03043876543 +/- 3.55e-12] |

- `pilot_B_numpy/`: the same with `DETLA_LA=numpy` (the exact old LAPACK expressions). `pilot_B_old24/`, `pilot_B_old20/`: the code of
  4e987d15 at `LOHNER_ORDER` 24 and 20. `pilot_B_537/`: the code of 537ee51b at orders 12 to 32. `pilot_B_orders/`: 4e987d15 code at
  orders 12, 16, 20, 24, 28, 32 with `lines_o*.txt` (the step lines) against `stored_lines.txt`. Orders 16, 24, 28 and 32 give
  identical output and orders 12 and 20 differ slightly, so no rerun can say which order made the stored file. None of these runs
  reproduces the stored scalars: the pilot's B1 is a double-precision `y+(0.2)` from `lateral_np.py` (numpy/LAPACK), so it is not
  reproducible bit for bit across machines.
- `pilot_B_controls/`: `mutations_M.py`'s two `--load-B` controls (`jump_partial_M3`, `jump_coords_M3`) on the regenerated B (default
  la and numpy; verdicts as stored: "NOT established", rho_6a below 1) and on the restored keyless file (`keyless_stored_*.log`:
  refused, exit 1). Tail numbers on the regenerated B against `lemmas_M_runs/mutations_M.json`: final state radius 4.62e-07 to
  9.07e-08; max radius of B 5.35e-03 to 1.07e-03 (numpy path 1.09e-03); `jump_coords_M3` rho_6a 0.8916 to 0.8711 (0.8713).

## Item 6 on the raw clone (`before_6_rawclone.log`, `after_6_rawclone.log`)

`git fetch origin` in the live raw clone, then `git archive origin/main I1079-macm3 | tar -x` (untracked; no tracked file touched).
Before (parent code, no `c1_tol`): `--mutate=nov` at h = 1e-11 exits 3 ("outside: False") at the excited zeros 1 and 2. After
(ba59bd7a): both fire and are caught, exit 0, as does the fundamental zero's control.

## b7_adjoint_point.json bisect (`b7_adjoint_la/`)

`run_b7_at_commit.sh <commit>` runs `b7_adjoint.py` from a `git archive` of the commit; `bisect.tsv` lists every commit that touches
`b7_adjoint.py`, `validated_int.py`, `fixed_point.py`, `la.py` or `detla.py` between the stored file's commit and the branch head.

- Bits are the stored file's through 618697c8; the first commit that differs is 1f88b37a (#1159 step 3), which sends the adjoint's
  QR and matrix inverse (and other LAPACK, libm and arb calls) through `la.py`, whose default is flint (`detla.py`).
- HEAD with `DETLA_LA=numpy` reproduces the stored file bit for bit apart from `sec` (`b7_adjoint_point_la_numpy.json`).
- Size, stored to HEAD: state radius 9.041e-12 to 9.145e-12 (x1.0115); `chi_rad_rel` 2.398e-8 to 2.287e-8 (x0.9539); all 14 chi balls
  overlap; midpoints agree to 1e-18 relative; the `y_xiL` text differs. Both enclosures are valid. At the time nothing was changed
  there; the file was regenerated afterwards (below).

## Regenerations ordered by t5 (branch commits d789872c, aa6375cc, c42f6096)

Both runs use the code of 43c8c104 (a `git archive`, one process, `nice 10`, `OPENBLAS_NUM_THREADS=1`) with python-flint 0.9.0, FLINT 3.6.0.

- `pilot_B_regen/`: the documented pilot command at `LOHNER_ORDER=24` (`run_pilot_regen.sh`; exit 0, 22:47 to 22:51, 267 s against the
  stored 3014 s). `lemma6a_pilot_M3_B.json` carries `lohner_order: 24` and is the file of commit d789872c; the xi0.2 json and log are
  kept here only (the stored copies in the repository are unchanged). `H_max` 10.717885911464691, `Gslow_inv_max` 1.1269850954413414,
  `rho6a` [0.03043281131 +/- 2.43e-13], as `pilot_B/` above.
- `b7_regen/`: the four documented commands of `proof/B_chain.md` section 11 on the stored `b7_box_point.json`
  (`run_b7_regen.sh`): `adjoint` (37 s) and `check` (10 min), then the same with `--mutate=transpose` (`adjoint_mutT`, `check_mutT`).
  All four exit 0. The check passes (worst relative excess 0.00e+00), the transpose mutation is caught (5.56e+00, as in the stored
  `b7_checks.log`). `b7_adjoint_point.json` is the file of commit aa6375cc: state radius 9.145e-12, `chi_rad_rel` 2.287e-8.
  `b7_adjoint_point_mutT.json` (state radius 9.145e-12, `chi_rad_rel` 1.490e-8) was not committed: the repository keeps the stored
  one (9.041e-12, 1.382e-8) and the stored `b7_point.log` and `b7_checks.log`, which therefore describe the older run.
- `step5-b7/`: `step5_run.py 1 --commit=c42f6096 --only=b7_adjoint_point` (the inventory's new stage-1 step): exit 0 as expected, 37 s,
  `b7_adjoint_point.json` (kept at the folder's root, as in `solver/proof/`). All 33 JSON leaves equal the committed file's.
- `mutations_all/`: `mutations_M.py --all` in the checkout at d789872c..c42f6096 (`run_mutall.sh`; exit 0, 23:11 to 23:19,
  `ALL VERDICTS AS EXPECTED: True`, 21 of 21 rows match). `mutations_M.json` is the file of commit 524b7153;
  `mutations_M_stored_before.json` is the stored one before. Compared without the `sec` keys, 21 entries, two tails change:
  `jump_partial_M3` (final state radius 4.62e-07 to 9.07e-08; max radius of B 5.35e-03 to 1.07e-03) and `jump_coords_M3` (the same
  two numbers, `|H|` entries 2.35e+01 to 2.33e+01, `rho_6a` 8.916e-01 to 8.711e-01). The other differences are times printed in tails
  (`cover_sign_M3`: `[88 s]` to `[183 s]` and `[94 s]` to `[195 s]`; `fp_m1`'s `start_data`: `(0 s)` to `(1 s)`) and the
  double-precision diagnostic (b) of `usys_clean` and `usys_label` (M = 3: 3.3e-16 to 3.5e-16; M = 5: 1.2e-15 to 7.5e-16), which
  `step5_compare.py` masks as machine-dependent.
