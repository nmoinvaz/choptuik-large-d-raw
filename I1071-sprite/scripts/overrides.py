# Manual decisions for the 95 branches the automatic IN rule did not settle.
# class: IN | PART | MISSING | STALE | SCRATCH.  note: what it holds / what is missing / why.
# by: the main commit(s) that decide IN or STALE (checked: ancestors of origin/main).
# cmd: the git command whose output decided it (run from ~/w1071).
# Groups share a stack: a branch whose '+' commits are a subset of another's is listed with it.

O = {}


def put(names, cls, note, by=None, cmd=None, group=None):
    for n in names.split():
        O["origin/" + n] = dict(cls=cls, note=note, by=by or [], cmd=cmd, group=group)


# ---------------------------------------------------------------- IN, edited later in main
put("wip/layer-a-cert-m wip/layer-a-cert-m5 wip/layer-a-lemmas-m", "IN",
    "A_M code and notes are in main; the branch's JSON and log records (ray.json, A_M_box_*.json, logs) differ because "
    "main regenerated them later; its 107-110 new identifiers are all in main, and its 31-33 quoted numbers are all in "
    "main's docs.",
    ["550b8a4f", "4e987d15", "8e35789a"],
    "git log origin/main --oneline -2 -- solver/proof/data/A_M_box_M3_1e-10.json solver/proof/lemma6b1_runs_M3_cert/ray.json  "
    "(merged 550b8a4f/4e987d15 on 2026-10-22, regenerated 8e35789a on 2026-12-03)")
put("wip/loader-fix", "IN",
    "dd_fits_mp.load_points fix merged as c7fc6445; the branch is the pre-merge WIP (LOADER_FIX.md draft, logs).",
    ["c7fc6445"], "git log origin/main -S'read the CSV' --oneline -- hp/dd_fits_mp.py")
put("wip/mixed-precision", "IN",
    "Mixed-precision Newton and notes/MIXED_PRECISION.md are in main; the branch's hp/src lane, field and linalg files "
    "were later moved into multidouble and multishoot.",
    ["d5bdb1a1", "93402cf8"], "git log origin/main -S'newton_mixed' --oneline | tail -2")
put("wip/mode-count", "IN",
    "Unstable-mode count merged as 2ef50229 (notes/MODE_COUNT.md, hp/modecount_*); modecount_cx/lib.rs was edited "
    "afterwards (a5ab4a65 builds it on multishoot 5.3.2).",
    ["2ef50229", "a5ab4a65"], "git log origin/main --oneline -S'Merge the unstable-mode count' | tail -1")
put("wip/layer-b-docs", "IN",
    "Layer B docs are in main (notes/LAYER_B_DOCS.md; PROOF.md, README and paper edited since); only the pre-edit wording differs.",
    ["8c2c30e5", "56554d05"], "git log origin/main --oneline -3 -- notes/LAYER_B_DOCS.md PROOF.md")
put("wip/hp-recip-md", "IN",
    "recip_parts from multidouble's recip module is in main's model.rs; dmat_perturb.py is byte-identical.",
    ["521c2022"], "git show origin/main:hp/src/model.rs | grep -n 'multidouble::recip::recip_parts'")
put("wip/i1124-resid", "IN",
    "HP_TRACE timeline is in main as trace.rs; the multidouble variant pins are superseded.",
    ["08810a64", "e49d1a8f"], "git cat-file -e origin/main:hp/src/trace.rs && git log origin/main --oneline -S'HP_TRACE' | tail -1")

# ---------------------------------------------------------------- STALE
put("wip/i1122-inline", "STALE",
    "Cargo pins of multidouble test variants (release/5.1 baseline, inline-relax A and B) for #1122's timing; main "
    "pins the released multidouble 6.8.0 and AGENTS.md records #1122's result.",
    ["e49d1a8f"], "git log origin/main --oneline -S'multidouble = \"=6.8.0\"' -- hp/Cargo.toml")
put("perf/cauchy-cache-chunks", "STALE",
    "A multidouble branch patch in hp/Cargo.toml for #998's x86 checks; superseded by released multidouble pins.",
    ["e49d1a8f"], "git log origin/main --oneline -S'multidouble = \"=6.8.0\"' -- hp/Cargo.toml")
