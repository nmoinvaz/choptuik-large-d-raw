"""mkjobs.py BATCH: writes BATCH.tsv from the list JOBS_BATCH below (id, cap minutes, cwd in the work copy, command)."""
import sys

B1 = [
    ("final_range", 10, "solver/data", "../final_fit.py --range"),
    ("final_plant", 15, "solver/data", "../final_fit.py --plant"),
    ("formula_refit", 10, "solver/data", "../formula_all.py --refit"),
    ("first_order_fits", 10, "solver/inner_pert", "first_order_fits.py"),
    ("entire_omega_planted", 10, "solver/proof", "entire_cert_omega.py planted"),
    ("entire_omega_real", 15, "solver/proof", "entire_cert_omega.py real"),
    ("b5_lip", 10, "solver/proof", "b5_numeric.py lip"),
    ("b5_residual", 10, "solver/proof", "b5_numeric.py residual"),
    ("b5_sizes", 10, "solver/proof", "b5_numeric.py sizes"),
    ("sing_planted_clean", 10, "hp", "singularity_type.py planted --clean"),
    ("sing_planted", 10, "hp", "singularity_type.py planted"),
    ("jet_planted", 15, "hp", "jet_singularity.py planted"),
    ("p2c_boot_identities", 10, "solver/proof/review_p2c", "p2c_b8_boot.py --check=identities"),
    ("p2c_boot_instances", 10, "solver/proof/review_p2c", "p2c_b8_boot.py --check=instances --L0=73.89"),
    ("p2b_lc_cells", 20, "solver/proof/review_p2b", "p2b_lc.py --mode=cells"),
    ("p2c_theta0_planted", 10, "solver/proof/review_p2c", "p2c_theta0.py --planted"),
    ("hier_nb_selftest", 15, "solver/inner_stokes", "hier_nb.py selftest"),
    ("crawl_selftest", 10, "hp", "crawl_probe.py selftest"),
    ("stall_selftest", 10, "hp", "stall_margin.py --selftest"),
    ("lowered_lu_planted", 10, "hp", "lowered_lu.py planted"),
    ("l2_c2_checks", 15, "solver/inner_pert", "l2_c2.py --checks"),
    ("l2_c2_review_selftest", 15, "solver/inner_pert", "l2_c2_review_num.py selftest"),
    ("pade_geometry_selftest", 10, "solver/inner_amp", "pade_geometry.py selftest"),
    ("check_numbers", 25, ".", "check_numbers.py"),
    ("track_c_planted", 10, "hp", "track_c.py planted --out=planted_track_c.txt"),
    ("track_c_real", 10, "hp", "track_c.py real"),
    ("nested_M3", 15, "solver/inner_stokes", "nested.py 2.7264758856 1.0156030949"),
    ("hier_M3", 15, "solver/inner_stokes", "hier.py 3 2.7264758856 1.0156030949"),
    ("first_order_hier_1", 15, "solver/inner_pert", "first_order_hier.py 1"),
    ("first_order_hier_3", 15, "solver/inner_pert", "first_order_hier.py 3"),
]
BATCHES = {"B1": B1}

SWAP_OF = ["final_range", "final_plant", "formula_refit", "stall_selftest", "jet_planted", "sing_planted", "sing_planted_clean",
           "p2c_theta0_planted", "pade_geometry_selftest", "check_numbers", "p2b_lc_cells", "entire_omega_planted", "entire_omega_real",
           "hier_M3", "l2_c2_checks", "l2_c2_review_selftest", "crawl_selftest", "b5_lip"]
BATCHES["B1S"] = [(j[0] + "__swap",) + tuple(j[1:]) for j in B1 if j[0] in SWAP_OF]

