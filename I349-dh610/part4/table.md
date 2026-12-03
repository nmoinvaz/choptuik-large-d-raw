| id | README | command (dir) | exit | files | number printed vs quoted | wall | cpu | rss | verdict |
|---|---|---|---|---|---|---|---|---|---|
| plot_light_cone | 1251 | `hp/plot_light_cone.py` | 0 | all 1 exist | none quoted | 1 s | 0 s | 18 MB | OK |
| amp_flint_par | 1593 | `solver/inner_amp/amp_flint_par.py --fit phys` (solver/inner_amp/) | 1 | all 2 exist | none quoted | 1 s | 0 s | 36 MB | FAIL: exit 1 |
| rw_map | 1820 | `solver/inner_pert/rw_map.py` | 0 | none named | none quoted | 1 s | 1 s | 74 MB | OK |
| largeD_scaling | 960 | `hp/largeD_scaling.py` (hp/) | 1 | none named | none quoted | 1 s | 0 s | 31 MB | NOT RUN: needs a build (hpkernel or rustkernel): second pass |
| largeD_F | 960 | `hp/largeD_F.py` (hp/) | 1 | none named | none quoted | 1 s | 0 s | 31 MB | NOT RUN: needs a build (hpkernel or rustkernel): second pass |
| plot_wave_family | 984 | `hp/plot_wave_family.py` (hp/) | 1 | all 1 exist | none quoted | 1 s | 0 s | 38 MB | NOT RUN: needs a build (hpkernel or rustkernel): second pass |
| largeD_expand | 1056 | `largeD_expand.py 4` | 0 | none named | none quoted | 110 s | 109 s | 143 MB | OK |
| largeD_fast_transport | 1201 | `solver/largeD_fast_transport.py` | 0 | none named | no gravity: 5/5; with gravity: 5/5 | 7 s | 6 s | 98 MB | OK |
| largeD_fast_transport_full | 1212 | `solver/largeD_fast_transport_full.py` | 0 | none named | full background: 5/5 | 5 s | 5 s | 103 MB | OK |
| largeD_exponent | 1230 | `hp/largeD_exponent.py` (hp/) | 1 | none named | none quoted | 1 s | 0 s | 31 MB | NOT RUN: needs a build (hpkernel or rustkernel): second pass |
| largeD_linear_late | 1263 | `solver/largeD_linear_late.py` | 0 | none named | 1/\\sqrt2: 4/4 (0.0069=0.00696284, -1.5703=-1.57028, -0.52=-0.51691, -4.50=-4.4975); 0\.8: 4/4 (0.291=0.291254, -1.5704=-1.57036, -0.55=-0.549306, -4.27=-4.2668); 0\.9: 4/4 (0.728=0.728289, -1.5694=-1.56936, -0.47=-0.46745, -4.26=-4.2668) | 1 s | 0 s | 21 MB | OK |
| largeD_dingle_K | 1286 | `solver/largeD_dingle_K.py` | 0 | none named | K ratio: 10/10 | 1 s | 0 s | 22 MB | OK |
| largeD_linear_poles | 1340 | `solver/largeD_linear_poles.py` | 0 | none named | none quoted | 17 s | 16 s | 23 MB | OK |
| largeD_linear_poisson | 1341 | `solver/largeD_linear_poisson.py` | -15 | none named | none quoted | 3610 s | 3589 s | 198 MB | NOT RUN: not finished in 60 min (stopped by pid 655599) |
| euler_late | 1347 | `solver/largeD_prop4/` | 0 | none named | none quoted | 16 s | 16 s | 22 MB | OK |
| kcheck | 1347 | `kcheck.py` (solver/largeD_prop4/) | 0 | none named | deviation c0: 2/2 (-0.9×10⁻³=-0.0009295, -2.3×10⁻³=-0.002269) | 17 s | 15 s | 22 MB | OK (from the root: exit 1; rerun from solver/largeD_prop4/) |
| switch2 | 1347 | `switch2.py` | 0 | none named | singulant: 1/1 (−3.135=-3.13536) | 1 s | 1 s | 22 MB | OK |
| largeD_linear_truncation | 1371 | `solver/largeD_linear_truncation.py` | 0 | none named | x = 0.9: 4/4 (4×10⁻⁴⁰=4.36e-40, 7e-21=6.67e-21, 10⁻²³=1.04e-23, 2×10⁻⁷=1.93e-7) | 1 s | 0 s | 22 MB | OK |
| largeD_stokes_C | 1528 | `solver/largeD_stokes_C.py` | 0 | none named | ratios: 2/2 (1.00014=1.00014, 1.0013=1.00139); n(ratio-1): 2/2 (13.9=13.941, -7.6=-7.6511); |s^2| (derived, not printed): not checked | 1 s | 0 s | 18 MB | OK |
| largeD_inner | 1569 | `solver/largeD_inner.py` | 0 | none named | none quoted | 1 s | 0 s | 39 MB | OK |
| largeD_Fratios | 1576 | `hp/largeD_Fratios.py` (hp/) | 1 | none named | none quoted | 1 s | 1 s | 31 MB | NOT RUN: needs a build (hpkernel or rustkernel): second pass |
| amp_series | 1569 | `amp_series.py` | 0 | none named | agreement: 2/2 (2×10⁻¹⁶=2.33274e-16, 4×10⁻¹⁶=4.02668e-16) | 3 s | 3 s | 118 MB | OK |
| zero_selection | 1594 | `zero_selection.py` | 0 | none named | none quoted | 1 s | 0 s | 18 MB | OK |
| arg_crossing | 1594 | `arg_crossing.py` (solver/inner_amp/) | 1 | none named | none quoted | 1 s | 0 s | 20 MB | FAIL: exit 1 || adapted `python3 arg_crossing.py scan13b` (solver/inner_amp/): exit 0, none quoted, OK |
| harm_pred | 1718 | `harm_pred.py` | 0 | none named | tracks: 10/10 | 164 s | 163 s | 124 MB | OK |
| plot_selection | 1724 | `solver/plot_selection.py` | 0 | all 1 exist | none quoted | 1 s | 1 s | 83 MB | OK |
| plot_spectrum | 1742 | `solver/plot_spectrum.py` | 0 | all 1 exist | none quoted | 1 s | 1 s | 78 MB | OK; regenerated, not as committed: solver/spectrum.svg differs: 1 1 lines +/- |
| expand_pert | 1757 | `solver/inner_pert/expand_pert.py` | 0 | none named | none quoted | 5 s | 4 s | 80 MB | OK |
| pert_check | 1761 | `pert_check.py` | 0 | none named | residual: 1/1 (6×10⁻³⁰=6.45217e-30) | 1 s | 0 s | 33 MB | OK |
| pert_check2 | 1763 | `pert_check2.py` | 0 | none named | residual: 1/1 (10⁻¹⁷⁷=1.51606e-177) | 1 s | 0 s | 33 MB | OK |
| pert_check3 | 1845 | `solver/inner_pert/pert_check3.py 45 11` | 0 | none named | misses: 1/1 (7.5=7.5500) | 2 s | 1 s | 36 MB | FAIL: worst deviation 2.1e-178 against 10^-180 (j = 1: 1.3e-180; 2 of 11 j round to 10^-180) |
| plot_first_order | 1885 | `solver/plot_first_order.py` | 0 | all 1 exist | none quoted | 1 s | 1 s | 79 MB | OK; regenerated, not as committed: solver/first_order.svg differs: 1 1 lines +/- |
| struct_css | 1903 | `solver/matter/struct_*.py` | 0 | none named | none quoted | 1 s | 1 s | 101 MB | OK |
| struct_eqs | 1903 | `solver/matter/struct_*.py` | 0 | none named | none quoted | 141 s | 140 s | 85 MB | OK |
| struct_inner | 1903 | `solver/matter/struct_*.py` | 0 | none named | none quoted | 3 s | 2 s | 77 MB | OK |
| struct_outer | 1903 | `solver/matter/struct_*.py` | 0 | none named | none quoted | 18 s | 17 s | 94 MB | OK |
| struct_symmetry | 1903 | `solver/matter/struct_*.py` | 0 | none named | none quoted | 39 s | 38 s | 158 MB | OK |
| plot_matter | 1920 | `solver/plot_matter.py` | 0 | all 1 exist | none quoted | 1 s | 1 s | 77 MB | OK |
| hier_schur | 1443 | `hier.py --schur` (solver/inner_stokes/) | 1 | none named | none quoted | 2 s | 2 s | 103 MB | FAIL: exit 1 |
| amp_flint | 1597 | `amp_flint.py` |  | none named | none quoted |  |  |  | NOT RUN: named as the legacy basis; no invocation or number quoted, and it is the serial reference (AGENTS.md: hours) |
