# I1169-dh170/libm: inventory of hp's libm calls, with the plan measurements

Machine: dh170 (Linux x86-64, AVX2 i7-7700, glibc 2.44, rustc 1.99.1). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1169 (t5's order, 4 Dec 2026, part 2). No fix is made here.

Two builds: the bump build (multidouble 6.8.0, `~/Source/choptuik-1169-bump-venv`) and the 6.4.0 build of #1157 (`~/Source/choptuik-1157/.venv`).

- `libm_scan.sh <_hpkernel*.so> <tag>`: the libm imports of a built module and the functions whose code calls each. It reads the GOT slot of every libm relocation and finds the instructions that read it. `libm_got_{680,640}.txt` and `libm_callers_{680,640}.txt` are its output, `libm_sum.py` the summary (calls per function). Rerunning it on the 6.4.0 module reproduces the stored files byte for byte. The control: the 17 `pow` sites it finds are the 17 compiled sites of the two `powf` calls at `model.rs:1105-1106`, all inside `plan_path`.
- Completeness: the module's undefined symbols intersected with all 1306 exports of `/lib64/libm.so.6` (`nm -D`): 6.8.0 imports `log2` and `pow`; 6.4.0 imports `log`, `log2`, `pow` and `sincos`.
- `plan_probe.py <hp dir> <raw dir> <out.json>` and `plan_probe_md{680,640}.{log,json}`: `Solver.plan` (hp's `plan_path`) on this machine against the stored Mac and Windows plans. A: the stored input of `anm-mac/jets_inputs` (M 32, 48, 64), plan recomputed here and compared point by point with the stored plan. B: this machine's own state at each M (the numpy resample of `highm_check.solver_at`), the plan's hash against `T81/ref_main.json` (Mac) and `T45-win/scratch/t45/diag/ref_new.json` (Windows). The fields `stored_plan_is_own_state` and `own` in the JSON are wrong (ignore them): the state files carry no stored plan, so B computes the plan at every M.
- `plan_sens.py`, `plan_sens.log`: M 32, the stored Mac input, one ulp added to or taken from one entry of the state, then the plan recomputed.
- `plan_own_vs_mac.py`, `plan_own_vs_mac.log`: M 32, this machine's own input (numpy resample) against the stored Mac input and plan.
- `pow_cr.py`, `pow_cr.log`: glibc `pow` against the correctly rounded value at the arguments of `plan_path`, k = kt - 1 and kt, kt = 36, 100000 samples each (`python pow_cr.py 36 100000`, seed 5, arb at 400 bits).
- `log2_margin.py`, `log2_margin.log` (`cd hp && python log2_margin.py`): the distance of log2 of the series scales' arguments to the rounding boundary, over the 11 node sets of the 255 stored low-D states.
- `which_resampled.py`, `which_resampled.log` (`cd hp && python which_resampled.py`): which M of the B list start from a state at another M, so pass through `driver.resample_z`. M 48, 64 and 80 do not; M 8, 16, 32, 96 and 128 do.

Not what the notes say: `notes/HIGH_M.md` 9.5 and 9.7 and AGENTS.md call the plan at M 48, 64 and 80 "stored". The states `data/lowD_states/lowDv_D3.7000_M{48,64,80}.npz` carry no plan (meta keys D, M, kc, ks, kt, nodes), and the Mac's `T81/ref_save.log` ran from those same file names, so every plan in the B list is computed by `plan_path`, on all three machines.
