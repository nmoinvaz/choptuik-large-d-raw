import csv, os, sys
R = "/home/sprite/w1319"
H = "cd hp && "
rows = []   # file(or pattern), class, maker, command, note, evidence
def add(f, cls, maker, cmd, note, ev): rows.append((f, cls, maker, cmd, note, ev))
IT, NT, HD = "maker in the tree", "maker not in the tree", "by hand"

add("hp/data/chart_offset_w56.csv", IT, "hp/i1302/chart_offset_score.py",
    H + "python3 i1302/chart_offset_score.py --u320 U320.json --u384 U384.json --csv data/chart_offset_w56.csv",
    "U320 and U384 are the M 320 and M 384 records of the stage 2 test (raw-data repository, I1302 folders)",
    "commit 4b848cc1 says chart_offset_score.py takes --csv; header = the script's --csv columns")
add("hp/data/corrector_attempts.csv", IT, "hp/kantorovich_log.py",
    H + "python3 kantorovich_log.py parse LOG --sample NAME --csv data/corrector_attempts.csv --append 1",
    "one parse per sample, appended; LOG is anm_run.py's log; same table as raw I655-mac/corrector_attempts.csv",
    "commit 93df5d3c adds both; notes/CORRECTOR_BASIN.md; header = the script's columns (17 of 17)")
add("hp/data/i1153_sigma_by_M.csv", IT, "hp/i1153/sigma_by_M.py",
    H + "python3 i1153/sigma_by_M.py DIR data/i1153_sigma_by_M.csv",
    "DIR is I1153-mm5/out/weak of the raw-data repository", "commit b4d1f9ae message; usage line of the script")
add("hp/data/i1153_weak_rule.csv", IT, "hp/i1153/weak_rule_csv.py",
    H + "python3 i1153/weak_rule_csv.py DIR data/i1153_weak_rule.csv",
    "DIR is I1153-dh610/nh/D3.010875 of the raw-data repository", "commit a47b815d message; usage line of the script")
add("hp/data/stretched_*_mconv.csv", IT, "hp/i1302/mconv.py",
    H + "python3 i1302/mconv.py RAW --point w56 --csv data/stretched_w56_mconv.csv",
    "one table per --point (w56, w66, w102, w102s4, w126s4); RAW is the raw-data repository checkout",
    "commits 446c77e7, e173c59b, cf5519ee; usage line of the script names data/stretched_<point>_mconv.csv")
add("hp/data/tmap_walk_lowD.csv", IT, "solver/lowd_form/pulse_forms.py",
    "python3 solver/lowd_form/pulse_forms.py tmap STATE.npz [...] --csv=hp/data/tmap_walk_lowD.csv",
    "the ten walk states W2 to W66, stored states of the raw-data repository",
    "commit 9c370561 message (pulse_forms.py tmap gains --csv); notes/LOW_D_FORM_S.md; header = the script's 8 of 8 columns")
add("hp/i1095/probe_*.csv", IT, "hp/i1095/run_probes.sh",
    "cd hp/i1095 && bash run_probes.sh OUTDIR RAW",
    "ladder_fit.py probe --csv writes each table into OUTDIR and collate.py, at the end of the script, copies them here; RAW holds I1098-mac-a/ladder_records; same files as raw I1095-mac-probes/",
    "commit 1fb0b533 message; run_probes.sh header; collate.py")
add("hp/i1107/data/I1107-dh610_step2_bar3b_*.csv", IT, "hp/i1107/negn_poscheck.py",
    H + "python3 i1107/negn_poscheck.py OUT --tag hp --write CMP.csv",
    "copy of raw I1107-dh610/step2/bar3b_hp16j11.csv and _hp16j9.csv; OUT is the march's output folder",
    "commit 66e53f71; notes/NEG_N.md names negn_poscheck.py and the bar3b files; --write prints the same 8 columns")
