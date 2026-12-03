### Large D: what the 1/D expansion can and cannot see

| id | command | from | exit | files | number printed vs quoted | wall | verdict |
|---|---|---|---|---|---|---|---|
| largeD_scaling | `hp/largeD_scaling.py` | . | 0 | none named | none quoted | 1 s | OK (existing build) |
| largeD_F | `hp/largeD_F.py` | . | 0 | none named | D = 20: 5/5; D = 30: 5/5; D = 40: 5/5; D = 50: 5/5; D = 60: 5/5 | 3 s | OK (existing build) |
| plot_wave_family | `hp/plot_wave_family.py` | . | 2 | all exist | none quoted | 1 s | FAIL: exit 2. Adapted `python3 plot_wave_family.py ../../choptuik-large-d-raw` from hp/: exit 0, OK (existing build) |
| largeD_expand | `largeD_expand.py 4` | . | 0 | none named | none quoted | 110 s | OK |
| largeD_fast_transport | `solver/largeD_fast_transport.py` | . | 0 | none named | no gravity: 5/5; with gravity: 5/5 | 7 s | OK |
| largeD_fast_transport_full | `solver/largeD_fast_transport_full.py` | . | 0 | none named | full background: 5/5 | 5 s | OK |
| largeD_exponent | `hp/largeD_exponent.py` | . | 0 | none named | n<G(1)>/2: 5/5; <F^2>: 5/5; shift: 5/5 | 2 s | OK (existing build) |
| plot_light_cone | `hp/plot_light_cone.py` | . | 0 | all exist | none quoted | 1 s | OK |
| largeD_linear_late | `solver/largeD_linear_late.py` | . | 0 | none named | 1/\\sqrt2: 4/4; 0\.8: 4/4; 0\.9: 4/4 | 1 s | OK |
| largeD_dingle_K | `solver/largeD_dingle_K.py` | . | 0 | none named | K ratio: 10/10 | 1 s | OK |
| largeD_linear_poles | `solver/largeD_linear_poles.py` | . | 0 | none named | none quoted | 17 s | OK |
| largeD_linear_poisson | `solver/largeD_linear_poisson.py` | . | -15 | none named | none quoted | 3610 s | NOT RUN: not finished in 60 min (stopped by pid 655599) |
| euler_late | `solver/largeD_prop4/` | . | 0 | none named | none quoted | 16 s | OK |
| kcheck | `kcheck.py` | solver/largeD_prop4 | 0 | none named | deviation c0: 2/2 | 17 s | OK [1 + c/k: c = 3.652, 3.651, 3.651 (README 3.65)] |
| switch2 | `switch2.py` | . | 0 | none named | singulant: 1/1 | 1 s | OK |
| largeD_linear_truncation | `solver/largeD_linear_truncation.py` | . | 0 | none named | x = 0.9: 4/4 | 1 s | OK |
| hier_schur | `hier.py --schur` | solver/inner_stokes | 1 | none named | none quoted | 2 s | FAIL: exit 1 |
| largeD_stokes_C | `solver/largeD_stokes_C.py` | . | 0 | none named | ratios: 2/2; n(ratio-1): 2/2; |s^2| (derived, not printed): not checked | 1 s | OK |
| largeD_inner | `solver/largeD_inner.py` | . | 0 | none named | none quoted | 1 s | OK |
| amp_series | `amp_series.py` | . | 0 | none named | agreement: 2/2 | 3 s | OK |
| largeD_Fratios | `hp/largeD_Fratios.py` | . | 0 | none named | ratios (|F5/F1| derived as |F3/F1||F5/F3|): 6/6 | 4 s | OK (existing build) |
| amp_flint_par | `solver/inner_amp/amp_flint_par.py --fit phys` | solver/inner_amp | 1 | all exist | none quoted | 1 s | FAIL: exit 1 |
| zero_selection | `zero_selection.py` | . | 0 | none named | none quoted | 1 s | OK |
| arg_crossing | `arg_crossing.py` | solver/inner_amp | 1 | none named | none quoted | 1 s | FAIL: exit 1. Adapted `python3 arg_crossing.py scan13b` from solver/inner_amp/: exit 0, OK |
| amp_flint | `amp_flint.py` | . |  | none named | none quoted |  | NOT RUN: named as the legacy basis; no invocation or number quoted, and it is the serial reference (AGENTS.md: hours) |
| harm_pred | `harm_pred.py` | . | 0 | none named | tracks: 10/10 | 164 s | OK |
| plot_selection | `solver/plot_selection.py` | . | 0 | all exist | none quoted | 1 s | OK |
| plot_spectrum | `solver/plot_spectrum.py` | . | 0 | all exist | none quoted | 1 s | OK; the regenerated file differs from the committed one: solver/spectrum.svg |
| expand_pert | `solver/inner_pert/expand_pert.py` | . | 0 | none named | none quoted | 5 s | OK |
| pert_check | `pert_check.py` | . | 0 | none named | residual: 1/1 | 1 s | OK |
| pert_check2 | `pert_check2.py` | . | 0 | none named | residual: 1/1 | 1 s | OK |
| rw_map | `solver/inner_pert/rw_map.py` | . | 0 | none named | none quoted | 1 s | OK |
| pert_check3 | `solver/inner_pert/pert_check3.py 45 11` | . | 0 | none named | misses: 1/1 | 2 s | FAIL: worst deviation 2.1e-178 against 10^-180 (j = 1: 1.3e-180; 2 of 11 j round to 10^-180) |
| plot_first_order | `solver/plot_first_order.py` | . | 0 | all exist | none quoted | 1 s | OK; the regenerated file differs from the committed one: solver/first_order.svg |
| struct_css | `solver/matter/struct_*.py` | . | 0 | none named | none quoted | 1 s | OK |
| struct_eqs | `solver/matter/struct_*.py` | . | 0 | none named | none quoted | 141 s | OK |
| struct_inner | `solver/matter/struct_*.py` | . | 0 | none named | none quoted | 3 s | OK |
| struct_outer | `solver/matter/struct_*.py` | . | 0 | none named | none quoted | 18 s | OK |
| struct_symmetry | `solver/matter/struct_*.py` | . | 0 | none named | none quoted | 39 s | OK |
| plot_matter | `solver/plot_matter.py` | . | 0 | all exist | none quoted | 1 s | OK |

