# I1182-win2: the ratio estimator's lstsq of singularity_type.py in float64, la.lstsq and exact arithmetic

Machine win2 (Windows 11, Python 3.14.10, numpy 2.5.4, the 6.8.0 build's venv `venv-i1169`). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1182 (from #1175, the float64 audit).
Code: branch `wip/i1182-ratio-fit` of choptuik-large-d (from main 6d55d509, head 5e96622c): `hp/singularity_type.py`, `hp/ratio_fit_exact.py`, `solver/proof/check_la_sites.py`, `notes/LARGE_D_WALL.md`.
Raw input: this repository's `I603-win2/chain_nsr` (90 jets from D 258.78 now; the stored `hp/data/lam_singularity.json` has the 42 of f65c5e43).

- `rfx_final_main.out`: `ratio_fit_exact.py` (exit 0); `rfx_final_mu.out`, `rfx_final_planted.out`: its two controls (`--mutate=mu`, `--mutate=planted`, exit 1 each); `rfx_run2.out`: the run before the plants' report was added.
- `real_base.out`, `real_base.json`: `lam_singularity.py real` on main's code with all 90 jets (the documented command: 90 bases, not the stored 42; on the 42 common bases it differs from the stored file by 2.2e-11 relative at most).
- `old_planted.out`, `new_planted.out`: `singularity_type.py planted` before and after the change (identical, exit 1 both: the contaminated plants, as its docstring says).
