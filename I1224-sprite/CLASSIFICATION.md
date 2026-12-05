# #1224: classification of every reader that parses D of a D-keyed table

Source: `reader_scan.py` over the 1487 tracked .py files of main 0bdd0044 (`readers_base.csv`), classes by hand in `classify.py`. Rule: REPORT.md appendix A.

`n` = lines that parse D with float(), round(float(D), k) or float(c[0]) in the file at 0bdd0044 (the number `hp/d_readers.py` pins). rows = how the rows the file reads were solved (REPORT.md, section 2): double = the D string is repr of the double the solver ran at; decimal = the solver ran at mp.mpf(D string); mixed = both.


## (c) numeric: fits, interpolation, differences of Delta

| file | rows | Delta tables named | n | float-D lines | note |
|---|---|---|---|---|---|
| `hp/chain_vs_series.py` | mixed | delta_qd | 1 | 36 | qd reference rows keyed by the double (their solve D), chain states mp.mpf(D_str); dd series via dd_fits_mp |
| `hp/dd_fits_mp.py` | double | delta_dd | 2 | 59 127 | load_points: round(float(c[0]), 6) key, used as the abscissa of every fit; the README's fits |
| `hp/err_scatter.py` | double | delta_all delta_dd delta_qd | 5 | 121 130 277 282 334 | scatter of the qd and dd rows about local fits: D keyed by the double |
| `hp/formula_cut_fit.py` | double | delta_dd delta_dd_lowD | 2 | 54 62 | keys round(float(D),6), abscissa zeta(float(D)); sigma >= 1e-15; byte-compared with data/formula_cut.json by --verify |
| `hp/qd_remainder.py` | double | delta_qd | 1 | 29 | qd rows keyed float(D) and compared with the dd series at mp.mpf(D): residuals quoted to 2 digits at 1e-16 to 1e-13 |
| `hp/sing_core.py` | mixed | delta_kf21 delta_qd | 4 | 45 66 69 82 | abscissa of the sigma fits: D read by kind (exact_d.key); sigma_eff and thinning use float(D) |
| `hp/track_c.py` | mixed | delta_all delta_replaced delta_series | 4 | 68 335 365 388 | series fit: abscissa and key of every row; round(D, 6) moved 12 chain_fit rows by up to 5e-7 |
| `hp/track_c_direct.py` | decimal |  | 1 | 75 | direct points keyed round(float(D_str), 6) and used as the abscissa of the series fit |

## (b) key, match, select, sort

