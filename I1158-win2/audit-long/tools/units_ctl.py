# planted controls through the whole path (audit_run_win.py, the comparison): each unit runs a command that is NOT the stored one
# (a flag changed), so the comparison with the stored file must say `differs`.
UNITS = []


def U(id, cmd, outs):
    UNITS.append({"id": id, "fam": "control", "cmd": cmd, "outs": outs, "exp": 0, "limit": 600, "keep": []})


# the stored log is the --mutate=fd run (exit 1, fails); without the flag the same box passes
U("ctl_d2check_without_mutate",
  "$PY certify_M2.py d2check --box=data/A_M2_box_M5_1e-10.json --fd=data/A_M2_fd_M5.json > logs/A_M2_d2check_M5_1e-10_mutate_fd.log 2>&1; exit 0",
  ["logs/A_M2_d2check_M5_1e-10_mutate_fd.log"])
# the stored log is the plain krawczyk run on the M = 5 1e-11 box (--shrink); --best gives other margins
U("ctl_krawczyk_other_flag",
  "$PY certify_M2.py krawczyk --box=data/A_M2_box_M5_1e-11.json --best > logs/A_M2_krawczyk_M5_1e-11.log 2>&1; exit 0",
  ["logs/A_M2_krawczyk_M5_1e-11.log"])
# a JSON output: the outer series at K = 20 against the stored K = 100 file
U("ctl_b3_outer_K20_as_K100",
  "$PY b3_outer_M.py 3 20 --out=b3_outer_M3_K100.json > ctl_outer.log 2>&1; exit 0",
  ["b3_outer_M3_K100.json"])
