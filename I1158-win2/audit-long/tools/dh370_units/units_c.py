# Third batch: lemmas_M_runs, start_cover, entire_cert, trunc and the lemma6b1_runs logs that are not equal to a
# step 5 log. Commands are the inventory's templates, the notes' command forms (P5_*.md, B_tail_M7.md, A_lemmas_M.md)
# or the scripts' own usage lines; `equal` confirms a mapping, `differs` is checked by hand.
UNITS = []
RAW = "/home/nathan/Source/choptuik-large-d-raw"
X3 = ("2.7264758856311463335934955261561100705557331671411,"
      "1.0156030948577872100059533565790022881883333496973,"
      "0.14441947847010155933389143095194965903793037966287,0.011087425888116783540971263261694760868044985018780")


def U(id, fam, cmd, outs, exp=0, limit=None):
    UNITS.append({"id": id, "fam": fam, "cmd": cmd, "outs": outs, "exp": exp, "limit": limit or 1800})


def L(id, fam, log, cmd, extra=(), skip_first=False, limit=None):
    """stdout and stderr of `$PY cmd` go to <log>; extra outputs are written by the command itself."""
    o = [(log, None, {"skip_first": True})] if skip_first else [log]
    U(id, fam, f"$PY {cmd} > {log} 2>&1; exit 0", o + list(extra), limit=limit)


LM = "lemmas_M_runs/"
# lemmas_M_runs
L("c_arc_M3", "lemmas_M", LM + "arc_diagnostic_M3_row11.log", "lemma6b1_estimate_M.py --M=3 --arc=26.98 --h=1e-8")
L("c_arc_M1", "lemmas_M", LM + "arc_diagnostic_M1_row11.log", "lemma6b1_estimate_M.py --M=1 --arc=24.94 --h=1e-9")
L("c_estimate_M3", "lemmas_M", LM + "estimate_M3.log", f"lemma6b1_estimate_M.py --M=3 --json={LM}estimate_M3.json",
  [LM + "estimate_M3.json"])
L("c_probe_M3", "lemmas_M", LM + "probe_M3.log", "lemma6b1_cover_M.py probe --M=3")
L("c_probe_row10_1e-3", "lemmas_M", LM + "probe_M3_row11_1e-3.log", "lemma6b1_cover_M.py probe --M=3 --rad=1e-3 --rows=10")
for rad in ("1e-4", "2e-5"):
    L("c_probe_row11_" + rad, "lemmas_M", LM + f"probe_M3_row11_{rad}.log",
      f"lemma6b1_cover_M.py probe --M=3 --rad={rad} --rows=11")
L("c_zero_M3", "lemmas_M", LM + "hier_M3_zero.log",
  f"refine_zero_M.py --M=3 --A=2.726475886 --wf=1.015603095 --x=0.144419478,0.011087426 --json={LM}zero_M3.json",
  [LM + "zero_M3.json"])
L("c_zero_M5", "lemmas_M", LM + "zero_M5.log",
  f"refine_zero_M.py --M=5 --A=2.718579189 --wf=0.999228404 --x=0.149203575,0.014719052,0.008405347,0.001470345 "
  f"--json={LM}zero_M5.json", [LM + "zero_M5.json"], limit=1800)
L("c_check_m1", "lemmas_M", LM + "check_m1.log", "fixed_point_M.py --check-m1")
U("c_centre_guards", "lemmas_M", f"RAW={RAW} bash centre_guards.sh > {LM}centre_guards.log 2>&1; exit 0",
  [LM + "centre_guards.log"], limit=1800)
U("c_fp_guards", "lemmas_M", f"RAW={RAW} bash fixed_point_guards.sh > {LM}fixed_point_guards.log 2>&1; exit 0",
  [LM + "fixed_point_guards.log"], limit=1800)
L("c_c1check_M3", "lemmas_M", LM + "c1check_M3_cert.log",
  f"lemma6b1_cover_M.py c1check --M=3 --h=1.1e-9 --tag=_cert --x={X3}")
for M, rp, js in ((3, "0.1", "lemma6_sector_M3_rp0.1_1e-6"), (5, "0.08", "lemma6_sector_M5_rp0.08_1e-6")):
    L(f"c_sector_M{M}", "lemmas_M", LM + js + ".log",
      f"lemma6_sector_M.py --M={M} --rp={rp} --k=20 --box=1e-6 --Z=0.004489 --json={LM}{js}.json", [LM + js + ".json"])