OUT = "C:/Users/nathan/AppData/Local/Temp/claude/523dfab21076911b/1a0c5d8e-d913-46b1-bc96-29cee8f668ec/scratchpad/fitaudit/scratch_out"
RAWC = "D:/choptuik-large-d-raw"
B2 = [
    ("export_delta_all", 25, "hp", f"export_delta_all.py {RAWC} --verify"),
    ("highm_jac", 15, "hp", "highm_diag.py jac data/lowD_states/highm_D3.7000_M128.npz 128"),
    ("highm_radius", 15, "hp", "highm_diag.py radius data/lowD_states/highm_D3.7000_M160.npz 160"),
    ("modecount_D8", 15, "hp", "modecount_wind.py data/modecount_state_D8.2500_M32.npz --M=32"),
    ("modecount_D30", 20, "hp", "modecount_wind.py data/modecount_state_D30.0688_M48.npz --M=48"),
    ("largeD_Fratios", 15, "hp", "largeD_Fratios.py"),
    ("step_test_report", 10, "hp", "step_test.py --report"),
    ("anm_resolve73", 15, "hp", f"anm_run.py {RAWC} {OUT}/resolve73 --state T81/conv_pin5_D73.0000_D73.000000.npz --kfreeze 13 --N 24 --corrector od --tol_od 1e-60 --qd_it 12 --threads 2 --steps 0 --save_base 1 --exact_recip 0"),
    ("hier_M5", 15, "solver/inner_stokes", "hier.py 5 2.72 1.0 --fixA"),
    ("l2_c2_planted_lam", 15, "solver/inner_pert", "l2_c2.py 1 --planted-lam"),
    ("entire_cert_default", 15, "solver/proof", "entire_cert.py"),
    ("entire_cert_17", 15, "solver/proof", "entire_cert.py 17 --scan ../inner_amp/scan35J1000"),
    ("b8m_numcheck", 15, "solver/proof", "b8m_numcheck.py 1000 4"),
    ("b5_path", 5, "solver/proof", "b5_path.py --n=1e8"),
    ("p2b_lcj_cells", 15, "solver/proof/review_p2b", "p2b_lcj.py --h=p2b_lc_cells.json"),
    ("p2c_theta0_cert", 15, "solver/proof/review_p2c", "p2c_theta0.py --h=cert"),
    ("reproduce", 25, ".", "reproduce.py"),
]
BATCHES["B2"] = B2

import glob as _glob
_fields = " ".join(sorted(_glob.glob("D:/choptuik-large-d-raw/I126-mac/fields/fields_D*.npz"))[:6])
B4 = [
    ("scan_hp_lowD", 12, "hp", "scan_hp.py scan_out.jsonl data/lowD_states/lowD_D4.0000_M48.npz 3.98 --dD 0.01 --M 48 --allow_unraw"),
    ("lowD_highM_pilot", 15, "hp", "lowD_highM.py --start_w data/lowD_states/lowDhm_D3.3000_M128.npz --start_n data/lowD_states/lowDhm_D3.3000_M160.npz --Ms 128,160 --dD 0.05 --D_end 3.2 --hours 0.2 --point_hours 0.1 --out scratch_lowDhm.jsonl --points scratch_lowDhm_points.jsonl --allow_unraw"),
    ("lowD_dd_mixed", 15, "hp", "lowD_dd.py lowdd_out.jsonl --start data/lowD_states/lowDv_D3.7000_M48.npz --D 3.69 --Ms 48 --nodes 0.005,0.01,0.02,0.05,0.1,0.16,0.23,0.3,0.4,0.5,0.6,0.7,0.8 --kcs 100 --ks 250 --tol_step 1e-30 --tol 1e-28 --allow_unraw"),
    ("css_fit_default", 5, "solver/matter", "css_fit.py"),
    ("form_s_check", 10, "hp", "form_s.py check data/modecount_state_D61.0264_M48_kf13.npz --kfreeze 13"),
    ("nnlo_planted", 10, "solver/inner_pert", f"nnlo_closed_form.py planted {_fields}"),
    ("stall_summary_T76", 5, "hp", "stall_summary.py D:/choptuik-large-d-raw/T76"),
    ("lam_fold_real", 30, "hp", "lam_fold_fit.py real --json=scratch_lam_fold.json"),
]
BATCHES["B4"] = B4

_fields2 = " ".join(p.replace("\\", "/") for p in sorted(_glob.glob("D:/choptuik-large-d-raw/I126-mac/fields/fields_D*.npz"))[:6])
B5 = [
    ("lowD_highM_pilot2", 15, "hp", "lowD_highM.py --start_w data/lowD_states/lowDhm_D3.3000_M128.npz --start_n data/lowD_states/lowDhm_D3.3000_M160.npz --Ms 128,160 --dD 0.05 --D_end 3.2 --hours 0.2 --point_hours 0.1 --out data/scratch_lowDhm.jsonl --points data/scratch_lowDhm_points.jsonl --allow_unraw"),
    ("lowD_dd_mixed2", 15, "hp", "lowD_dd.py lowdd_out.jsonl --start data/lowD_states/lowDv_D3.7000_M48.npz --D 3.69 --Ms 48 --nodes 0.005,0.01,0.02,0.05,0.1,0.16,0.23,0.3,0.4,0.5,0.6,0.7,0.8 --kcs 100 --ks 250 --tol_step 1e-30 --tol 1e-28"),
    ("nnlo_planted2", 10, "solver/inner_pert", f"nnlo_closed_form.py planted {_fields2}"),
]
BATCHES["B5"] = B5

