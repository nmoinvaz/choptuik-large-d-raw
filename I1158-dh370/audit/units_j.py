# Tenth batch: the stored b7_checks.log is the adjoint check, its transpose mutation (the adjoint rerun with
# --mutate=transpose, then the check) and b7_ift's JD mutation (B_chain.md section 13).
UNITS = [{"id": "j_b7_checks", "fam": "b7", "exp": 0, "limit": 1800,
          "cmd": "( $PY b7_adjoint.py check --adj=b7_adjoint_point.json --start=b7_box_point.json; echo \"exit $?\"; "
                 "$PY b7_adjoint.py adjoint --box=b7_box_point.json --out=b7_adjoint_point_mutT.json --mutate=transpose "
                 "> b7_adjoint_mutT.out 2>&1; "
                 "$PY b7_adjoint.py check --adj=b7_adjoint_point_mutT.json --start=b7_box_point.json --mutate=transpose; "
                 "echo \"exit $?\"; $PY b7_ift.py --adj=b7_adjoint.json --jump=b5_jump_d0_1e7.json --mutate=JD 2>&1 | tail -n 2; "
                 "echo \"exit $?\" ) > b7_checks.log 2>&1; exit 0",
          "outs": ["b7_checks.log"]}]
