# I1169-dh370: hp on multidouble 6.9.0 with a libm-free planner (wip/i1169-md690), builds, bit checks and the regenerated ref reference

Machine: dh370-fedora (Fedora 45, i7-8700, 31 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1169
Branch: wip/i1169-md690 at 757ecf97 (multidouble 6.9.0, `plan_path` roots by `powr`). Python 3.14.10, numpy 2.5.4, scipy 1.18.1, python-flint 0.9.0,
multidouble Python package 6.8.0, hpkernel 0.1.0 (venv-1169, uv, requirements.txt).

- `prediction_1169.md`: the prediction, written before the build.
- `results_1169.md`: each check's count, the moved plan points per M, the prediction against what happened.
- `scripts/`: `build1169.sh` and its logs (`build1169.log`, `mem_build1169.log`), `run_checks1169.sh` (scaled, ref, lu, jets and the two controls),
  `run_refsave1169.sh` (the new ref reference and its second-run compare), `plan_stageA.py` and `plan_stageB.py` (plans of both builds, moved points),
  `plan_dither.py`, `dither_fit.py`, `pow_root.py` (libm pow against the exact root), `plan_capped.py`.
- `checks/`: `bits_{ref,scaled,lu,lu_control,jets,jets_control}.log` and `exit_codes.txt`.
- `plans/`: the states (`state_M*.npz`), the plans (`plan_old_M*.json`, `plan_new_M*.json`), `plan_moved.json`, the M 48 segment 5 dither
  (`dither_*_M48s5.json`, `dither_fit_M48s5.log`).
- `ref_md690/`: `ref_md690.json`, the ref reference of the new planner; `ref_save.log`, `ref_compare.log`, `exit_codes.txt`.