| file | rows | Delta tables named | n | float-D lines | note |
|---|---|---|---|---|---|
| `check_numbers.py` | mixed | delta_all delta_dd delta_dd_lowD delta_err_terms delta_fits delta_kf21 delta_pinned_qd delta_published_compare delta_qd delta_replaced delta_series ladder_fit_band | 103 | 65 155 156 177 178 226 242 246 247 271 368 375 | 103 sites: dict keys, windows, min/max D, labels; c-shaped: refit error (dDelta 8e-17 against unit 1e-14); items that call a (c) reader are in section 5 |
| `hp/chain_front.py` | decimal | delta_all delta_replaced | 2 | 34 35 | row of the largest D |
| `hp/chain_monitor.py` | decimal | delta_fits | 3 | 171 176 181 | D >= 100 filter, round(.,6) key of D_to; Delta through Decimal |
| `hp/compare_gamma_published.py` | double | delta_all delta_dd_lowD | 3 | 252 253 261 | float keys of the published D; quoted to 1e-8 |
| `hp/compare_published.py` | mixed | delta_all delta_published_compare | 2 | 54 73 | round(.,6) keys and nearest-row select; the interpolation reads mp.mpf(r['D']) of every kind, quoted at 1e-11 or coarser (dDelta 5e-17) |
| `hp/dd_parts.py` | mixed | delta_all delta_qd delta_series | 4 | 141 204 215 216 | in_series: D <= dmax and D >= 8.25 selection |
| `hp/err_classes.py` | mixed | delta_all delta_err_terms | 1 | 463 | string keys of D (exact) |
| `hp/exact_recip_check.py` | mixed | delta_all | 1 | 253 | nearest rows by |D - D0| for display |
| `hp/export_dd.py` | double | delta_dd delta_dd_lowD | 1 | 69 | round(.,6) keys of the runs' points; writes D as repr of the float |
| `hp/export_delta_all.py` | mixed | delta_all delta_dd delta_dd_lowD delta_err_terms delta_fits delta_kf21 delta_qd delta_replaced delta_series ladder_fit_band | 52 | 284 316 318 325 404 411 521 525 537 539 557 764 | 52 sites: keys round(.,6|9), windows with TOL_D, err functions of D (err_rules, freezing_cut), sort keys; no Delta is computed from float(D) |
| `hp/export_lowD.py` | double | delta_dd delta_dd_lowD | 1 | 240 | round(.,6) keys |
| `hp/export_pinned_qd.py` | double | delta_pinned_qd delta_qd | 1 | 59 | round(.,6) keys of the qd rows |
| `hp/export_qd.py` | double | delta_qd | 1 | 136 | key_of(D) match of starts |
| `hp/form_s.py` | double | delta_all | 2 | 418 1053 | delta_csv(D): the row within 1e-6 of D, for a printed comparison; D_str through mp.mpf |
| `hp/fractional_powers.py` | double | delta_dd | 1 | 79 | round(float(c[0]), 6) key of Delta_err, as load_points keys it; fits go through dd_fits_mp |
| `hp/freezing_cut.py` | mixed | delta_all | 4 | 122 127 128 184 | interpolation of c(D), the err term of qd and pinned rows (relative change 1e-14) |
| `hp/freezing_cut_dd.py` | double | delta_all delta_dd | 6 | 146 196 281 337 338 409 | same, for the dd rows |
| `hp/frontier_audit.py` | decimal | delta_all delta_fits | 4 | 194 199 498 502 | round(.,5) keys of delta_fits.csv |
| `hp/i1087/chain_vs_ladder.py` | decimal | delta_all | 3 | 53 61 64 | sorts and matches chain and prediction rows by D |
| `hp/i1087/ladder_band.py` | decimal | ladder_fit_band | 1 | 50 | writes the band's D as the string it reads (D_str); sort key |
| `hp/jump.py` | mixed | delta_all delta_replaced delta_series | 2 | 122 136 | series_delta(D): the row within 1e-9 of D, Delta used as a plan guess |
| `hp/kf21_rows.py` | double | delta_kf21 delta_qd | 3 | 170 216 264 | float keys of probe and onestep D sets, round(.,6) keys |
| `hp/lam_frontier.py` | decimal | delta_all delta_replaced | 1 | 79 | window on chain_fit rows |
| `hp/lam_gauge.py` | mixed | delta_all | 6 | 214 435 440 545 547 549 | float(meta D) of states; rows by repr(float(D)) |
| `hp/largeD_continuation.py` | double | delta_dd | 2 | 101 102 | selects the next points of run up13 |
| `hp/published_vs_series.py` | double | delta_published_compare | 2 | 32 38 | published rows read as mp.mpf(r['D']) (their decimal, right for a published value); our series from dd_fits_mp |
| `hp/release_pairs.py` | decimal |  | 1 | 44 | round(.,6) keys of release steps |
| `hp/review/rv2_data.py` | double | delta_dd | 5 | 71 76 84 101 103 | review of delta_dd.csv against the run files: equality of floats |
| `hp/review/rv2_restarts.py` | double | delta_dd | 1 | 24 | round(float(r[0]), 6) key |
| `hp/sing_data.py` | mixed | delta_all delta_replaced | 1 | 43 | writes the D string unchanged; sort key |
| `hp/stall_summary.py` | double | delta_dd | 1 | 32 | round(.,2) key of sensitivities; nearest D |
| `make_all_values.py` | mixed | delta_all delta_dd_lowD | 1 | 114 | D passes through as its string |
| `solver/rt/rt_run.py` | double | delta_all | 2 | 72 110 | the row within 1e-9 of D |
| `solver/rt/rt_trunc_fit.py` | double | delta_published_compare | 4 | 91 111 264 321 | published-compare rows keyed by D |

