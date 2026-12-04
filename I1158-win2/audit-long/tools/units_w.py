# win2's batch of #1158's audit: the stored outputs under solver/proof that dh370's audit skipped as over 30 minutes (34 files in
# 14 units). Same unit format as units_a.py to units_k.py (id, family, cmd, outputs, expected exit, limit in s); `keep` names files
# written fresh and kept without a comparison. Every command's own exit code goes to rcs.txt (kept); the unit then exits 0, as the
# `; exit 0` of dh370's L() does. Commands: the inventory's and proof/A_M.md, A_M2.md, A_lemmas_M.md's command forms; the reasons
# for each one are in the README.
UNITS = []
P3 = ("2.7264758856311463335934955261561100705557331671411,1.0156030948577872100059533565790022881883333496973,"
      "0.14441947847010155933389143095194965903793037966287,0.011087425888116783540971263261694760868044985018780")
H = 3600


def U(id, fam, cmd, outs, limit, keep=()):
    UNITS.append({"id": id, "fam": fam, "cmd": cmd, "outs": list(outs), "exp": 0, "limit": limit, "keep": list(keep) + ["rcs.txt"]})


def seq(*steps):
    """every step runs whatever the earlier ones exit; its exit code is appended to rcs.txt"""
    return "; ".join(f'{c}; echo "{n} $?" >> rcs.txt' for n, c in steps) + "; exit 0"


# M = 5 point-certificate box runs of proof/A_M.md (the first-order certificate fails here, T33): the command lines of outputs2.tsv
BOX = "$PY certify_M.py box 5 --centre=data/A_M_refine_M5_d.json --use_out"
for nm, h, w in [("1e-12a", "1e-12", "1e-18,1e-21"), ("1e-12b", "1e-12", "1e-18,1e-22"), ("3e-11", "3e-11", "3e-17,3e-21")]:
    U(f"w_A_M_box_M5_{nm}", "A_M",
      seq(("box", f"{BOX} --h={h} --w={w} --out=data/A_M_box_M5_{nm}.json --log=logs/A_M_box_M5_{nm}.log > box.out 2>&1")),
      [f"logs/A_M_box_M5_{nm}.log"], 8 * H, keep=[f"data/A_M_box_M5_{nm}.json", "box.out"])

# D2's M = 5 controls of proof/A_M2.md section 5: the mutated box, then d2check, d2mid and krawczyk on it (d2check must fail)
for m in ("w0", "chart"):
    bx = f"S/{m}.json"
    U(f"w_A_M2_box_M5_1e-10_mut_{m}", "A_M2",
      seq(("box", f"mkdir -p S; $PY certify_M2.py box 5 --chart=data/A_M2_chart_M5.json --h=1e-10 --w=1e-18,1e-19 --mutate={m} "
                  f"--out={bx} --log=logs/A_M2_box_M5_1e-10_mut_{m}.log > box.out 2>&1"),
          ("d2check", f"$PY certify_M2.py d2check --box={bx} --fd=data/A_M2_fd_M5.json > logs/A_M2_d2check_M5_1e-10_mut_{m}.log 2>&1"),
          ("d2mid", f"$PY review_M2_d2mid.py {bx} data/A_M2_fd_M5.json > logs/A_M2_d2mid_M5_1e-10_mut_{m}.log 2>&1"),
          ("krawczyk", f"$PY certify_M2.py krawczyk --box={bx} > logs/A_M2_krawczyk_M5_1e-10_mut_{m}.log 2>&1")),
      [f"logs/A_M2_{k}_M5_1e-10_mut_{m}.log" for k in ("box", "d2check", "d2mid", "krawczyk")], 5 * H, keep=[bx, "box.out"])

# the M = 3 outer series at K = 100 (stored run 2243 s). No command is recorded; the stored JSON records prec 512 (the script's default
# is 400: a first run of this unit without --prec compared 3598 of 10810 leaves different, the radii, and is kept in results_old/superseded/)
U("w_b3_outer_M3_K100", "b3", seq(("outer", "$PY b3_outer_M.py 3 100 --prec=512 > b3_outer_M3_K100.log 2>&1")),
  ["b3_outer_M3_K100.log", "b3_outer_M3_K100.json"], 3 * H)

# the M = 5 hierarchical truncation (about 85 min); the cut log is the first run, cut by a container restart: every one of its lines
# must be in the new log
U("w_trunc_hier_M5", "trunc", seq(("trunc", "$PY amp_trunc_hiermodel.py 5 13 500 > trunc_hier_M5.log 2>&1")),
  ["trunc_hier_M5.log", "trunc_hier_M5_K13_J500_w1.0000.json", ("trunc_hier_M5.log", "trunc_hier_M5_cut.log", {"rsubset": True})], 4 * H)

# lemma 6b_1's 178 discs (M = 1): rows 0 to 10 one after the other, as in the stored log, on a run directory of their own
# (--tag=_repro: `rows` and `row` otherwise read the stored runs)
U("w_lemma6b1_rows", "lemma6b1",
  seq(("ray", "mkdir -p lemma6b1_runs; $PY lemma6b1_cover.py ray --tag=_repro > ray_repro.out 2>&1"),
      *[(f"row{j}", f"$PY lemma6b1_cover.py row --j={j} --tag=_repro >> lemma6b1_runs/rows.log 2>&1") for j in range(11)]),
  ["lemma6b1_runs/rows.log"], 12 * H, keep=["lemma6b1_runs_repro/ray.json", "ray_repro.out"])

