# Fourth batch: units of the first three batches whose command was wrong or incomplete (the sub-box of the M = 3, 1e-9
# run, the box argument of review_M2_misc.py, --shrink, the M = 1 rerun that writes A_M_m1.log, the output name of
# validated_int.py). Commands are those of proof/A_M.md, proof/A_M2.md and proof/A_certify.md.
UNITS = []
SUB = "--sub=1.077526366430583e-11,1e-16"
B1, B2 = "data/A_M_box_", "data/A_M2_box_"


def U(id, fam, cmd, outs, exp=0, limit=None):
    UNITS.append({"id": id, "fam": fam, "cmd": cmd, "outs": outs, "exp": exp, "limit": limit or 1800})


def L(name, cmd, extra=()):
    U("d_" + name, "A_M", f"$PY {cmd} > logs/{name}.log 2>&1; exit 0", [f"logs/{name}.log"] + list(extra))


L("A_M2_misc_M5_1e-10", f"review_M2_misc.py {B2}M5_1e-10.json")
L("A_M2_misc_M5_1e-10_mutate", f"review_M2_misc.py {B2}M5_1e-10.json --mutate")
L("A_M_controls_M3_1e-9", f"certify_M.py controls --box={B1}M3_1e-9.json {SUB}")
L("A_M_hier_M3_1e-9", f"certify_M.py krawczyk --box={B1}M3_1e-9.json {SUB} --hier")
L("A_M_hier_M3_1e-9_mutate", f"certify_M.py krawczyk --box={B1}M3_1e-9.json {SUB} --hier --mutate=hier")
L("A_M_krawczyk_M3_1e-9", f"certify_M.py krawczyk --box={B1}M3_1e-9.json --best --shrink")
L("A_M_recheck_M3_1e-9", f"certify_M_recheck.py {B1}M3_1e-9.json {SUB}")
U("d_m1_rerun", "A_M", "$PY certify_M.py m1 --rerun > logs/A_M_m1_stdout.log 2>&1; exit 0",
  ["logs/A_M_m1.log", "logs/A_M_m1_stdout.log", "data/A_M_point_M1.json", "data/A_M_box_M1_1e-9.json"])
U("d_krawczyk_vi", "misc", "$PY validated_int.py krawczyk 1e-9 --out=validated_int_krawczyk_1e-9.json > krawczyk_vi.log 2>&1; exit 0",
  ["validated_int_krawczyk_1e-9.json"])
FIRST = ["d_krawczyk_vi", "d_m1_rerun"]