add("hp/i1107/data/I1107-dh610_step2_planted3.csv", HD, "hand",
    "none",
    "copy of raw I1107-dh610/step2/planted3.csv; the rows were typed from the logs of raw run_planted.sh, which runs hp/i1107/negn_cont.py planted bratu|pole --path arc|fix [--criteria pole|bratu]; no script that writes the CSV is in either repository",
    "raw I1107-dh610/step2/run_planted.sh runs the solves and writes logs only; its folder holds no .py")
add("hp/i1107/data/I1107-dh610_step3_pin*.csv", IT, "hp/i1107/negn_pin.py",
    H + "python3 i1107/negn_pin.py ... --out OUT --tag pin",
    "negn_pin.py writes OUT/<tag>.csv; copies of raw I1107-dh610/step3/pin320/pin.csv and pin16j11/pinc.csv",
    "commit 66e53f71; negn_pin.py docstring and --tag/--csv defaults; notes/NEG_N.md")
add("hp/i1107/data/I1107-mac_step2_validation_D30*.csv", HD, "hand",
    "none",
    "copies of raw I1107-mac/step2/validation_D30.csv and validation_D30_jP.csv, typed from raw I1107-mac/step2/validation/*.log; each row names the commit of its code",
    "no script in either repository writes them; the logs hold the quoted Delta values")
add("hp/trackb2/trackb2_hsing_*.csv", IT, "hp/trackb2/plot_hsing.py",
    H + "python3 trackb2/plot_hsing.py TRACE.log LABEL=RUN.json [...] --csv=trackb2/trackb2_hsing --radius",
    "_steps and _trace without --radius; _radius with it; the run files are in the raw-data repository",
    "commits 8c8e2e4f and ece46dcb; plot_hsing.py docstring")
add("hp/trackb2/trackb2_m16_*.csv", IT, "hp/trackb2/plot_m16.py",
    H + "python3 trackb2/plot_m16.py DECAY.txt LABEL=PATH.log [...] --csv=trackb2/trackb2_m16",
    "writes _decay, _predict and _path", "commit 7bbe8b67; plot_m16.py docstring")
add("solver/data/lowd_form_scaling.csv", IT, "solver/lowd_form/scaling.py",
    "python3 solver/lowd_form/scaling.py measure STATE.npz [...] --csv=solver/data/lowd_form_scaling.csv",
    "one STATE.npz per row, stored states of the raw-data repository",
    "commit 43d42709 message; scaling.py usage; header = the script's 11 of 11 columns")
add("solver/harmony/brownian/data/alpha_max_singularity.csv", IT, "solver/harmony/brownian/make_outputs.py",
    "python3 solver/harmony/brownian/make_outputs.py series_a.csv series_b.csv sing_a.csv sing_b.csv out_series.csv out_sing.csv",
    "out_sing.csv is this table; the inputs are analyze_center.py's outputs for the two centers", "make_outputs.py docstring; header = its 10 of 10 columns")
add("solver/harmony/brownian/data/ks_continuation_ext.csv", NT, "raw:AC23c-sprite1/summarize_ext.py",
    "none",
    "summarize_ext.py assembles it from atD_p2.jsonl and ks_continuation_ext_pairs.csv (rel_diff_110_150); same file as raw AC23c-sprite1/ks_continuation_ext.csv; ks_arc.py atD makes the jsonl",
    "commit 9b78d276 message names ks_arc.py; the raw script's docstring lists this table and its columns")
add("solver/harmony/implosion/data/implosion_lpath_*.csv", IT, "solver/harmony/implosion/nr2/lpath_tables.py",
    "python3 solver/harmony/implosion/nr2/lpath_tables.py RAWDIR --out OUTDIR",
    "writes lpath_A.csv and lpath_B.csv, here renamed with the prefix implosion_; RAWDIR holds path_{A,B}_N{151,201}.jsonl",
    "commit 7c054785; lpath_tables.py docstring")
