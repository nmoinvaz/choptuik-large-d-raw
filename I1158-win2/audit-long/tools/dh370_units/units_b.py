# Second batch: the A_M / A_M2 logs that are not equal to a step 5 log. Commands are the inventory's templates or the
# command forms of proof/A_M.md and proof/A_M2.md; `equal` confirms a mapping, `differs` is checked by hand.
UNITS = []


def U(id, fam, cmd, outs, exp=0, limit=None):
    UNITS.append({"id": id, "fam": fam, "cmd": cmd, "outs": outs, "exp": exp, "limit": limit or 1800})


def L(name, cmd, exp=None):
    """stdout and stderr of `$PY cmd` go to logs/<name>.log; the exit code is not part of the log."""
    U("am_" + name, "A_M", f"$PY {cmd} > logs/{name}.log 2>&1; exit 0", [f"logs/{name}.log"])


B2, B1 = "data/A_M2_box_", "data/A_M_box_"
FD = {1: "data/A_M2_fd_M1.json", 3: "data/A_M2_fd_M3.json", 5: "data/A_M2_fd_M5.json"}


def d2(name, box, M, extra=""):
    L(name, f"certify_M2.py d2check --box={box} --fd={FD[M]}{extra}")


d2("A_M2_d2check_M1_1e-4", B2 + "M1_1e-4.json", 1)
d2("A_M2_d2check_M1_1e-6", B2 + "M1_1e-6.json", 1)
d2("A_M2_d2check_M1_1e-6_mut_lin2", B2 + "M1_1e-6_mut_lin2.json", 1)
d2("A_M2_d2check_M1_1e-6_mut_w0", B2 + "M1_1e-6_mut_w0.json", 1)
d2("A_M2_d2check_M1_1e-9_mutate_fd", B2 + "M1_1e-9_d2_none.json", 1, " --mutate=fd")
d2("A_M2_d2check_M3_1e-6", B2 + "M3_1e-6.json", 3)
d2("A_M2_d2check_M3_1e-8_mutate_fd", B2 + "M3_1e-8.json", 3, " --mutate=fd")
d2("A_M2_d2check_M5_1e-10_mutate_fd", B2 + "M5_1e-10.json", 5, " --mutate=fd")
d2("A_M2_d2check_M5_1e-11", B2 + "M5_1e-11.json", 5)
d2("A_M2_d2check_M5_1e-9", B2 + "M5_1e-9.json", 5)
L("A_M2_diag1_M3_1e-10", f"certify_M2.py diag1 --box={B1}M3_1e-10.json --fd={FD[3]}")
L("A_M2_diag1_M5_1e-13", f"certify_M2.py diag1 --box={B1}M5_1e-13.json --fd={FD[5]}")
L("A_M2_d2mid_M5_1e-10", f"review_M2_d2mid.py {B2}M5_1e-10.json {FD[5]}")
L("A_M2_misc_M5_1e-10", "review_M2_misc.py")
L("A_M2_misc_M5_1e-10_mutate", "review_M2_misc.py --mutate")
L("A_M2_selftest", "certify_M2_lohner.py selftest")
for m in ["lin2", "psiR", "remJ", "psiR,remJ"]:
    L("A_M2_selftest_mutate_" + m.replace(",", "_"), f"certify_M2_lohner.py selftest --mutate={m}")
for M, c in [(1, "data/A_M_point_M1.json"), (3, "data/A_M_refine_M3_c.json --use_out"), (5, "data/A_M_refine_M5_d.json --use_out")]:
    L(f"A_M2_structure_M{M}", f"certify_M2_fd.py structure {M} --centre={c} --fd={FD[M]}")
# Krawczyk tests
K = "certify_M2.py krawczyk --box="
L("A_M2_krawczyk_M5_1e-9", K + B2 + "M5_1e-9.json --shrink")
L("A_M2_krawczyk_M5_1e-9_best", K + B2 + "M5_1e-9.json --best")
L("A_M2_krawczyk_M5_1e-9_search", K + B2 + "M5_1e-9.json --search")
L("A_M2_krawczyk_M5_1e-10_best", K + B2 + "M5_1e-10.json --best")
L("A_M2_krawczyk_M5_1e-11", K + B2 + "M5_1e-11.json --shrink")
L("A_M2_krawczyk_M5_1e-11_best", K + B2 + "M5_1e-11.json --best")
L("A_M2_krawczyk_M5_1e-11_mut_lin2", K + B2 + "M5_1e-11_mut_lin2.json --shrink")
L("A_M2_krawczyk_M3_1e-6", K + B2 + "M3_1e-6.json --shrink")
L("A_M2_krawczyk_M3_1e-8_best", K + B2 + "M3_1e-8.json --best")
L("A_M2_krawczyk_M3_1e-8_mut_lin2", K + B2 + "M3_1e-8_mut_lin2.json --shrink")
L("A_M2_hier_M5_1e-10_mutate", K + B2 + "M5_1e-10.json --hier --mutate=hier")
L("A_M2_controls_M5_1e-9_sub", f"certify_M2.py controls --box={B2}M5_1e-9.json --sub=1e-9,1e-17,5e-19")
L("A_M2_recheck_M5_1e-9_sub", f"certify_M_recheck.py {B2}M5_1e-9.json --sub=1e-9,1e-17,5e-19")
# C1 (certify_M.py) logs
L("A_M_crosscheck_M3", "certify_M.py crosscheck 3")
L("A_M_crosscheck_M3_mutate", "certify_M.py crosscheck 3 --mutate")
L("A_M_startcheck_M3", "certify_M.py startcheck 3")
L("A_M_startcheck_M3_mutate", "certify_M.py startcheck 3 --mutate")
L("A_M_startcheck_M5", "certify_M.py startcheck 5")
L("A_M_controls_M1", f"certify_M.py controls --box={B1}M1_1e-9.json")
L("A_M_controls_M3_1e-9", f"certify_M.py controls --box={B1}M3_1e-9.json")
L("A_M_hier_M3_1e-9", f"certify_M.py krawczyk --box={B1}M3_1e-9.json --hier")
L("A_M_hier_M3_1e-9_mutate", f"certify_M.py krawczyk --box={B1}M3_1e-9.json --hier --mutate=hier")
L("A_M_krawczyk_M3_1e-9", f"certify_M.py krawczyk --box={B1}M3_1e-9.json --best")
L("A_M_krawczyk_M5_1e-13", f"certify_M.py krawczyk --box={B1}M5_1e-13.json --best")
L("A_M_recheck_M3_1e-9", f"certify_M_recheck.py {B1}M3_1e-9.json")
U("am_m1", "A_M", "$PY certify_M.py m1 > logs/A_M_m1_stdout.log 2>&1; exit 0", ["logs/A_M_m1.log", "logs/A_M_m1_stdout.log"])
L("A_M_m1_mutate_m1ref", "certify_M.py m1 --mutate=m1ref")
FIRST = ["am_A_M2_krawczyk_M5_1e-9_search", "am_A_M2_krawczyk_M5_1e-9", "am_A_M2_krawczyk_M5_1e-11", "am_A_M2_hier_M5_1e-10_mutate"]