put("wip/xsolve", "STALE",
    "qsolve and osolve over a generic xsolve (hp/src/{xsolve,qsolve,osolve}.rs): main deleted these engine copies "
    "when hp moved to multishoot.",
    ["1658a4f3", "ba0ec91b"], "git log origin/main --diff-filter=D --oneline -- hp/src/xsolve.rs")
put("wip/junk-projector-od", "STALE",
    "An octo-double projector for the corrector's frozen directions in octo_corrector.py; main forms the frozen rows "
    "with multishoot's exact projector (the commit says it was untested).",
    ["c2be1bef"], "git log origin/main --oneline -S'exact projector' | tail -2")
put("wip/quad-double", "STALE",
    "Quad-double arithmetic (hp/src/qd.rs, qv.rs, exact.rs, v8.rs, qd_tests.rs): main deleted these files when the "
    "arithmetic moved to the multidouble crate; notes/QUAD_DOUBLE.md and qd_check.py are in main.",
    ["93402cf8"], "git log origin/main --diff-filter=D --oneline -- hp/src/qd.rs")
put("docs/agents-coordinate-over-herdr", "STALE",
    "An AGENTS.md section on coordinating runners over herdr; main's AGENTS.md was rewritten on 2026-11-16 and has "
    "no coordination section.",
    ["4461988e", "9b0636b9"], "git log origin/main --oneline -S'agent-msg' -- AGENTS.md | head -3")
put("wip/i349-reproduction", "STALE",
    "reproduce_readme.py is in main; the branch's notes/REPRODUCTION.md (the 2026-11-22 record) was rewritten as "
    "the 2026-12-02/03 record, whose table keeps the dh170 2026-11-22 row (cites this branch).",
    ["8d99ae91", "bf79ccbd"], "git log origin/main --oneline -3 -- notes/REPRODUCTION.md")
put("wip/pade-duals-requote", "STALE",
    "Requotes PADE_FAR_END.md's peak-stage cells after a double-double barrier rerun; main's 0fb2d03b requotes the "
    "same cells after a full double-double rerun. The two differ: P_gap's lower end is 2.2e-7 on the branch, 6.2e-7 in main.",
    ["0fb2d03b"], "git show origin/main:notes/PADE_FAR_END.md | grep -n -F 'P_gap | P_hi/P_lo'")

# ---------------------------------------------------------------- SCRATCH
put("wip/i1169-ctl-api wip/i1169-ctl-apitest wip/i1169-ctl-cxpin wip/i1169-ctl-pin", "SCRATCH",
    "CI control branch: one commit plants a break (form_s calls horizon_lus without its rate, or hp pins multishoot "
    "=5.3.1 with a stale lock) so that the workflow must fail. Its other commit, build.yml's modecount_cx check, is main's 1a06989a.",
    ["1a06989a"], "git log origin/main --oneline -S'Check modecount_cx' -- .github/workflows/build.yml")
put("wip/i1169-hp-testprobe", "SCRATCH",
    "Probe commits 'debug test build of hp on the three hosted runners (not for merge)'; the build.yml change is main's 1a06989a.",
    ["1a06989a"], "git log origin/main --oneline -S'Check modecount_cx' -- .github/workflows/build.yml")
put("perf/hp-link-time", "SCRATCH",
    "A workflow that times hp's Windows build with link.exe against rust-lld, fat against thin LTO; no result recorded in the branch or main.",
    None, "git grep -n -i -E 'rust-lld|link\\.exe' origin/main -- notes README.md  (no hits)")

# ---------------------------------------------------------------- PART
put("wip/modecount-local", "PART",
    "11 of the 12 result rows of hp/data/modecount_results.jsonl are in main (2ef50229). Missing: the D 45.0507 "
    "M 48 kfreeze 13 row with its log, evals.jsonl and state npz (raw output; belongs in the raw-data repository).",
    ["2ef50229"], "git cat-file -e origin/main:hp/data/modecount_D45.0507_M48_evals.jsonl")
put("wip/bench-local", "PART",
    "bench_local.jsonl, .log and _report.txt are identical to main's; only bench_local_runner.log (59 shingles) is missing.",
    None, "git diff --stat origin/main origin/wip/bench-local -- hp/data/bench_variants")
