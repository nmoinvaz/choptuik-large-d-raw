main: {'OK': 70, 'FAIL': 29, 'NOT RUN': 11, '(new row)': 2} of 112 rows;  now: {'OK': 83, 'FAIL': 17, 'NOT RUN': 12};  FAIL as quoted, OK adapted: 6 (arg_crossing, cmp_ecker, export_delta_all_verify, lowD_formula, singularity_type, track_c)

### Whole README

| id | README | on main | now | basis | wall | note |
|---|---|---|---|---|---|---|
| `files_named` |  | FAIL | **FAIL** | record | 0 s | 125 file names in code spans: 94 exist as written, 29 found elsewhere in the repository or the raw clone, 1 patterns, 1 not found / I1087-mm5/ -> raw  |

### Main results

| id | README | on main | now | basis | wall | note |
|---|---|---|---|---|---|---|
| `largeD_formal_check` | 158 | OK | **OK** | main | 10 s |  |
| `largeD_transport_sympy` | 160 | OK | **OK** | main | 4 s |  |
| `heat_form` | 164 | OK | **OK** | main | 1 s |  |
| `fixed_point` | 167 | NOT RUN | **NOT RUN** | record |  | named as the code of certified lemmas; the README quotes no invocation and no number (PROOF.md and proof/A_certify.md hold the commands: out of scope) |
| `fixed_point_M` | 167 | NOT RUN | **NOT RUN** | record |  | named as the code of certified lemmas; the README quotes no invocation and no number (PROOF.md and proof/A_certify.md hold the commands: out of scope) |
| `krawczyk` | 167 | NOT RUN | **NOT RUN** | record |  | named as the code of certified lemmas; the README quotes no invocation and no number (PROOF.md and proof/A_certify.md hold the commands: out of scope) |
| `validated_int` | 167 | NOT RUN | **NOT RUN** | record |  | named as the code of certified lemmas; the README quotes no invocation and no number (PROOF.md and proof/A_certify.md hold the commands: out of scope) |
| `fast_eigenvalues` | 176 | OK | **OK** | main | 1 s |  |

### Results