# the certified M = 3 cover: the C^1 ray run and row 11 (inventory steps cover_M3_ray and cover_M3_row11)
C3 = f"--M=3 --h=1.1e-9 --tag=_cert --x={P3}"
U("w_cover_M3_cert", "lemma6b1_M",
  seq(("ray", f"$PY lemma6b1_cover_M.py ray --c1 {C3} > lemmas_M_runs/cover_M3_cert_ray.log 2>&1"),
      ("row11", f"$PY lemma6b1_cover_M.py row {C3} --j=11 > lemmas_M_runs/cover_M3_cert_row11.log 2>&1")),
  ["lemmas_M_runs/cover_M3_cert_ray.log", "lemmas_M_runs/cover_M3_cert_row11.log"], 3 * H,
  keep=["lemma6b1_runs_M3_cert/ray.json", "lemma6b1_runs_M3_cert/row_11.json"])

# lemma 6a pilots (proof/A_lemmas_M.md): from xi1 = 0.2, from 0.3 at the hier.py zero (G_slow not proved), from 0.3 at the certificate's p^
PJ = "$PY lemma6_jump_M.py --M=3 --pilot=1e-10"
U("w_lemma6a_pilot_xi0.2", "lemma6a",
  seq(("pilot", f"{PJ} --xi1=0.2 --rho=0.2 --save-B=lemmas_M_runs/lemma6a_pilot_M3_B.json "
                f"--json=lemmas_M_runs/lemma6a_pilot_M3_xi0.2.json > lemmas_M_runs/lemma6a_pilot_M3_xi0.2.log 2>&1")),
  ["lemmas_M_runs/lemma6a_pilot_M3_xi0.2.log", "lemmas_M_runs/lemma6a_pilot_M3_xi0.2.json", "lemmas_M_runs/lemma6a_pilot_M3_B.json"], 3 * H)
U("w_lemma6a_pilot_xi0.3", "lemma6a",
  seq(("pilot", f"{PJ} --xi1=0.3 --rho=0.2 > lemmas_M_runs/lemma6a_pilot_M3_xi0.3.log 2>&1")),
  ["lemmas_M_runs/lemma6a_pilot_M3_xi0.3.log"], 3 * H)
U("w_lemma6a_pilot_xi0.3_phat", "lemma6a",
  seq(("pilot", f"{PJ} --xi1=0.3 --rho=0.2 --x={P3} --json=lemmas_M_runs/lemma6a_pilot_M3_xi0.3_phat.json "
                f"> lemmas_M_runs/lemma6a_pilot_M3_xi0.3_phat.log 2>&1")),
  ["lemmas_M_runs/lemma6a_pilot_M3_xi0.3_phat.log", "lemmas_M_runs/lemma6a_pilot_M3_xi0.3_phat.json"], 2 * H)

# the hull method of 6b_1 at M = 3 (kept for the record; fails on row 11): the ray run (which also writes ray_partial.json) and row 11
# from the hull, at h = 1e-9 and 1e-8. The stored cover_M3_row11.log is the h = 1e-9 log.
U("w_hull_M3_h1e-9", "lemma6b1_M",
  seq(("ray", "$PY lemma6b1_cover_M.py ray --M=3 --h=1e-9 > lemmas_M_runs/cover_M3_ray.log 2>&1"),
      ("row11", "$PY lemma6b1_cover_M.py row --M=3 --j=11 --h=1e-9 > lemmas_M_runs/cover_M3_row11_h1e-9_hullrestart.log 2>&1")),
  ["lemmas_M_runs/cover_M3_ray.log", "lemma6b1_runs_M3/ray.json", "lemma6b1_runs_M3/ray_partial.json",
   "lemmas_M_runs/cover_M3_row11_h1e-9_hullrestart.log",
   ("lemmas_M_runs/cover_M3_row11_h1e-9_hullrestart.log", "lemmas_M_runs/cover_M3_row11.log", {})], 2 * H,
  keep=["lemma6b1_runs_M3/row_11.json"])
U("w_hull_M3_h1e-8", "lemma6b1_M",
  seq(("ray", "$PY lemma6b1_cover_M.py ray --M=3 --h=1e-8 > lemmas_M_runs/cover_M3_ray_h1e-8.log 2>&1"),
      ("row11", "$PY lemma6b1_cover_M.py row --M=3 --j=11 --h=1e-8 > lemmas_M_runs/cover_M3_row11_h1e-8_hullrestart.log 2>&1")),
  ["lemmas_M_runs/cover_M3_ray_h1e-8.log", "lemmas_M_runs/cover_M3_row11_h1e-8_hullrestart.log",
   ("lemma6b1_runs_M3/ray.json", "lemma6b1_runs_M3/ray_h1e-8.json", {}),
   ("lemma6b1_runs_M3/ray_partial.json", "lemma6b1_runs_M3/ray_partial_h1e-8.json", {})], 2 * H,
  keep=["lemma6b1_runs_M3/row_11.json"])

FIRST = ["w_lemma6b1_rows", "w_A_M_box_M5_1e-12a", "w_A_M_box_M5_1e-12b", "w_A_M_box_M5_3e-11", "w_A_M2_box_M5_1e-10_mut_w0",
         "w_A_M2_box_M5_1e-10_mut_chart", "w_trunc_hier_M5", "w_b3_outer_M3_K100", "w_lemma6a_pilot_xi0.2", "w_lemma6a_pilot_xi0.3",
         "w_cover_M3_cert", "w_lemma6a_pilot_xi0.3_phat", "w_hull_M3_h1e-9", "w_hull_M3_h1e-8"]