put("wip/m7-radius", "PART",
    "19 raw logs (inner_stokes/logs/hier_nb_M7_local_xi014/016_*, hier_nb_M9_pilot_*): 'M = 7 at xi1 = 0.14 and 0.16: no solve reaches |r3| < 1e-6; "
    "the M = 9 pilot's level 3 does not converge'. Related numbers are quoted in main (notes/P6_scope.md lines 36, 189, 199: level 3's floor against |r3| at xi1 = 0.14, and 'M = 9 needs a ...'); the logs are not in main.",
    None, "git grep -n -E 'M = 9 needs|Level 3 never iterates' origin/main -- notes/P6_scope.md")
put("wip/large-d-form-s", "PART",
    "In main: dmat_perturb.py, taylor_mp_check.py, an earlier horizon_mp_check.py and ks_gate.py (a0b51a25, f937dab2) and the ladder_record.py edits. "
    "Missing: ks_gate.py's downward gate with the m_h control and --ks0 (99b913c1, 155b39cd, 9e146eff, 3b3bfc60), "
    "horizon_mp_check.py's Moebius series in mpmath (mp_mobius, 5b31dedf) and its mutate control (6a6e3faa).",
    ["f937dab2", "a0b51a25"], "git show origin/main:hp/ks_gate.py | grep -c -E 'm_h|ks0'  (0)")
put("wip/i1117-jvp-s", "PART",
    "The relaxed Cauchy products (b8a5e520) are in main as da4fb6c3. Missing: jvp_s, form S's exact Jacobian-vector product, and hp/jvp_s_check.py (#1117).",
    ["da4fb6c3"], "git grep -n 'jvp_s' origin/main -- hp  (no hits)")
put("wip/i1119-relax", "PART",
    "The relaxed Cauchy products are in main (da4fb6c3). Missing: notes/RELAXED_RANGE.md (the cost cliff of the relaxed product past 8192 terms and its "
    "tiling; the float FFT's digit width against its length; timings, #1119) and the multidouble =5.2.0 pin.",
    ["da4fb6c3"], "git cat-file -e origin/main:notes/RELAXED_RANGE.md")
put("wip/i1117-nk", "PART",
    "dmat_perturb.py, taylor_mp_check.py and form_s.py edits are in main. Missing: hp/form_s_nk.py (form S releases by Newton-Krylov with a reused Jacobian) "
    "and notes/FORM_S_NK.md (criterion 5 passes at D 8000; the recommendation stands), plus later horizon_mp_check.py edits (#1117).",
    ["da4fb6c3"], "git cat-file -e origin/main:hp/form_s_nk.py")
put("wip/i1117-nk-fastmul7 wip/i1098-nk-floor", "PART",
    "Same file set as wip/i1117-nk: relaxed products and form_s.py are in main; hp/form_s_nk.py (and on i1098-nk-floor its floor rule and "
    "form_s_nk_floor_test.py) is not.",
    ["da4fb6c3"], "git cat-file -e origin/main:hp/form_s_nk.py")
put("wip/i1178-kstar-gain", "IN",
    "Merged after the snapshot: main's ceb2298a is this commit (kstar_gain.py, kstar_gain_check.py); `git cherry` against origin/main of 2026-12-05 00:06 UTC shows no `+`. "
    "At the snapshot (5f6039a5) the branch read PART: main had gainq.py (24f4151f), the same computation, and lacked kstar_gain.py and kstar_gain_check.py.",
    ["ceb2298a", "24f4151f"], "git cherry origin/main origin/wip/i1178-kstar-gain  (empty after the 2026-12-05 fetch)")

# ---------------------------------------------------------------- MISSING, singles with a result or a tool
put("wip/i668", "MISSING",
    "notes/PADE_FAR_END.md section 19 (#668): the error-weighted far-end estimator, recalibrated on #547's plants; the 35 plants with the frozen "
    "estimator fail C1 and C3 on arcjump. Also solver/inner_amp/pade_farend_w.py (absent from main). Main's PADE_FAR_END.md ends at section 18 (#747).",
    None, "git show origin/main:notes/PADE_FAR_END.md | grep -c '^## 19'  (0); git cat-file -e origin/main:solver/inner_amp/pade_farend_w.py  (absent)")
