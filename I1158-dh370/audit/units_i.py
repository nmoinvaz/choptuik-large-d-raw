# Ninth batch: stored outputs no earlier batch ran: B8 identities, (H8) at the centre and the numeric check, the M = 1
# lemma 6b1 logs, and the M = 3 refinement `a`. Commands are B8_constants.md section 13, A_certify.md 12.5 and
# A_M.md section 8 (the scripts' usage lines).
UNITS = []
NC = "b8m_numcheck.py 1000 4 --log=b8m_scan_K4_box.log"
LR = "lemma6b1_runs/"


def U(id, fam, cmd, outs, exp=0, limit=1800):
    UNITS.append({"id": id, "fam": fam, "cmd": cmd, "outs": outs, "exp": exp, "limit": limit})


U("i_identities", "b8", "$PY b8m_identities.py > b8m_identities.log 2>&1; exit 0", ["b8m_identities.log"])
U("i_identities_mut", "b8",
  "( $PY b8m_identities.py --mutate=rho2old; $PY b8m_identities.py --mutate=q ) > b8m_identities_mut.log 2>&1; exit 0",
  ["b8m_identities_mut.log"])
U("i_h8_centre", "b8",
  "( $PY b8m_h8.py 4 73.89 --centre; echo \"exit $?\"; echo '--- mutate=xc'; $PY b8m_h8.py 4 73.89 --centre --mutate=xc; "
  "echo \"exit $?\" ) > b8m_h8_centre.log 2>&1; exit 0", ["b8m_h8_centre.log"])
U("i_numcheck", "b8", f"$PY {NC} > b8m_numcheck_n1e3.log 2>&1; exit 0", ["b8m_numcheck_n1e3.log", "b8m_numcheck_n1000.npz"])
U("i_numcheck_mut", "b8",
  f"( $PY {NC} --load=b8m_numcheck_n1000.npz --mutate=weight; $PY {NC} --load=b8m_numcheck_n1000.npz --mutate=kernel ) "
  "> b8m_numcheck_mut.log 2>&1; exit 0", ["b8m_numcheck_mut.log"])
U("i_numcheck_mut_tau", "b8", "$PY b8m_numcheck.py 1000 4 --mutate=tau > b8m_numcheck_mut_tau.log 2>&1; exit 0",
  ["b8m_numcheck_mut_tau.log"])
U("i_l6b1_control", "lemma6b1_runs", f"$PY lemma6b1_cover.py control --json={LR}control.json > {LR}control.log 2>&1; exit 0",
  [LR + "control.log", LR + "control.json"])
U("i_l6b1_mutate_sign", "lemma6b1_runs", f"$PY lemma6b1_cover.py --mutate=sign --j=11 > {LR}mutate_sign.log 2>&1; exit 0",
  [LR + "mutate_sign.log"])
U("i_l6b1_estimate", "lemma6b1_runs", f"$PY lemma6b1_estimate.py > {LR}estimate.log 2>&1; exit 0", [LR + "estimate.log"])
U("i_l6b1_row11", "lemma6b1_runs", f"$PY lemma6b1_cover.py row --j=11 > {LR}row_11.log 2>&1; exit 0",
  [LR + "row_11.log", LR + "row_11.json"])
U("i_refine_M3_a", "A_M", "$PY certify_M.py refine 3 --iters=3 --tag=a > logs/A_M_refine_M3_a_stdout.log 2>&1; exit 0",
  ["logs/A_M_refine_M3_a_stdout.log", "logs/A_M_refine_M3_a.log", "data/A_M_refine_M3_a.json"], limit=1800)
FIRST = ["i_refine_M3_a", "i_numcheck", "i_l6b1_row11", "i_l6b1_estimate"]