## (a) display, label, threshold, c-shaped but quoted coarse

| file | rows | Delta tables named | n | float-D lines | note |
|---|---|---|---|---|---|
| `hp/bmode_check.py` | double | delta_dd | 1 | 63 | prints F against D |
| `hp/delta_correction_check.py` | double | delta_dd | 1 | 165 | reads a column of delta_dd.csv by position |
| `hp/extrap_tail.py` | - |  | 1 | 87 | int(float(D)) key of harmonics_vs_D.csv |
| `hp/formula_cut.py` | double | delta_dd_lowD | 2 | 94 96 | m48 list for a printed comparison with the cut formula |
| `hp/formula_refit.py` | double | delta_all | 2 | 50 52 | float(D) abscissa, weights 1/max(err, 1e-12): dDelta <= 8e-17 is 8e-5 of the weight floor; c-shaped, quoted at 1e-12 or coarser |
| `hp/full_release.py` | decimal |  | 1 | 70 | reference series at the state's D_str |
| `hp/gamma_cut_fit.py` | double |  | 1 | 54 | gamma_all.csv, not Delta; sigma 1e-8 |
| `hp/held_fit.py` | mixed |  | 9 | 72 106 125 136 145 160 234 283 305 | states' D_str; filters |
| `hp/held_grip.py` | - |  | 1 | 44 | writes held_grip.csv |
| `hp/horizon_radius.py` | - |  | 4 | 380 382 450 497 | writes horizon_radius.csv from states |
| `hp/ks_chain.py` | - |  | 1 | 45 | reads horizon_radius.csv |
| `hp/ks_vs_res.py` | - |  | 2 | 38 40 | reads horizon_radius.csv and states |
| `hp/ladder_fit.py` | decimal |  | 1 | 771 | D list of a planned ladder (--D), not a table |
| `hp/lam_gauge_fit.py` | decimal | delta_all | 2 | 88 105 | reads D_str through mp.mpf (exact) |
| `hp/lowD_logslope.py` | double | delta_dd_lowD | 1 | 27 | log-slope of the low-D rows, a difference quotient quoted to 3-4 digits (dDelta <= 1.7e-15 at D 3, Delta 2.4-3.4) |
| `hp/moved_flags.py` | - |  | 1 | 68 | int(float(D)) key of harmonics tables |
| `hp/outers_saved.py` | - |  | 1 | 50 | int(float(D)) key of harmonics tables |
| `hp/plot_big_picture.py` | mixed | delta_all delta_replaced | 15 | 93 95 96 97 99 100 105 110 113 121 128 206 | plot |
| `hp/plot_conditioning.py` | mixed | delta_all delta_replaced | 5 | 87 88 89 90 91 | plot |
| `hp/plot_echo_harmonics.py` | mixed | delta_all | 1 | 55 | plot |
| `hp/plot_error_methods.py` | mixed | delta_all delta_published_compare delta_replaced | 7 | 167 176 180 188 189 192 193 | plot |
| `hp/plot_errors.py` | double | delta_dd | 4 | 52 96 153 174 | plot |
| `hp/plot_fit_steps.py` | mixed | delta_all | 7 | 97 102 104 107 124 224 225 | plot |
| `hp/plot_lowD_sqrt.py` | double | delta_dd_lowD | 1 | 33 | plot |
| `hp/plot_lowD_values.py` | double | delta_dd_lowD | 4 | 43 46 50 51 | plot |
| `hp/plot_point_spacing.py` | double | delta_dd delta_dd_lowD | 4 | 41 42 50 51 | plot |
| `hp/plot_solve_times.py` | double | delta_dd_lowD | 4 | 70 110 112 113 | plot |
| `hp/plot_solver_limits.py` | mixed | delta_all delta_replaced | 3 | 49 51 61 | plot |
| `hp/plot_wave_family.py` | mixed | delta_all | 2 | 90 110 | plot |
| `hp/review/rv2_fits.py` | double | delta_dd | 3 | 39 232 244 | review script RV2: an independent reimplementation of the fits; reads D = float(c[0]) of double rows on purpose and shares no code with the loader; feeds no quoted number |
| `hp/short_forms.py` | double | delta_dd | 1 | 89 | float(c[0]) of fitted coefficients, not D; fits go through dd_fits_mp |
| `hp/step_test.py` | double | delta_dd | 2 | 246 247 | reference Delta(D) from delta_dd local fits, compared at 1e-13 or coarser |
| `hp/wall_model.py` | double | delta_dd | 1 | 79 | max D of a run |
| `solver/basics/eeg_gap.py` | double | delta_all | 2 | 49 65 | mp.mpf(r['D']) abscissa of a fit to dd rows D 10-61.1, evaluated at published D, compared at 1e-6 or coarser |
| `solver/beyond_lc/sens_fit.py` | double | delta_dd | 1 | 26 | fits ln s of the sensitivity, not Delta |
| `solver/factored_horizon_sympy.py` | mixed | delta_all | 3 | 421 429 550 | linear interpolation of Delta(D), used coarse |
| `solver/harmony/dss_explosions/compare.py` | mixed | delta_all | 1 | 8 | compares Delta_q0 to a Hopf point |
| `solver/lit_gaps/eeg_gap_shape.py` | double | delta_published_compare | 1 | 24 | published-minus-ours against D |
| `solver/plot_delta.py` | double | delta_dd | 5 | 76 88 89 144 145 | plot |
| `solver/quadform/algfit.py` | mixed | delta_all delta_replaced | 1 | 71 | D = float(r['D']) abscissa, sigma >= 1e-15: dDelta/sigma <= 0.08, outputs quoted at 1e-11 or coarser |
| `video/quest_large_d.py` | mixed | delta_all | 7 | 39 45 51 54 62 63 80 | video |