put("wip/lowd-sonic", "MISSING",
    "notes/LOW_D_SONIC.md and solver/lowd_sonic/ (#997): the sonic closing is a wall of hp's marching curves, not of the family; on warped curves "
    "the same equations converge through it at M 128 (D 3.045 to 3.040, six D below the closing). R1: Delta 2.4464747275327916 at D 3.045, M 320, "
    "6.66e-11 from hp's M 384; M 320 stalls at D 3.04375.",
    None, "git cat-file -e origin/main:notes/LOW_D_SONIC.md")
put("wip/tau-map", "PART",
    "In main: hp/tau_map.py (edited by c267aee4), tau_map_study.py and LOW_D_SPEEDUP.md's step-5 study. Missing: hp/tau_map_solve.py (mapped-grid solves "
    "through solve_point), tau_map_leg_check.py, the --tau_map option, and LOW_D_SPEEDUP.md's 'Step 5, the test: procedure and criteria' and "
    "'results so far' (interim results at D 3.15 and 3.044375).",
    ["c267aee4"], "git show origin/main:notes/LOW_D_SPEEDUP.md | grep -c 'Step 5, the test'  (0)")
put("wip/gpu-feasibility", "MISSING",
    "notes/GPU_FEASIBILITY.md and hp/gpu_probe/ (Metal, CUDA probes): GPU feasibility of multidouble's arithmetic (Metal and C probes, a cargo probe crate).",
    None, "git cat-file -e origin/main:notes/GPU_FEASIBILITY.md")
put("wip/lit-gaps-eeg", "MISSING",
    "notes/LIT_GAPS_EEG.md (#1089 slice 1): the EEG papers' table, NLO condition and horizon branch checked. Main cites it by branch name (LARGE_D_BASICS.md).",
    None, "git cat-file -e origin/main:notes/LIT_GAPS_EEG.md")
put("wip/lit-gaps-larged", "MISSING",
    "notes/LIT_GAPS_LARGED.md (#1089 slice 2): large-D gravity methods and asymptotics against the DSS problem.",
    None, "git cat-file -e origin/main:notes/LIT_GAPS_LARGED.md")
put("wip/large-d-inner", "MISSING",
    "notes/LARGE_D_INNER.md and solver/inner_large_d/ (#1090): the digit loss is a forward-recurrence instability of Track B's affine horizon variable; "
    "a Moebius variable t = (1 - z)/(1 + a z), a = max(8, n/400), keeps the rounding amplification at 3.5 to 120 from D 1000 to 10^4. "
    "main's FACTORED_FORM_S.md cites mobius_mp.py on this branch.",
    None, "git cat-file -e origin/main:notes/LARGE_D_INNER.md")
put("wip/large-d-factored", "MISSING",
    "notes/LARGE_D_FACTORED.md and solver/factored/ (#1088 track B): form S removes the mass mode from both series; at D 100, M 8, double-double "
    "max|F| 1.9e-22; no fixed precision serves every D (the scalar mode's shadow carries 2^(n/2)); jumps in D did not converge.",
    None, "git cat-file -e origin/main:notes/LARGE_D_FACTORED.md")
put("wip/i1129-factored", "MISSING",
    "hp/factored_check.py, factored_solve.py, derive_band1.py, join_start.py and lean/DSS/HookDefect.lean (the hooked series' defect is affine in kappa "
    "below 2N); form_s.rs and python.rs edits track main's.",
    None, "git cat-file -e origin/main:hp/derive_band1.py")
put("wip/i1131-connection", "MISSING",
    "notes/BAND1_CONNECTION.md and solver/factored_s/connection/ (band 1's amplitude against Prop. 4's light-cone coefficient, #1131).",
    None, "git cat-file -e origin/main:notes/BAND1_CONNECTION.md")
put("wip/i1125-fit", "MISSING",
    "hp/ladder_d1e6.py: Delta at D 10^6 from the ladder fit (planted, real, held-out, shift control).",
    None, "git cat-file -e origin/main:hp/ladder_d1e6.py")
put("wip/i1161-extrap-start", "MISSING",
    "hp/extrap_tail.py, outers_saved.py, moved_flags.py, plot_start_error.py: the extrapolated far-point start (#1161).",
    None, "git cat-file -e origin/main:hp/extrap_tail.py")
