# Seventh batch: the same logs with the command forms the first batches got wrong (a log holds several runs, an
# option the first command lacked, or the output of two inventory steps). Each id replaces the one of its stem.
UNITS = []
B2 = "data/A_M2_box_"


def U(id, fam, cmd, outs, exp=0, limit=None):
    UNITS.append({"id": id, "fam": fam, "cmd": cmd, "outs": outs, "exp": exp, "limit": limit or 1800})


def L(id, fam, log, cmd, extra=(), limit=None):
    U(id, fam, f"$PY {cmd} > {log} 2>&1; exit 0", [log] + list(extra), limit=limit)


K = "certify_M2.py krawczyk --box="
L("g_A_M2_krawczyk_M3_1e-6", "A_M2", "logs/A_M2_krawczyk_M3_1e-6.log", K + B2 + "M3_1e-6.json --shrink --reference=AM3")
L("g_A_M2_krawczyk_M3_1e-8_mut_lin2", "A_M2", "logs/A_M2_krawczyk_M3_1e-8_mut_lin2.log", K + B2 + "M3_1e-8_mut_lin2.json")
L("g_A_M2_krawczyk_M5_1e-11", "A_M2", "logs/A_M2_krawczyk_M5_1e-11.log", K + B2 + "M5_1e-11.json --shrink --hier")
L("g_A_M2_krawczyk_M5_1e-11_mut_lin2", "A_M2", "logs/A_M2_krawczyk_M5_1e-11_mut_lin2.log",
  K + B2 + "M5_1e-11_mut_lin2.json")
L("g_A_M2_krawczyk_M5_1e-9_search", "A_M2", "logs/A_M2_krawczyk_M5_1e-9_search.log",
  K + B2 + "M5_1e-9.json --search --shrink --hier")
FD = {1: "data/A_M2_fd_M1.json", 3: "data/A_M2_fd_M3.json", 5: "data/A_M2_fd_M5.json"}
for M, c in [(3, "data/A_M_refine_M3_c.json --use_out"), (5, "data/A_M_refine_M5_d.json --use_out")]:
    L(f"g_A_M2_structure_M{M}", "A_M2", f"logs/A_M2_structure_M{M}.log",
      f"certify_M2_fd.py structure {M} --centre={c} --fd={FD[M]} --chart=data/A_M2_chart_M{M}.json")
L("g_b3_double_noise", "b3", "b3_double_noise.log", "b3_double_noise.py 33")
U("g_b5_bounds_rp", "b5",
  "( $PY b5_bounds.py --kappa=0.3 --Z=0.0085 --rp=0.145; echo \"exit $?\"; "
  "$PY b5_bounds.py --kappa=0.3 --Z=0.0085 --rp=0.15; echo \"exit $?\" ) > b5_bounds_rp.log 2>&1; exit 0",
  ["b5_bounds_rp.log"])
U("g_rig_K17", "entire_cert",
  "( $PY entire_cert_rig.py real ../inner_amp/scan35J1000 17 11.4 0.749 4.38 --rho=1e-3; echo \"exit $?\"; "
  "$PY entire_cert_rig.py real ../inner_amp/scan35J1000 17 11.4 0.749 4.38; echo \"exit $?\" ) "
  "> logs/entire_cert_rig_K17.log 2>&1; exit 0", ["logs/entire_cert_rig_K17.log"])
# the stored b7_point.log predates the split of `point` into two inventory steps: the adjoint lines are the second's
U("g_b7_adjoint_point", "b7",
  "$PY b7_adjoint.py adjoint --box=b7_box_point.json --out=b7_adjoint_point_new.json > b7_point_adjoint.log 2>&1; exit 0",
  [("b7_point_adjoint.log", "b7_point.log", {"subset": True}), ("b7_adjoint_point_new.json", "b7_adjoint_point.json", {})])
U("g_b7_check_mutT", "b7",
  "$PY b7_adjoint.py check --adj=b7_adjoint_point.json --start=b7_box_point.json --mutate=transpose "
  "> b7_checks_mutT.log 2>&1", [("b7_checks_mutT.log", "b7_checks.log", {"subset": True})], exp=1)