add("solver/harmony/implosion/data/implosion_nonradial_counts.csv", IT, "solver/harmony/implosion/euler_nonradial_tables.py",
    "python3 solver/harmony/implosion/euler_nonradial_tables.py COUNTS_DIR solver/harmony/implosion/data/implosion_nonradial_counts.csv",
    "COUNTS_DIR is raw AC75b-sprite3/counts", "commit 9ac7751b; notes/HARMONY.md names euler_nonradial_tables.py for it")
add("solver/harmony/implosion/data/implosion_nonradial_counts_l17_64.csv", IT, "solver/harmony/implosion/euler_nonradial_tables.py",
    "python3 solver/harmony/implosion/euler_nonradial_tables.py COUNTS_DIR solver/harmony/implosion/data/implosion_nonradial_counts_l17_64.csv",
    "COUNTS_DIR is raw AC75d-dh370/counts", "notes/HARMONY.md: from euler_nonradial_tables.py on raw AC75d-dh370/counts")
add("solver/harmony/implosion/data/implosion_nonradial_nr2.csv", IT, "solver/harmony/implosion/nr2/nr2_csv.py",
    "python3 solver/harmony/implosion/nr2/nr2_csv.py FINAL.json solver/harmony/implosion/data/implosion_nonradial_nr2.csv",
    "FINAL.json is polish/final_eigenvalues.json of the second implementation's runs", "notes/HARMONY.md; nr2_csv.py docstring")
add("solver/harmony/implosion/data/implosion_nonradial_numbers.csv", HD, "hand",
    "none",
    "q, v0, the l = 1 modes, the roots for l = 1 to 8, the axial eigenvalues and the sonic resonances, typed from the logs named in raw AC75b-sprite3/README.md; same file as raw AC75b-sprite3/nonradial_numbers.csv",
    "raw README: the roots come from roots_two_res.log, complex_root_l2.log and complex_roots_l3to8.log; no script writes the CSV")
add("solver/harmony/implosion/data/implosion_radial_counts.csv", IT, "solver/harmony/implosion/euler_radial_tables.py",
    "python3 solver/harmony/implosion/euler_radial_tables.py counts DIR solver/harmony/implosion/data/implosion_radial_counts.csv",
    "DIR holds the radial_count_*.json files", "notes/HARMONY.md line on euler_radial_tables.py counts and roots")
add("solver/harmony/implosion/data/implosion_radial_roots_n*.csv", IT, "solver/harmony/implosion/euler_radial_tables.py",
    "cd solver/harmony/implosion && python3 euler_radial_tables.py roots --n=3 data/implosion_radial_roots_n3.csv",
    "no input; --n=5 for the other. The docstring writes `--n N`, but the script reads only `--n=N`",
    "notes/HARMONY.md; euler_radial_tables.py roots()")
add("solver/harmony/larson_penston/data/yahil_family.csv", IT, "solver/harmony/larson_penston/yahil_table.py",
    "cd solver/harmony/larson_penston && python3 -I yahil_table.py $R/raw/A256_all.jsonl --digits 25 --csv data/yahil_family.csv",
    "R is the raw-data repository's AC29-sprite4 folder", "notes/HARMONY.md gives this command")
add("solver/inner_pert/data/growth_count.csv", IT, "solver/inner_pert/growth_count.py",
    "python3 solver/inner_pert/growth_count.py table solver/inner_pert/data/growth_count.csv FILE.json [...]",
    "FILE.json are the --out files of growth_count.py count and root, in the raw-data repository",
    "growth_count.py usage line; header = its 14 of 14 columns; GAMMA.md")
add("solver/matter/data/fluid_css_b_modes.csv", IT, "solver/matter/fluid_css_b_modes_csv.py",
    "python3 solver/matter/fluid_css_b_modes_csv.py DIR solver/matter/data/fluid_css_b_modes.csv",
    "DIR is the raw folder of the branch run", "commit 354035d8; notes/HARMONY.md names the script")