put("wip/i1162", "MISSING",
    "hp/i1162/: the released states' block layout across D, planted, held-out and hindcast tables (15 CSVs) for the D-range fit (#1162).",
    None, "git cat-file -e origin/main:hp/i1162/layout.py")
put("wip/i1163", "MISSING",
    "hp/i1163/: the predicted far-point state built from #1162's fit (predict_state.py, far_eval.py, outback.py, fit.py).",
    None, "git cat-file -e origin/main:hp/i1163/predict_state.py")
put("wip/i1175-audit", "IN",
    "Merged after the snapshot: main's ee384357..977c17dd (float64_audit.py, float64_audit_table.py, data/float64_audit.csv, bits.yml, findings.csv) are this branch's files, "
    "byte-identical at the tip (`git diff origin/main origin/wip/i1175-audit -- solver/proof/float64_audit.py data/float64_audit.csv` is empty); `git cherry` shows no `+`. "
    "At the snapshot (5f6039a5) the branch read MISSING (10 commits, 2416-line audit table).",
    ["ee384357", "977c17dd"], "git cherry origin/main origin/wip/i1175-audit  (empty after the 2026-12-05 fetch)")
put("wip/i1098-sing", "MISSING",
    "hp/sing_types.py, sing_core.py, sing_noise.py, sing_data.py: typed and rational fits of Delta(D) for its nearest singularity (#1098, in progress). "
    "Main's DD_PARTS.md and ERR_SCATTER.md cite this branch.",
    None, "git cat-file -e origin/main:hp/sing_types.py")
put("wip/i1153-pilot feat/i1153-tilt", "MISSING",
    "hp: a tilted chart for one outward segment (Ctx::tilt, Solver.set_tilt; hp/src/tilt_tests.rs) and, on i1153-pilot, hp/i1153/ (pilot.py, p5_check.py, "
    "tilt_k2.py, delta_csv.py, secant_check.py) (#1153, open). feat/i1153-tilt is the 5-commit subset.",
    None, "git cat-file -e origin/main:hp/src/tilt_tests.rs")
put("wip/i1153-lowerD", "MISSING",
    "notes/LOW_D_CONTINUE.md (design for continuing the family below the closing) and edits to LOW_D_BELOW.md (#1153).",
    None, "git cat-file -e origin/main:notes/LOW_D_CONTINUE.md")
put("wip/i1154-xi", "MISSING",
    "hp/src/python.rs: form S's Python entry points built for M 8 as well, with a bit check before and after (#1154, closed). "
    "33 other commits of this branch are in main (patch-equal).",
    None, "git diff origin/main origin/wip/i1154-xi --stat -- hp/src/python.rs")
put("wip/i1176-pilot", "PART",
    "main's hp/qd_window.py has the kfreeze handling (7 mentions) but no plant option; the branch adds the --plant option (12 mentions) and "
    "more kfreeze options, a 25-line change.",
    None, "git show origin/main:hp/qd_window.py | grep -c -- plant  (0)")
put("wip/i1127-ell-mc", "MISSING",
    "solver/matter/ell_mc_check.py, ell_formS_check.py, ell_mc_states.py: the momentum residual of the l-multiplet in form A (sympy identity), "
    "form S by sympy, E and K responses of band vectors from a stored SVD tail (#1127, closed).",
    None, "git cat-file -e origin/main:solver/matter/ell_mc_check.py")
put("wip/i1156-ellcollapse", "MISSING",
    "solver/matter/ell_vac_dd.py and ell_collapse_dd.py: ell_collapse.py's l = 0 evolution and near-vacuum guard in double-double (#1156, closed).",
    None, "git cat-file -e origin/main:solver/matter/ell_collapse_dd.py")
put("wip/i1135-prop3u", "MISSING",
    "lean/wip/Proposition3Bdd.lean (Proposition 3 with bounded tails that vary with n; paused) and wip/i1135-breakfix's edits to main's "
    "lean/review/MustFail1135{o,d,zc}.lean and proof/FORMAL.md.",
    None, "git cat-file -e origin/main:lean/wip/Proposition3Bdd.lean")
