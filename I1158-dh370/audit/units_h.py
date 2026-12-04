# Eighth batch: the A_M2 structure logs hold two runs, the first-order chart and then the second-order chart.
UNITS = []
FD = {3: "data/A_M2_fd_M3.json", 5: "data/A_M2_fd_M5.json"}
CEN = {3: "data/A_M_refine_M3_c.json", 5: "data/A_M_refine_M5_d.json"}
for M in (3, 5):
    base = f"$PY certify_M2_fd.py structure {M} --centre={CEN[M]} --use_out --fd={FD[M]}"
    log = f"logs/A_M2_structure_M{M}.log"
    UNITS.append({"id": f"h_A_M2_structure_M{M}", "fam": "A_M2", "limit": 1800, "exp": 0, "outs": [log],
                  "cmd": f"( {base}; {base} --chart=data/A_M2_chart_M{M}.json ) > {log} 2>&1; exit 0"})
# the script's default rho was 1e-2 when the stored second run was made (now 1e-3)
R = "entire_cert_rig.py real ../inner_amp/scan35J1000 17 11.4 0.749 4.38"
UNITS.append({"id": "h_rig_K17", "fam": "entire_cert", "limit": 1800, "exp": 0, "outs": ["logs/entire_cert_rig_K17.log"],
              "cmd": f"( $PY {R} --rho=1e-3; echo \"exit $?\"; $PY {R} --rho=1e-2; echo \"exit $?\" ) "
                     "> logs/entire_cert_rig_K17.log 2>&1; exit 0"})
# start_cover_M2's log of the h = 1e-9 and 1e-11 boxes is two runs; main prints more lines per run (#862, #868), so
# the stored lines are compared as a subset of main's
SC = "$PY start_cover_M2.py --box=data/A_M2_box_M5_"
UNITS.append({"id": "h_sc_M5_boxes", "fam": "start_cover", "limit": 1800, "exp": 0,
              "outs": [("logs/start_cover_M2_boxes.log", None, {"rsubset": True})],
              "cmd": f"( {SC}1e-9.json; echo \"exit $?\"; {SC}1e-11.json; echo \"exit $?\" ) "
                     "> logs/start_cover_M2_boxes.log 2>&1; exit 0"})
