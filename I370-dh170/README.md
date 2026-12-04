# I370-dh170: review of #370's port (wip/i370-sprite) on dh170, and the step-5 jump reruns

Machine: dh170 (Linux x86-64, 8 threads, `~/Source/choptuik-large-d/.venv`, python-flint 0.9.0). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/370

Reviewed: `origin/wip/i370-sprite` (one WIP commit on main 390c5029: `gslow_svd.py` added, `lemma6_jump_M.py` refactored; its report is #370's newest comment).
Review branch `wip/i370-review` (worktree `~/Source/choptuik-370`): two commits on origin/main 130ec6b3,
dfca7063 (`lemma6_jump_M`: split `load_B` and `slow_fast` out of `main`) and 174ae87a (`gslow_svd.py`).
The one conflict with main (#1158's guards at the `--load-B` branch of `lemma6_jump_M.main`) is resolved by keeping both:
the port's `load_B`, and #1158's refusal of a B that records no `lohner_order` and its check against `LOHNER_ORDER`.

## Criteria (written before any run)

1. Refactor identical: the M = 3 run of the port (`--M=3 --box=data/A_M_6a_M3_1e-10_in.json --save-B --json`) equals the same run on
   origin/main 130ec6b3 leaf by leaf in the JSON (ignoring the wall-clock keys `sec`, `sec_per_step`, `ray_sec`), and its B file equals
   byte for byte once `sec` is masked. Control: the same comparison against a copy with one leaf changed must report a difference.
2. Guards kept: `centre_guards.sh` and `fixed_point_guards.sh` on the port print `CENTRE GUARDS ALL AS EXPECTED` and
   `FIXED-POINT GUARDS ALL AS EXPECTED` (exit 0, nothing skipped); every mutation of #1158's table is caught as in the stored logs.
3. Reload paths: `--load-B` of the pilot B at order 24 passes; order 20 against `LOHNER_ORDER=24` and a B without `lohner_order` are
   refused; `--mutate=partial` exits 0 and `--mutate=coords` exits 2 as in the stored step-5 rows; `--centre-selftest` passes.
4. `gslow_svd.py` reproduces the sprite's figures to the digits it quotes: planted max relative error 3.66e-48 (M = 3) and 2.76e-48
   (M = 5); `--mutate=plant` and `--plant-rad=1e-6` exit 1; `--mutate=gs` exits 2; the M = 3 and M = 5 diagnostics
   (condition number, `inv()` bound, ratio to the stored bound) as in the report; a malformed file exits 3.
5. Step 5: `step5_run.py` at the port's tip (174ae87a) reruns the seven steps that read `lemma6_jump_M.py` (`jump_M3`,
   `jump_M3_partial`, `jump_M3_coords`, `jump_M5`, `jump_M5_partial`, `jump_M5_coords`, `jump_M5_swap`) from a copy of
   `I1159-dh370/step5-F3`; exit codes equal the stored ones; `step5_compare.py compare` against `step5-F3` reports 0 differences
   (wall-clock keys ignored). Stored F3 was made at 2ab9d5f4, before #1158's guards (they touch only `--load-B`, the Lohner step
   rejection and `LohnerGuardError`), so 0 differences also shows the port and the guards leave the numbers alone.
6. `check_numbers.py --selftest` and `check_links.py` exit 0.

A control that fires on real data stops the work until its cause is known. No threshold is loosened to pass.
Error bars quoted here are the sprite's: rigorous enclosures from `lemma6_jump_M.py`; `gslow_svd.py` itself gives midpoint
quantities (not enclosures) and Weyl's delta.