put("wip/i1135-breakfix", "MISSING",
    "Edits to main's lean/review/MustFail1135o.lean, MustFail1135d.lean and MustFail1135zc.lean (29 lines added, 18 removed: the four breaks fail in their "
    "proofs, not on a timeout or name) and proof/FORMAL.md's coverage rule that ci_review checks.",
    None, "git diff --stat origin/main origin/wip/i1135-breakfix -- lean/review proof/FORMAL.md lean/README.md | tail -1")
put("feat/mode-equil", "MISSING",
    "hp/src/python.rs: mode_det equilibrates M(lam) by powers of two before its LU when HP_MODE_EQUIL=1 (D 3.044375: pivots 1e-4 to 4e32 -> ratio about 1e-20) (#1078).",
    None, "git grep -n HP_MODE_EQUIL origin/main -- hp  (no hits)")
put("wip/qd-mode-1082", "MISSING",
    "hp/mode_qd_decide.py (new), edits to hp/mode_qd.py, hp/src/mode_tests.rs and python.rs: the mode matrix at a real rate in quad-double at M 32, 48 and 96, with the decisive test (#1082, closed).",
    None, "git cat-file -e origin/main:hp/mode_qd_decide.py")
put("wip/mode-horizon-1083 wip/i1078-dm", "MISSING",
    "notes/MODE_HORIZON.md (#1083): the matched mode determinant on the horizon side, pass criteria written before the runs. "
    "i1078-dm is the same 18 commits plus one (#1078).",
    None, "git cat-file -e origin/main:notes/MODE_HORIZON.md")
put("wip/ac38-subagent", "MISSING",
    "solver/eeg_profile/finiteD_series.py, plot_finiteD_series.py and an svg: per-harmonic ratios as series in eps, post hoc diagnostics of the limit.",
    None, "git cat-file -e origin/main:solver/eeg_profile/finiteD_series.py")
put("wip/ac53-subagent", "MISSING",
    "solver/inner_pert/nnlo_vs_solution.py and nnlo_closed_form.py edits: the order past the NNLO in the solution comparisons; N3LO term sizes at every D.",
    None, "git diff origin/main origin/wip/ac53-subagent --stat -- solver/inner_pert | tail -1")
put("wip/i259", "MISSING",
    "hp/modecount_cx/src/lib.rs: series-only mode matrix with quad-double Horner sums, quad-double Cauchy products and horizon tangent solves as series_matrix modes (#259, closed). "
    "Main's lib.rs was edited since (a5ab4a65 builds it against multishoot 5.3.2); series_matrix is absent from it.",
    None, "git grep -c series_matrix origin/main -- hp/modecount_cx  (0)")
put("wip/i744 wip/i800", "MISSING",
    "hp --ks_w and --ks_w_from: a weight on the horizon series' order-ks term and on its tail (#744, #800); model.rs, python.rs, qd_residual.rs, anm_run.py, jvp_tests.rs. "
    "main's FACTORED_HORIZON.md quotes runs made with it ('branch wip/i744') but main has no ks_w.",
    None, "git grep -c ks_w origin/main -- hp  (0)")
put("wip/m752-854", "MISSING",
    "newton_od keep_projected: the projected point as ElimO's iterate (#854); main's CRAWL.md says 'wip/m752-854 394e45b0, not merged'.",
    None, "git grep -c keep_projected origin/main -- hp  (0)")
put("wip/xf-884 wip/xf-900", "MISSING",
    "hp/truth_restep.py: a re-stepped state holds its source's values (#884, --held_src) and blends two states of one system (#900); octo_corrector.py edits.",
    None, "git grep -c held_src origin/main -- hp  (0)")
put("wip/xf-902", "MISSING",
    "hp/near_null.py: --ks at the stored z, the grip on Delta, rows by block, the check's verdict in the JSON, --jv=od (#902).",
    None, "git grep -c 'jv=od' origin/main -- hp  (0)")
put("hp/mixed-corrector", "MISSING",
    "octo_corrector.py PinnedO(lu='qd') and anm_run.py --od_lu qd: correct through the quad-double LU; wall takes --strong. "
    "(main's LARGE_D_WALL.md finds lower-precision Newton matrices pay nowhere.)",
    None, "git grep -c od_lu origin/main -- hp  (0)")
put("fix/project-start-pred", "MISSING",
    "anm_run.py --project_start pred and reseed.py: a quad-double start for the corrector's projection (the double-double horizon series is rounding noise past order ~100 near D 229).",
    None, "git grep -c project_start origin/main -- hp  (0)")