import re as _re
_all = sorted((p for p in _glob.glob("D:/choptuik-large-d-raw/I126-mac/fields/fields_D*.npz") if float(_re.search(r"fields_D([\d.]+)\.npz", p.replace("\\", "/")).group(1).rstrip(".")) >= 20), key=lambda p: float(_re.search(r"fields_D([\d.]+)\.npz", p.replace("\\", "/")).group(1).rstrip(".")))
_all = " ".join(p.replace("\\", "/") for p in _all)
B6 = [("nnlo_planted3", 15, "solver/inner_pert", f"nnlo_closed_form.py planted {_all}")]
BATCHES["B6"] = B6

B8 = [
    ("kantorovich_analyse", 15, "hp", "kantorovich_log.py analyse data/corrector_attempts.csv --train I603-win2 --held I461-win2-crawlJ,I603-win2-new --h_star 0.31"),
    ("final_fit_default", 15, "solver/data", "../final_fit.py"),
    ("check_numbers_full", 40, ".", "check_numbers.py --full"),
    ("lam_fold_planted", 20, "hp", "lam_fold_fit.py planted D:/choptuik-large-d-raw --json=scratch_lam_planted.json"),
    ("pade_twin_peak_peak", 10, "solver/inner_amp", "pade_twin_peak.py peak"),
    ("fit_ne_default", 10, "solver", "fit_ne.py"),
]
BATCHES["B8"] = B8
BATCHES["B8S"] = [(j[0] + "__swap",) + tuple(j[1:]) for j in B8]

B12 = [
    ("export_delta_plain", 15, "hp", "export_delta_all.py D:/choptuik-large-d-raw"),
    ("export_interp_check", 15, "hp", "export_delta_all.py D:/choptuik-large-d-raw --interp_check"),
    ("export_lam_screen", 15, "hp", "export_delta_all.py D:/choptuik-large-d-raw --lam_screen"),
    ("crawl_iterate", 12, "hp", "crawl_probe.py iterate D:/choptuik-large-d-raw I603-win2/chain_ns/anm_pin3_D253.8825.npz --a 0.05429687500004832 --jet I603-win2/chain_ns/jet_pin3_D253.8825.npz --check_pred I603-win2/chain_ns/pred_pin3_D253.9368.npz --out scratch_crawl --threads 2 --strong 4 --steps 2 --allow_unraw"),
]
BATCHES["B12"] = B12

RC = "D:/choptuik-large-d-raw"
B14 = [
    ("sonic_valley_planted", 10, "hp", "sonic_valley.py planted"),
    ("fold_cancel_coeffs", 15, "hp", f"fold_cancel.py coeffs {RC} --json=scratch_fc_coeffs.json"),
    ("fold_cancel_planted", 15, "hp", f"fold_cancel.py planted {RC} --json=scratch_fc_planted.json"),
    ("fold_cancel_real", 15, "hp", f"fold_cancel.py real {RC} --json=scratch_fc_real.json"),
    ("near_amp_planted", 15, "hp", f"near_amp.py planted {RC} --json=scratch_na_planted.json"),
    ("near_amp_posthoc", 15, "hp", f"near_amp.py posthoc {RC} --json=scratch_na_posthoc.json"),
    ("plan_split_posthoc", 15, "hp", f"plan_split.py {RC} posthoc --dir=data --json=scratch_ps_posthoc.json"),
    ("taylor_predict", 15, "hp", f"taylor_predict.py {RC} scratch_tp.jsonl --folder T75 --degree 16 --hs 0.5,1 --threads 2"),
    ("branch_radius", 15, "hp", f"branch_radius.py {RC} --folder T75 --degree 16 --out scratch_br.json"),
]
BATCHES["B14"] = B14
BATCHES["B14S"] = [(j[0] + "__swap",) + tuple(j[1:]) for j in B14]

B16 = [("scan_hp_lowDv", 12, "hp", "scan_hp.py scan_out2.jsonl data/lowD_states/lowDv_D3.7000_M48.npz 3.68 --dD 0.01 --M 48 --allow_unraw")]
BATCHES["B16"] = B16

if __name__ == "__main__":
    name = sys.argv[1]
    with open(name + ".tsv", "w", encoding="utf-8", newline="\n") as fh:
        for j in BATCHES[name]:
            fh.write("\t".join(str(x) for x in j) + "\n")
    print(len(BATCHES[name]), "jobs written to", name + ".tsv")