| id | README | on main | now | basis | wall | note |
|---|---|---|---|---|---|---|
| `plot_delta` | 214 | OK | **OK** | main | 1 s | regenerated, not as committed: solver/delta.svg differs: 7 2 lines +/- |
| `plot_echo` | 219 | FAIL | **OK** | fixes | 1 s | regenerated, not as committed: hp/echo_shapes.svg differs: 1 1 lines +/-; hp/data/echo_shapes.csv differs: 1 1 lines +/- |
| `formula_all` | 267 | FAIL | **OK** | fixes | 1 s |  |
| `rational_fit` | 267 | FAIL | **OK** | fixes | 5 s |  |
| `formula_exact` | 279 | (new row) | **OK** | record | 5 s |  |
| `formula_cut_fit` | 301 | OK | **OK** | main | 35 s |  |
| `formula_cut` | 305 | FAIL | **OK** | record | 13 s |  |
| `gamma_dd` | 345 | FAIL | **FAIL** | record | 2 s | exit 1 |
| `gamma_m48_gap` | 349 | FAIL | **FAIL** | record | 1 s | exit 1 |
| `gamma_compare` | 353 | FAIL | **FAIL** | record | 2 s | lambda-2 by powers: not printed: 2.2×10⁻⁶ (nearest printed 0.0000021, 1 digits agree) |
| `plot_extrapolation` | 387 | FAIL | **OK** | fixes | 1 s | regenerated, not as committed: solver/extrapolation.svg differs: 8 8 lines +/- |
| `lowD_max` | 396 | OK | **OK** | main | 1 s |  |
| `export_lowD` | 412 | OK | **OK** | main | 1 s |  |
| `export_dd` | 413 | OK | **OK** | main | 1 s |  |
| `plot_lowD_values` | 413 | OK | **OK** | main | 1 s |  |
| `lowD_formula` | 423 | FAIL | **FAIL** | record | 1 s | exit 1; delta poly: not printed: 1.752403 (nearest printed 2, 0 digits agree); 2.486429 (nearest printed 2, 1 digits agree); 8.257623 (nearest printed // adapted `python3 lowD_formula.py ../ecc` from hp/: OK |
| `plot_lowD_limits` | 445 | OK | **OK** | main | 1 s | regenerated, not as committed: hp/lowD_limits.svg differs: 1 1 lines +/- |
| `lowD_logslope` | 463 | OK | **OK** | main | 1 s |  |
| `plot_lowD_logslope` | 463 | OK | **OK** | main | 1 s | regenerated, not as committed: hp/lowD_logslope.svg differs: 9 6 lines +/- |
| `export_delta_all` | 526 | OK | **OK** | main | 4 s | regenerated, not as committed: hp/data/delta_all.csv differs: 185 266 lines +/- |
| `export_delta_all_verify` | 526 | FAIL | **FAIL** | record | 11 s | exit 1 // adapted `python3 export_delta_all.py ../raw-pinned --verify` from hp/: OK |
| `values_table` | 541 | OK | **OK** | main | 1 s |  |
| `track_c` | 547 | FAIL | **FAIL** | record | 1 s | exit 1; series: not printed: 1.684955205950 (nearest printed 2, 1 digits agree); 8.1×10⁻¹¹ (nearest printed -, 0 digits agree); 1.678171015417 (neares // adapted `python3 track_c.py real` from hp/: OK |
| `plot_physics` | 561 | OK | **OK** | main | 1 s | regenerated, not as committed: solver/physics.svg differs: 1 1 lines +/- |
| `modecount_test` | 583 | FAIL | **FAIL** | record | 2 s | exit 1 |
| `dd_D5` | 635 | OK | **OK** | main | 80 s |  |
| `data_all` | 638 | FAIL | **OK** | fixes | 1 s |  |
| `cmp_ecker` | 641 | FAIL | **FAIL** | record | 1 s | exit 1; moves: not printed: -1.66×10⁻⁴ (nearest printed -, 0 digits agree); offset: not printed: 2.7×10⁻⁷ (nearest printed -, 0 digits agree); 5×10⁻⁴  // adapted `python3 cmp_ecker.py ../ecc` from hp/compare/: OK |
| `identity_check` | 668 | OK | **OK** | main | 2 s |  |
| `eeg20` | 721 | OK | **OK** | main | 2 s |  |
| `maxc` | 721 | OK | **OK** | main | 2 s |  |
| `tilt` | 721 | OK | **OK** | main | 1 s |  |

### How the points are computed

| id | README | on main | now | basis | wall | note |
|---|---|---|---|---|---|---|
| `plot_solver_limits` | 738 | FAIL | **OK** | fixes | 1 s | regenerated, not as committed: hp/solver_limits.svg differs: 9 9 lines +/- |

### Validation and controls

| id | README | on main | now | basis | wall | note |
|---|---|---|---|---|---|---|
| `rv2_noise` | 767 | OK | **OK** | main | 1 s |  |
| `dd_fits_clean` | 778 | OK | **OK** | main | 268 s |  |
| `dd_fits_10_375` | 800 | OK | **OK** | main | 56 s |  |
| `dd_fits_10_45` | 800 | OK | **OK** | main | 74 s |  |
| `dd_fits_mixed` | 823 | OK | **OK** | main | 42 s |  |
| `dd_fits_1e9` | 830 | OK | **OK** | main | 252 s |  |
| `dinf_budget` | 835 | OK | **OK** | main | 153 s |  |
| `planted_dinf` | 856 | FAIL | **FAIL** | record | 934 s | centre: not printed: 0.79×10⁻⁸ (nearest printed 8.4e-9, 0 digits agree); 0.88×10⁻⁸ (nearest printed 8.55e-9, 1 digits agree) |
| `rv2_planted` | 863 | OK | **OK** | main | 20 s |  |
| `ladder_fit` | 871 | (new row) | **NOT RUN** | record |  | named as the script that fitted hp/data/ladder_fit_real.json; the README quotes no invocation, and its subcommands read the raw ladders (the quoted li |

### Large D: what the 1/D expansion can and cannot see

| id | README | on main | now | basis | wall | note |
|---|---|---|---|---|---|---|
| `largeD_F` | 960 | OK | **OK** | main | 3 s |  |
| `largeD_scaling` | 960 | OK | **OK** | main | 1 s |  |
| `plot_wave_family` | 984 | FAIL | **OK** | fixes | 1 s |  |
| `largeD_expand` | 1056 | OK | **OK** | main | 110 s |  |
| `largeD_fast_transport` | 1201 | OK | **OK** | main | 7 s |  |
| `largeD_fast_transport_full` | 1212 | OK | **OK** | main | 5 s |  |
| `largeD_exponent` | 1230 | OK | **OK** | main | 2 s |  |
| `plot_light_cone` | 1251 | OK | **OK** | main | 1 s |  |
| `largeD_linear_late` | 1263 | OK | **OK** | main | 1 s |  |
| `largeD_dingle_K` | 1286 | OK | **OK** | main | 1 s |  |
| `largeD_linear_poles` | 1340 | OK | **OK** | main | 17 s |  |
| `largeD_linear_poisson` | 1341 | NOT RUN | **NOT RUN** | main | 3610 s | not finished in 60 min (stopped by pid 655599) |
| `euler_late` | 1347 | OK | **OK** | main | 16 s |  |
| `kcheck` | 1347 | OK | **OK** | main | 17 s |  |
| `switch2` | 1347 | OK | **OK** | main | 1 s |  |
| `largeD_linear_truncation` | 1371 | OK | **OK** | main | 1 s |  |
| `hier_schur` | 1443 | FAIL | **FAIL** | record | 2 s | exit 1 |
| `largeD_stokes_C` | 1528 | OK | **OK** | main | 1 s |  |
| `amp_series` | 1569 | OK | **OK** | main | 3 s |  |
| `largeD_inner` | 1569 | OK | **OK** | main | 1 s |  |
| `largeD_Fratios` | 1576 | OK | **OK** | main | 4 s |  |
| `amp_flint_par` | 1593 | FAIL | **FAIL** | record | 1 s | exit 1 |
| `arg_crossing` | 1594 | FAIL | **FAIL** | record | 1 s | exit 1 // adapted `python3 arg_crossing.py scan13b` from solver/inner_amp/: OK |
| `zero_selection` | 1594 | OK | **OK** | main | 1 s |  |
| `amp_flint` | 1597 | NOT RUN | **NOT RUN** | record |  | named as the legacy basis; no invocation or number quoted, and it is the serial reference (AGENTS.md: hours) |
| `harm_pred` | 1718 | OK | **OK** | main | 164 s |  |
| `plot_selection` | 1724 | OK | **OK** | main | 1 s |  |
| `plot_spectrum` | 1742 | OK | **OK** | main | 1 s | regenerated, not as committed: solver/spectrum.svg differs: 1 1 lines +/- |
| `expand_pert` | 1757 | OK | **OK** | main | 5 s |  |
| `pert_check` | 1761 | OK | **OK** | main | 1 s |  |
| `pert_check2` | 1763 | OK | **OK** | main | 1 s |  |
| `rw_map` | 1820 | OK | **OK** | main | 1 s |  |
| `pert_check3` | 1845 | FAIL | **FAIL** | record | 3 s | worst deviation 2.1e-178 against 10^-180 (j = 1: 1.3e-180; 2 of 11 j round to 10^-180) |
| `plot_first_order` | 1885 | OK | **OK** | main | 1 s | regenerated, not as committed: solver/first_order.svg differs: 1 1 lines +/- |
| `struct_css` | 1903 | OK | **OK** | main | 1 s |  |
| `struct_eqs` | 1903 | OK | **OK** | main | 141 s |  |
| `struct_inner` | 1903 | OK | **OK** | main | 3 s |  |
| `struct_outer` | 1903 | OK | **OK** | main | 18 s |  |
| `struct_symmetry` | 1903 | OK | **OK** | main | 39 s |  |
| `plot_matter` | 1920 | OK | **OK** | main | 1 s |  |

### Limits and open problems

| id | README | on main | now | basis | wall | note |
|---|---|---|---|---|---|---|
| `singularity_type` | 2015 | FAIL | **FAIL** | record | 10 s | exit 1 // adapted `python3 hp/singularity_type.py planted --clean` from ./: OK |
| `track_c_fold` | 2023 | FAIL | **OK** | fixes | 340 s |  |
| `horizon_toy` | 2036 | OK | **OK** | main | 1 s |  |
| `plot_dropoffs` | 2055 | FAIL | **OK** | fixes | 1 s | regenerated, not as committed: hp/large_d_dropoffs.svg differs: 5 5 lines +/- |
| `plot_gamma` | 2124 | OK | **OK** | main | 1 s | regenerated, not as committed: solver/gamma.svg differs: 1 1 lines +/- |
| `plot_modecount` | 2131 | OK | **OK** | main | 1 s | regenerated, not as committed: hp/modecount.svg differs: 1 1 lines +/- |

### Computations and checks

| id | README | on main | now | basis | wall | note |
|---|---|---|---|---|---|---|
| `mutation_controls` | 2171 | OK | **OK** | main | 1 s |  |
| `check_numbers` | 2173 | OK | **OK** | main | 47 s |  |
| `check_numbers_selftest` | 2173 | OK | **OK** | main | 26 s |  |

### Reproduce

| id | README | on main | now | basis | wall | note |
|---|---|---|---|---|---|---|
| `reproduce_sh` | 2183 | FAIL | **FAIL** | record | 234 s | 13 checks (12 passed, 0 failed, 1 skipped), README says 14 |
| `reproduce_sh_hp` | 2183 | FAIL | **OK** | fixes | 220 s |  |
| `reproduce_sh_full` | 2192 | FAIL | **FAIL** | record | 225 s | 14 checks (13 passed, 0 failed, 1 skipped), README says 15 |
| `reproduce_sh_full_hp` | 2192 | FAIL | **OK** | fixes | 209 s |  |
| `hp_build_sh` | 2196 | OK | **OK** | main | 1 s |  |
| `states_module` | 2199 | NOT RUN | **NOT RUN** | record |  | a module the profile scripts import (where the states are read from), not a command; the README quotes no invocation |
| `pip_install` | 2210 | NOT RUN | **NOT RUN** | record | 1 s | no existing build on this machine has rustkernel (the 5 venvs under ~/Source tried) |
| `cargo_test` | 2211 | NOT RUN | **NOT RUN** | record |  | cargo build: no builds on this pass (coordinator) |
| `test_bindings` | 2212 | NOT RUN | **NOT RUN** | record | 1 s | no existing build on this machine has rustkernel (the 5 venvs under ~/Source tried) |
| `build_sh_main` | 2213 | NOT RUN | **NOT RUN** | record |  | build: no builds on this pass (coordinator) |
| `git_clone_raw` | 2228 | OK | **OK** | main | 473 s | run once in the setup (t5s, dh610, by HTTPS, 2026-12-03 01:12 to 01:20 UTC): 7 min 53 s, 65758 files, 9.1 GiB |