put("wip/i713-subagent", "MISSING",
    "octo_corrector.py planted and wall take --reseed_o K and --reseed_start pred.",
    None, "git grep -c -e '--reseed_start' origin/main -- hp/octo_corrector.py  (0)")
put("feat/jet-run-sizes", "MISSING",
    "hp/src/python.rs: jet lanes only at M = 32, 48, 64, 320 and 384 (the release build's size). main's notes/LOW_D.md line 526 says this branch keeps them.",
    None, "git grep -n 'feat/jet-run-sizes' origin/main -- notes")
put("wip/f64-residual", "MISSING",
    "hp/leak_test.py and f64_delta.py, log hp/data/precision_leak/leak_D20-60.log: the double-double solver with one input kept in double (tau-derivative matrix, phase weights, n, "
    "frozen-harmonic projectors) re-solved at D 20, 40, 50, 60: Delta moves by at most 1.1e-15 (the derivative matrix); the others by 1e-19 or less. Not quoted in main.",
    None, "git grep -n -i -E 'leak_test|precision_leak' origin/main -- notes README.md  (no hits)")

# ---------------------------------------------------------------- MISSING, stacks
put("wip/ell1-highD wip/ell1-speed wip/ell1-kappa-mm wip/ell1-rust-b12 wip/i1103-kc-math wip/i1105-u0 wip/i1101-weakdir wip/i1111-stage2 wip/i1115-eig "
    "wip/i1116-coll wip/l1-branch-overlap", "MISSING",
    "The l = 1 (ELL) stack, #1025 and children (#1085, #1101, #1102, #1103, #1105, #1111, #1115, #1116): 11 branches share 62 to 117 of their '+' commits, "
    "i1116-coll (+140) and i1115-eig (+142) are the tips. Missing: matter/ELL_EIG.md, ELL_COLL.md, ELL_ORTH.md, solver/matter/SPEED_ELL1.md, notes/L1_BRANCH_OVERLAP.md, "
    "ELL.md's new sections, ell_eig.py, ell_coll.py, ell_orth.py, ell_delta/ell_dd/ell_ddm/ell_fastm/d18_secant, i1101_weakdir.py, i1103_*.py, i1105_u0.py "
    "and the Rust crate solver/matter/ellrs.",
    None, "git cat-file -e origin/main:matter/ELL_EIG.md", "ELL stack")
put("wip/argcount-m3-bounds wip/excited-zeros wip/excited-zeros-m3 feat/inner-mp wip/value-mp-floor wip/i1080-x2", "MISSING",
    "The argument-count stack (#995, #1021, #1076, #1080, #1084; open and closed): solver/inner_stokes/argcount.py (adaptive winding count of the selection "
    "multiplier's zeros), argcount_merge.py, argcount_samebits.py, inner_mp.py, value_mp.py, zero_mp.py, value_mp_floor_check.py, start_path.py, and "
    "notes/EXCITED_ZEROS_M3.md ('b11-15's +1, undecided, with no M = 5 solution at either radius'). feat/inner-mp and value-mp-floor are the 39-commit tips.",
    None, "git ls-tree origin/main solver/inner_stokes/ | grep -c -E 'argcount|value_mp|inner_mp|zero_mp'  (0)", "argcount stack")
put("claude/qd-horizon-on-main claude/qd-mac-on-main wip/qd-horizon wip/qd-mac wip/t101-mac", "MISSING",
    "The quad-double horizon family (2026-10-25 to 11-02, #22 is a multidouble reference): Solver.residual_qdh and QdhSolver, residual_qd, scan_hp --qdh/--pin_*, "
    "qdh_check, qdh_diag, qdh_delta_check, predictor_diag, corrector_diag, full_step_check, and raw logs hp/data/large_d/t69, t71, t73. Main's QUAD_DOUBLE.md cites "
    "the branch's commits (be10434, 37468e6, dd0186e, 0129a65) as the home of this code; main has none of it. Needs a port to the multishoot engine; the logs belong "
    "in the raw-data repository.",
    None, "git grep -l -E 'residual_qdh|QdhSolver|full_step_check' origin/main -- hp  (only stall_margin.py mentions QdhSolver)", "qd family")