add("solver/matter/data/fluid_css_ec_branch.csv", NT, "raw:AC78b-sprite2/work/ec_modes.py",
    "none",
    "the same table is raw AC78b-sprite2/ec_branch.csv, a merge of fluid_css_ec_modes.py, _ec_poles.py and _ec_gap.py outputs (the branch's ec_cont.py records) with columns renamed; the merging script is not in either repository",
    "commit b0ecd612; the header's columns come from those scripts' records; no script holds the merged header")
add("solver/matter/data/fluid_css_hunterA.csv", IT, "solver/matter/fluid_css_tables.py",
    "python3 solver/matter/fluid_css_tables.py DIR solver/matter/data/fluid_css_hunterA.csv [KAPPA.json ...]",
    "DIR holds the stored solutions of fluid_css_hunter.py", "commit 9e6c0a58; fluid_css_tables.py docstring")
add("solver/matter/data/fluid_css_mode_counts.csv", IT, "solver/matter/fluid_css_counts_run.py",
    "cd solver/matter && python3 fluid_css_counts_run.py LABEL K SOL.json RES OUT.csv",
    "appends one row per contour; the committed table concatenates the runs of both resolutions", "commit b0ecd612; fluid_css_counts_run.py docstring; header = its 16 of 16 columns")
add("solver/matter/data/fluid_css_spurious.csv", IT, "solver/matter/fluid_css_spurious.py",
    "cd solver/matter && python3 fluid_css_spurious.py LABEL K SOL.json OUT.csv [N ...]",
    "one run per solution; the committed table concatenates them", "commit b0ecd612; fluid_css_spurious.py docstring")
add("hp/data/nec_angle.csv", NT, "raw:I1150-mac/nec_angle.py",
    "bash I1150-mac/run_all.sh, then python3 nec_report.py . (raw-data repository, from I1150-mac)",
    "hp/nec_angle.py reproduces the alpha columns from the states, one state per call; centre_tail is not reproduced there",
    "commit f1bd2239 message: raw I1150-mac 9c35df1e; the raw folder holds nec_angle.py, nec_report.py and nec_angle.csv")
add("tests/gmpy2_backend/runs.csv", IT, "tests/gmpy2_backend/runs_csv.py",
    "python3 tests/gmpy2_backend/runs_csv.py SCRATCH tests/gmpy2_backend/runs.csv",
    "SCRATCH holds the outputs of run.sh (runs/) and run_script.sh (scripts/), which are not committed; the 45th table: t5's substring count matched runs.csv inside float64_audit_runs.csv",
    "commit da66db2f; runs_csv.py docstring and its columns")
# order of the 44 check
if __name__ == "__main__":
    out = sys.argv[1]
    with open(out, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(["file", "class", "maker", "command", "evidence"])
        for r in rows: w.writerow([r[0], r[1], r[2], r[3], r[5] + "; " + r[4]])

    import fnmatch
    reg = sorted(rows, key=lambda r: r[0])
    with open(sys.argv[2], "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(["file", "maker", "command", "note"])
        for r in reg:
            cmd = "" if r[3] == "none" else r[3]
            w.writerow([r[0], r[2], cmd, r[4]])
    # one row per unnamed file for tables.csv
    names = open("/home/sprite/out1319/unnamed.txt").read().split() + ["tests/gmpy2_backend/runs.csv"]
    with open(sys.argv[3], "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(["file", "class", "maker", "command", "evidence"])
        seen = set()
        for n in names:
            hits = [r for r in rows if fnmatch.fnmatchcase(n, r[0]) or (r[0].count("[") and fnmatch.fnmatchcase(n, r[0]))]
            assert len(hits) == 1, (n, [h[0] for h in hits])
            r = hits[0]; seen.add(r[0])
            w.writerow([n, r[1], r[2], r[3], r[5] + "; " + r[4]])
        assert seen == {r[0] for r in rows}, {r[0] for r in rows} - seen