# start_cover
L("c_sc_M5_rerun", "start_cover", "logs/start_cover_M2.log", "start_cover_M2.py --rerun")
L("c_sc_M5_boxes", "start_cover", "logs/start_cover_M2_boxes.log", "start_cover_M2.py --box=data/A_M2_box_M5_1e-9.json")
L("c_sc_M5_selftest", "start_cover", "logs/start_cover_M2_selftest.log", "start_cover_M2.py --selftest")
L("c_sc_M3_rerun", "start_cover", "logs/start_cover_M3.log", "start_cover_M2.py --box=data/A_M_box_M3_1e-10.json --rerun")
L("c_sc_M3_1e-9", "start_cover", "logs/start_cover_M3_1e-9.log", "start_cover_M2.py --box=data/A_M_box_M3_1e-9.json --rerun")
L("c_sc_M3_overlap", "start_cover", "logs/start_cover_M3_mut_overlap.log",
  "start_cover_M2.py --box=data/A_M_box_M3_1e-10.json --rerun --mutate=overlap")
L("c_sc_M3_selftest", "start_cover", "logs/start_cover_M3_selftest.log",
  "start_cover_M2.py --box=data/A_M_box_M3_1e-10.json --selftest")
# entire_cert
for K, sc in ((18, "scan37J1250"), (19, "scan39J1250"), (20, "scan41J1250"), (21, "scan43J1250"), (22, "scan45J1250")):
    L(f"c_ec_K{K}", "entire_cert", f"logs/entire_cert_K{K}.log", f"entire_cert.py {K} --scan ../inner_amp/{sc}")
for K, sc in ((18, "scan37J1000"), (19, "scan39J1000")):
    L(f"c_ec_K{K}_J1000", "entire_cert", f"logs/entire_cert_K{K}.log", f"entire_cert.py {K} --scan ../inner_amp/{sc}")
for m in ("planted", "real"):
    L(f"c_eco_{m}", "entire_cert", f"logs/entire_cert_omega_{m}.log", f"entire_cert_omega.py {m}",
      [f"logs/entire_cert_omega_{m}.json"], skip_first=True)
    L(f"c_eco_check_{m}", "entire_cert", f"logs/entire_cert_omega_check_{m}.log", f"entire_cert_omega_check.py {m}",
      skip_first=True)
L("c_eco_probe", "entire_cert", "logs/entire_cert_omega_probe.log", "entire_cert_omega_probe.py", skip_first=True)
U("c_rig_planted", "entire_cert",
  "( for m in none disc rho tail coef; do echo \"=== mutate: $m\"; "
  "if [ $m = none ]; then $PY entire_cert_rig.py planted; else $PY entire_cert_rig.py planted --mutate=$m; fi; "
  "echo \"exit $?\"; done ) > logs/entire_cert_rig_planted.log 2>&1; exit 0", ["logs/entire_cert_rig_planted.log"])
L("c_rig_K17", "entire_cert", "logs/entire_cert_rig_K17.log",
  "entire_cert_rig.py real ../inner_amp/scan35J1000 17 11.4 0.749 4.38 --rho=1e-3")
L("c_rig_K18", "entire_cert", "logs/entire_cert_rig_K18.log",
  "entire_cert_rig.py real ../inner_amp/scan37J1000 18 12.0 0.774 4.46 --rho=1e-3")
# trunc
J = "_J500_w1.0000.json"
L("c_trunc_M3", "trunc", "trunc_M3.log", "amp_trunc.py 3 13 500", ["trunc_M3_K13" + J])
L("c_trunc_M5", "trunc", "trunc_M5.log", "amp_trunc.py 5 13 500", ["trunc_M5_K13" + J])
L("c_trunc_hier_M1", "trunc", "trunc_hier_M1.log", "amp_trunc_hiermodel.py 1 5 500", ["trunc_hier_M1_K5" + J])
L("c_trunc_hier_M3", "trunc", "trunc_hier_M3.log", "amp_trunc_hiermodel.py 3 9 500", ["trunc_hier_M3_K9" + J])
FIRST = ["c_trunc_hier_M3", "c_zero_M5", "c_trunc_M5", "c_trunc_M3"]
