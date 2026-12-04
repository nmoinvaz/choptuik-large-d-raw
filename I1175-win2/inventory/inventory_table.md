| # | check | items | kind | producing script(s) | command (usage line or documented command) | found by |
|---|---|---|---|---|---|---|
| 1 | `lemma_lc_theta` | 2 | S | solver/proof/b8m_lc.py | python3 b8m_lc.py 4 73.89 --rA=2e-6 --rW=2e-6 --lip --log=b8m_lc_K4.log (proof/B_chain.md:582) | notes command |
| 2 | `b7_chain` | 13 | S | solver/proof/b7_adjoint.py, solver/proof/b7_ift.py, solver/proof/b5_jump.py | b7_adjoint.py box / adjoint, b7_ift.py, b5_jump.py (proof/B_chain.md section 8 commands) | notes command |
| 3 | `data_points` | 5 | S | hp/export_dd.py | cd hp && python3 export_dd.py [scan_dir] [--allow_drop] [--raw ROOT] | adding commit (weak) |
| 4 | `formula_dd` | 4 | S | solver/formula_all.py, hp/export_dd.py | python3 ../formula_all.py --refit (from solver/data); hp/export_dd.py for the points | docstring |
| 5 | `t79_values` | 11 | S | hp/export_lowD.py | cd hp && python3 export_lowD.py [--raw ROOT] | docstring of the sibling check |
| 6 | `d5_two_codes` | 8 | C | solver/data_all.py / in process: solver/data_all.py |  | docstring |
| 7 | `qd_values` | 7 | S | hp/export_qd.py | cd hp && python3 export_qd.py ../../choptuik-large-d-raw (the raw-data clone; folders I940-dh610, I940-mac, | docstring |
| 8 | `lowD_305` | 6 | S | hp/export_lowD.py | cd hp && python3 export_lowD.py [--raw ROOT] | docstring |
| 9 | `lowD_limits` | 12 | S | hp/plot_lowD_limits.py, hp/plot_lowD_values.py | python3 plot_lowD_limits.py [RAWDIR]; C_DELTA of plot_lowD_values.py | docstring |
| 10 | `published_gamma` | 255 | S | hp/compare_gamma_published.py | cd hp && python3 compare_gamma_published.py # writes the CSV | docstring |
| 11 | `published_matter` | 16 | S | solver/matter/compare_published_matter.py | python3 solver/matter/compare_published_matter.py RAW write the table | docstring |
| 12 | `echo_shapes` | 10 | S | hp/plot_echo.py | python3 plot_echo.py [RAWDIR] [-o echo_shapes.svg] RAWDIR defaults to ../../choptuik-large-d-raw, beside the … | docstring |
| 13 | `hopf_law` | 21 | S | hp/hopf_amp_mode.py | amplitude_law() of hp/hopf_amp_mode.py on hp/data/echo_shapes.csv (written by hp/plot_echo.py) | docstring |
| 14 | `formula_table` | 4 | S | solver/formula_all.py | python3 ../formula_all.py [--refit / --exact] (from solver/data) | docstring of formula_refit |
| 15 | `formula_refit` | 10 | C | solver/formula_all.py / in process: solver/formula_all.py | the check calls formula_all.exact_refit(), planted_exact(), exact_restart_spread() (mpmath) | the check |
| 16 | `ratio_law_drift` | 3 | S | solver/harmony/stokes/second_zero.py |  | docstring |
| 17 | `other_matter_css` | 9 | S | solver/matter/css_fit.py, solver/matter/css_table.py, solver/matter/complex_css.py | css_fit.py [BG.jsonl] [GAMMA.jsonl]; css_table.py; css_bg_k0.jsonl by complex_css.py | docstring |
| 18 | `other_matter_ell` | 12 | S | solver/matter/ell_validate.py, solver/matter/ell_fit.py, solver/matter/ell_march.py, solv… | ell_validate.py D seedfile kc; ell_fit.py; ell_march.py (march_l1kc23hi.jsonl); ell_table.py | docstring |
| 19 | `other_matter_sigma` | 13 | S | solver/matter/sigma_runs.py, solver/matter/sigdss_etac.py, solver/matter/sigdss_diff.py, … | sigma_runs.py d4; sigdss_etac.py; sigdss_diff.py; sigdss_fit.py (matter/SIGMA_DSS.md:332) | docstring |
| 20 | `formula_cut` | 4 | S | hp/formula_cut_fit.py, hp/formula_cut.py | cd hp && python3 formula_cut_fit.py [--K 28] [--ns -9] [--data-commit SHA] [--verify] / cd hp && python3 form… | docstring |
| 21 | `f64_dinf_range` | 7 | C | solver/final_fit.py / in process: solver/final_fit.py | the check calls final_fit.step_converged() and limit_range(); python3 ../final_fit.py --range | docstring |
| 22 | `lowD_logslope` | 7 | C | hp/lowD_logslope.py, hp/plot_lowD_values.py / in process: hp/lowD_logslope.py, hp/plot_lo… | the check calls lowD_logslope.table(3.3) on hp/data/delta_dd_lowD.csv | docstring |
| 23 | `lowD_formula_bound` | 2 | S | hp/plot_lowD_values.py, hp/export_lowD.py | cd hp && python3 export_lowD.py && python3 plot_lowD_values.py | docstring |
| 24 | `gamma_formula_dd` | 2 | S | hp/gamma_dd.py, solver/rational_fit.py | gamma_batch.py for the points; the stored rational gamma coefficients | docstring of the producer |
| 25 | `loader_exact` | 2 | C | hp/dd_fits_mp.py, hp/export_dd.py / in process: hp/dd_fits_mp.py | python3 dd_fits_mp.py [Dmin] [Dmax_fit] [--clean] [--pred=D1,D2,...] [--mixed] [--scan=DIR] [--dmax=D] / pyth… | adding commit (weak) |
| 26 | `parts_exact` | 5 | C | hp/dd_parts.py / in process: hp/dd_parts.py | python3 dd_parts.py check [--mutate=text/source] [--root=DIR] exit 1 on any failure | docstring |
| 27 | `gamma_points` | 3 | S | hp/gamma_dd.py, hp/gamma_batch.py | python3 gamma_batch.py OUT.jsonl [--procs=N] [STATE.npz ...] | docstring of the producer |
| 28 | `gamma_tau_3044` | 5 | S | hp/export_lowD.py | cd hp && python3 export_lowD.py [--raw ROOT] | docstring |
| 29 | `dinf_quotes` | 24 | S | hp/review/rv2_fits.py, hp/planted_dinf.py | the 48-fit range is read from hp/review/rv2_fits_rules.log (rv2 independent refit; the command is not recorde… | adding commit / inference (weak) |
| 30 | `planted_grid` | 5 | C | hp/planted_dinf.py, hp/dinf_budget.py / in process: hp/planted_dinf.py | python3 planted_dinf.py --selftest (seconds); the grid of dinf_budget.py | docstring |
| 31 | `omega_quotes` | 3 | A | - | arithmetic on the constants DINF and BAR of check_numbers.py (2 pi / Delta_inf) | the check |
| 32 | `selection_range` | 32 | S | solver/inner_amp/planted_k22.py, solver/inner_amp/planted_k21.py, solver/inner_amp/plante… | the combine stage of each planted_kNN.py (planted_checks_kNN.json) | docstring |
| 33 | `pilot_agreement` | 25 | C | solver/inner_amp/pilot_agreement.py / in process: solver/inner_amp/pilot_agreement.py | python3 pilot_agreement.py # K 35, 37, 39 from scan{K}J1000/*_p960.json and scan{K}J1250/*.json | docstring |
| 34 | `k20_gate` | 11 | C | solver/inner_amp/sigma_err_fit.py / in process: solver/inner_amp/sigma_err_fit.py | python3 sigma_err_fit.py FILE --a1-from FILE2 # errors of FILE; exit 1 if err_top > 1e-10 /sigma_top/ | docstring |
| 35 | `k19_amend2` | 14 | C | solver/inner_amp/sigma_err_fit.py / in process: solver/inner_amp/sigma_err_fit.py | python3 sigma_err_fit.py FILE --a1-from FILE2 # errors of FILE; exit 1 if err_top > 1e-10 /sigma_top/ | docstring |
| 36 | `k21_gate` | 6 | C | solver/inner_amp/sigma_err_fit.py / in process: solver/inner_amp/sigma_err_fit.py | python3 sigma_err_fit.py FILE --a1-from FILE2 # errors of FILE; exit 1 if err_top > 1e-10 /sigma_top/ | docstring |
| 37 | `k21_hedge_nodes` | 8 | C | solver/inner_amp/sigma_err_fit.py / in process: solver/inner_amp/sigma_err_fit.py | python3 sigma_err_fit.py FILE --a1-from FILE2 # errors of FILE; exit 1 if err_top > 1e-10 /sigma_top/ | docstring |
| 38 | `large_d_walls` | 12 | S | hp/wall_model.py | cd hp && python3 wall_model.py ../../choptuik-large-d-raw [--svg large_d_walls.svg] [--json data/large_d_wall… | docstring |
| 39 | `pole_c_orders` | 6 | S | hp/pole_c_orders.py | python3 hp/pole_c_orders.py RAW | docstring |
| 40 | `dropoffs` | 11 | S | hp/plot_dropoffs.py | cd hp && python3 plot_dropoffs.py [../../choptuik-large-d-raw/T76] (that folder is the default) | docstring |
| 41 | `k21_stages` | 180 | S | solver/inner_amp/planted_k21.py | nice -n 10 python3 planted_k21.py STAGE | docstring of the producer |
| 42 | `k22_stages` | 188 | S | solver/inner_amp/planted_k22.py | nice -n 10 python3 planted_k22.py STAGE | docstring of the producer |
| 43 | `p5_sigma22` | 16 | C | solver/proof/entire_cert.py, solver/inner_amp/sigma_err_fit.py / in process: solver/inner… | python3 entire_cert.py [K] [--scan DIR] (default K 12 on scan25phys; --scan ../inner_amp/scan35J1000 17 / pyt… | docstring |
| 44 | `p5_sigma21` | 9 | S | solver/proof/entire_cert.py | python3 entire_cert.py [K] [--scan DIR] (default K 12 on scan25phys; --scan ../inner_amp/scan35J1000 17 | docstring |
| 45 | `p5_sigma20` | 12 | C | solver/proof/entire_cert.py, solver/inner_amp/sigma_err_fit.py / in process: solver/inner… | python3 entire_cert.py [K] [--scan DIR] (default K 12 on scan25phys; --scan ../inner_amp/scan35J1000 17 / pyt… | docstring |
| 46 | `k19_converge_nodes` | 35 | S | solver/inner_amp/planted_k19.py, solver/inner_amp/amp_flint_par.py | planted_k19.py converge; the node files by amp_flint_par.py wf K J bits --procs N --fit phys | docstring |
| 47 | `k19_real` | 31 | S | solver/inner_amp/planted_k19.py | nice -n 10 python3 planted_k19.py real | docstring of the producer |
| 48 | `k19_stages` | 107 | S | solver/inner_amp/planted_k19.py | nice -n 10 python3 planted_k19.py STAGE [--scratch DIR] (stages: converge, plants, real, ring, calib, recompl… | docstring of the producer |
| 49 | `k20_stages` | 166 | S | solver/inner_amp/planted_k20.py | nice -n 10 python3 planted_k20.py STAGE | docstring of the producer |
| 50 | `homega` | 15 | S | solver/proof/homega_interp.py | python3 homega_interp.py planted | docstring |
| 51 | `first_order` | 11 | S | solver/inner_pert/first_order_fits.py | python3 first_order_fits.py (log solver/inner_pert/logs/first_order_fits.log) | docstring of the producer |
| 52 | `gamma_slope` | 2 | S | hp/gamma_compare.py | python3 gamma_compare.py GAMMA_DD.jsonl [more.jsonl ...] > hp/data/local/gamma_compare.txt | docstring of the producer |
| 53 | `gamma_free_fit` | 6 | C | hp/gamma_dd.py, hp/gamma_batch.py | the check refits hp/data/gamma_dd.jsonl in mpmath (no float64 by design); the rows by gamma_batch.py OUT.json… | docstring |
| 54 | `gamma_free_fit_la` | 6 | C | hp/gamma_compare.py / in process: solver/proof/la.py | python3 gamma_compare.py GAMMA_DD.jsonl [more.jsonl ...] | docstring |
| 55 | `five_harmonics` | 4 | S | solver/inner_stokes/hier.py | python3 hier.py 5 --schur (log hier_M5_full_schur.log; commit f507fa22 "T22 (b) hier.py M 5 full --schur log") | adding commit (weak) |
| 56 | `certificate` | 5 | C | solver/proof/mutation_controls.py, solver/proof/krawczyk.py, solver/proof/validated_int.p… | the check assembles solver/proof/validated_int_krawczyk_1e-9.json with mutation_controls.assemble (python-fli… | the check |
| 57 | `lemma6b1` | 5 | S | solver/proof/lemma6b1_cover.py | python3 lemma6b1_cover.py rows ; check -> lemma6b1_check_1e-9.json (docstring of lemma6b1_cover.py) | docstring |
| 58 | `short_forms` | 4 | C | hp/short_forms.py / in process: hp/dd_fits_mp.py, hp/short_forms.py | cd hp && python3 short_forms.py [--selftest] | docstring |
| 59 | `gamma_35` | 2 | S | hp/export_lowD.py, hp/plot_lowD_values.py | cd hp && python3 export_lowD.py [--raw ROOT] / cd hp && python3 export_lowD.py && python3 plot_lowD_values.py… | adding commit (weak) |
| 60 | `solver_limits` | 8 | C | hp/plot_solver_limits.py / in process: hp/plot_solver_limits.py | cd hp && python3 plot_solver_limits.py [RAWDIR] [-o solver_limits.svg] | docstring |
| 61 | `chain_reach` | 1 | S | hp/export_delta_all.py | cd hp && python3 export_delta_all.py RAWDIR [--verify] [--mutate=dd/qd/pinned/pinned_qd/gap/neighbours/cross | adding commit (weak) |
| 62 | `jet_634` | 88 | S | hp/jet_singularity.py | python3 jet_singularity.py planted [--case T3/T4] [--mutate drop_pole/drop_near] | docstring |
| 63 | `lam_gauge_table` | 36 | C | hp/lam_gauge.py, solver/rt/mu_check.py, hp/lam_gauge_fit.py / in process: hp/lam_gauge_fi… | python3 hp/lam_gauge.py show STATE.npz ... lam_g, Delta and mu = lam_g Delta / (4 pi) of each state / python3… | docstring |
| 64 | `chain_dM_table` | 50 | S | hp/chain_dM.py | cd hp && python3 chain_dM.py run RAW OUTDIR STATE [STATE ...] [--Mhi=48] [--threads=4] [--it=16] [--tol=1e-30] | docstring |
| 65 | `sigma_ms` | 78 | S | matter/sigma_ms/tables.py, matter/sigma_ms/fit_min.py | python3 matter/sigma_ms/tables.py ../choptuik-large-d-raw [--csv matter/sigma_ms/data/delta_eta.csv] / python… | docstring |
| 66 | `sigma_lam` | 54 | S | matter/sigma_ms/mode_table.py | python3 matter/sigma_ms/mode_table.py ../choptuik-large-d-raw [--folder I918-mac] [--Dmin 9] | docstring |
| 67 | `sigma_chain13` | 88 | S | matter/sigma_ms/chain_table.py, matter/sigma_ms/mode_table.py | python3 matter/sigma_ms/chain_table.py ../choptuik-large-d-raw [--folder I916-mac] [--eta 0.3] [--sigdss solv… | docstring |
| 68 | `figure_front` | 7 | C | hp/chain_front.py, hp/export_delta_all.py / in process: hp/chain_front.py, hp/export_delt… | cd hp && python3 chain_front.py [top/fits] prints D and the state / cd hp && python3 export_delta_all.py RAWD… | docstring |
| 69 | `chain_frontier` | 2 | S | hp/export_delta_all.py | cd hp && python3 export_delta_all.py RAWDIR [--verify] [--mutate=dd/qd/pinned/pinned_qd/gap/neighbours/cross | docstring |
| 70 | `proposed_readme` | 27 | C | hp/export_delta_all.py, hp/track_c.py, hp/fold_table.py / in process: hp/export_delta_all… | cd hp && python3 export_delta_all.py RAWDIR [--verify] [--mutate=dd/qd/pinned/pinned_qd/gap/neighbours/cross … | docstring |
| 71 | `series_rows` | 6 | C | hp/track_c.py / in process: hp/dd_parts.py | cd hp && python3 track_c.py planted [--out=FILE] P0-P4 on the real D grid with noise N(0, sigma) | docstring |
| 72 | `full_solves` | 25 | S | hp/ladder_fit.py, hp/export_delta_all.py | cd hp && python3 ladder_fit.py real --out data/ladder_fit_real.json (plot_ladder_fit.py docstring); export_de… | docstring of the plotter |
| 73 | `pinned_frontier` | 4 | S | hp/export_delta_all.py | cd hp && python3 export_delta_all.py RAWDIR [--verify] [--mutate=dd/qd/pinned/pinned_qd/gap/neighbours/cross | docstring |
| 74 | `table_errs` | 4 | S | hp/export_delta_all.py | cd hp && python3 export_delta_all.py RAWDIR [--verify] [--mutate=dd/qd/pinned/pinned_qd/gap/neighbours/cross | docstring |
| 75 | `lam_gauge_errs` | 2 | S | hp/lam_gauge.py | python3 hp/lam_gauge.py show STATE.npz ... lam_g, Delta and mu = lam_g Delta / (4 pi) of each state | docstring |
| 76 | `lam_fold` | 34 | S | hp/lam_fold_fit.py | cd hp && python3 lam_fold_fit.py planted RAWDIR [--json=OUT] the plants first (exits 1 when a verdict is not … | docstring |
| 77 | `lam_singularity` | 41 | S | hp/singularity_type.py, hp/lam_singularity.py | python3 singularity_type.py planted [--clean] [--mutate=move] / cd hp && python3 lam_singularity.py control R… | docstring |
| 78 | `fold_separation` | 16 | S | hp/fold_cancel.py | cd hp && python3 fold_cancel.py coeffs RAWDIR [--json=OUT] the inputs: b1, b3, b5 of each series at each base | docstring |
| 79 | `near_amp` | 21 | S | hp/near_amp.py | cd hp && python3 near_amp.py planted RAWDIR [--json=OUT] plants of known amplitude at each base (exits 1 on a… | docstring |
| 80 | `fold_separation_free` | 12 | S | hp/fold_separation.py | cd hp && python3 fold_separation.py planted RAWDIR [--json=OUT] the plants (exits 1 on a fail) | docstring |
| 81 | `plan_split` | 18 | S | hp/plan_split.py | cd hp && python3 plan_split.py RAWDIR D0 [--threads=4] [--its=16] [--json=OUT] [--mutate=V] | docstring |
| 82 | `t4fit` | 14 | S | hp/jet_singularity.py | python3 jet_singularity.py planted [--case T3/T4] [--mutate drop_pole/drop_near] | docstring |
| 83 | `ks_vs_res` | 7 | S | hp/ks_vs_res.py | cd hp && python3 ks_vs_res.py [--csv=data/ks_vs_res.csv] [--mutate=ks] | docstring |
| 84 | `table_errs_all` | 13 | S | hp/export_lowD.py | cd hp && python3 export_lowD.py [--raw ROOT] | docstring |
| 85 | `pinned_qd_second` | 7 | S | hp/export_pinned_qd.py | cd hp && python3 export_pinned_qd.py RAWDIR [--verify] [--mutate=repr] | docstring |
| 86 | `pinned_qd_table` | 82 | S | hp/export_pinned_qd.py | cd hp && python3 export_pinned_qd.py RAWDIR [--verify] [--mutate=repr] | docstring |
| 87 | `profile_table` | 25 | S | hp/largeD_F_all.py | cd hp && python3 largeD_F_all.py OUT.csv STATE.npz [STATE.npz ...] | docstring |
| 88 | `ell_table` | 12 | S | solver/matter/ell_table.py | python ell_table.py (data from ell_fit / the l1 runs) | docstring |
| 89 | `d4_ladder` | 7 | S | hp/lowD_highM.py, hp/export_lowD.py | lowD_highM.py (lift_D4_points.jsonl); cd hp && python3 export_lowD.py [--raw ROOT] | adding commit (weak) |
| 90 | `rt_delta_d4` | 11 | S | hp/compare_published.py | cd hp && python3 compare_published.py | docstring |
| 91 | `gamma_61` | 2 | S | hp/gamma_dd.py, hp/gamma_batch.py | python3 gamma_batch.py OUT.jsonl [--procs=N] [STATE.npz ...] | docstring of the producer |
| 92 | `saved_states` | 3 | A | hp/build.sh, hp/scan_hp.py | count of hp/data/states/*.npz and their D (a file listing) | the check |
| 93 | `held_release` | 8 | S | hp/export_delta_all.py | cd hp && python3 export_delta_all.py RAWDIR [--verify] [--mutate=dd/qd/pinned/pinned_qd/gap/neighbours/cross | adding commit (weak) |
| 94 | `m5_structure_harmonic_rows` | 4 | S | solver/proof/certify_M2_fd.py | python3 certify_M2_fd.py structure 5 --centre=data/A_M_refine_M5_d.json --fd=data/A_M2_fd_M5.json (proof/A_M2… | notes command |
| 95 | `m5_plan_schur` | 4 | S | solver/proof/certify_M.py | python3 certify_M.py plan --centre=data/A_M_refine_M3_c.json > logs/A_M_plan_M3.log (proof/A_M.md:589); M 5: … | notes command |
| 96 | `m5_enclosure` | 4 | S | solver/proof/certify_M2.py | python3 certify_M2.py krawczyk --box=data/A_M2_box_M5_1e-10.json ... > logs/A_M2_krawczyk_M5_1e-10.log (proof… | notes |
| 97 | `m3_enclosure` | 8 | S | solver/proof/certify_M.py, solver/proof/certify_M_recheck.py | python3 certify_M.py krawczyk --box=data/A_M_box_M3_1e-10.json --hier (proof/A_M.md:332); certify_M_recheck.p… | notes command |
| 98 | `first_order_lam` | 4 | S | solver/inner_pert/first_order_hier.py | python3 -u first_order_hier.py M [--xi1=0.2] [--rtol=1e-12] (notes/FIRST_ORDER.md section 8) | notes |
| 99 | `sigma_fold` | 5 | S | solver/matter/sigma_fold.py | python3 sigma_fold.py (matter/SIGMA.md:233) -> solver/matter/data/sigma_fold_eta0.14.jsonl | notes |
| 100 | `css_omega` | 10 | S | solver/matter/css_fit.py | python3 css_fit.py [BG.jsonl] [GAMMA.jsonl] | docstring |
| 101 | `css_lambda_table` | 25 | S | solver/matter/css_fit.py | python3 css_fit.py [BG.jsonl] [GAMMA.jsonl] -> css_fit_k1.json | docstring |
| 102 | `fold_mirror` | 45 | S | hp/fold_mirror.py | cd hp && python3 fold_mirror.py planted RAWDIR [--json=OUT] [--shift=0.01 --usable=..] [--bases=..] [--points… | docstring |
| 103 | `fold_plan` | 27 | S | hp/fold_plan.py | cd hp && python3 fold_plan.py planted RAWDIR [--json=OUT] | docstring |
| 104 | `track_c_fold` | 18 | S | hp/track_c_fold.py | cd hp && python3 track_c_fold.py [run] [--out=FILE] [--Ds=259,260,...] (run is the default) | docstring |
| 105 | `theorem_A5` | 28 | S | solver/proof/certify_M2.py, solver/proof/lemma6b1_cover_M.py, solver/proof/start_cover_le… | certify_M2.py krawczyk (log); lemma6_sector_M5 by start_cover_lemmas_M.py; lemma6b1_cover_M.py constants | adding commit (weak) |
| 106 | `eeg2026_delta_inf` | 2 | A | - | arithmetic on a published number (mu_0 = 0.130818 of arXiv:2611.07007, Eq. 7) | the check |
| 107 | `eeg_profile_sec7` | 7 | S | solver/eeg_profile/tuned_profile.py | python3 tuned_profile.py --A 2.72 > solver/eeg_profile/data/tuned_profile_A2.72.txt (the file names scan45J12… | the file header + producer docstring |