## n: not a reader of a Delta table

| file | rows | Delta tables named | n | float-D lines | note |
|---|---|---|---|---|---|
| `hp/data/loader_fix/attrib.py` | double | delta_dd | 1 | 21 | historic loader-fix script: positional read of delta_dd.csv, mp.mpf(text) of Delta |
| `hp/data/loader_fix/cleaning_compare.py` | double | delta_dd | 1 | 20 | historic loader-fix script (as attrib.py) |
| `hp/data/loader_fix/oldrun.py` | double | delta_dd | 1 | 22 | historic loader-fix script (as attrib.py) |
| `hp/dd_fits.py` | - | delta_dd | 1 | 25 | reads data/large_d/cloud_scan_rows.csv, not a Delta table (superseded by dd_fits_mp.py) |
| `hp/fold_mirror.py` | - | delta_series | 1 | 712 | delta_series() is a function of states, not the table |
| `hp/fold_plan.py` | - | delta_series | 2 | 79 92 | delta_series() is a function of states, not the table |
| `solver/matter/ell_fit.py` | - | delta_fits | 3 | 64 65 99 | delta_fits is a local function name |

## Inherit their D from `dd_fits_mp.load_points` (no float-D line of their own)

They read the dd rows through the loader, which keys them by `round(float(c[0]), 6)`. Under the family-aware reading (hp/exact_d.py) the dd rows stay at the double, so their numbers do not change (REPORT.md, section 4).

- `hp/dd_candidates.py` (no Delta table named)
- `hp/dinf_budget.py` (no Delta table named)
- `hp/dinf_check.py` (no Delta table named)
- `hp/fit_residuals.py` (no Delta table named)
- `hp/import_precision.py` (no Delta table named)
- `hp/large_d_extrap.py` (no Delta table named)
- `hp/planted_dinf.py` (no Delta table named)
- `hp/planted_dinf_w67.py` (no Delta table named)
- `hp/plot_heldout.py` (no Delta table named)
- `hp/review/rv2_misc.py` (no Delta table named)
- `hp/transseries_fit.py` (no Delta table named)
- `reproduce.py` (delta_dd)
- `reproduce_readme.py` (delta_all)
- `solver/eeg20/zero_fits.py` (no Delta table named)
- `solver/inner_pert/first_order_fits.py` (delta_dd delta_fits)
- `solver/inner_pert/second_order_fits.py` (delta_dd)
- `solver/quadform/cut_compare.py` (no Delta table named)
- `solver/quadform/formula.py` (no Delta table named)
