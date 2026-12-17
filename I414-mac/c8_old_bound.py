"""Control: lemma6b1_cover_M.py check --mutate=droprow:0 with C8's outer bound put back to u_out (the old C8,
b > 260) instead of max(u_out, g0). If C8's failure in check_M5_droprow0.log comes from g0, this run shows no C8
failure at M = 5 (only the gluing at tile (1, 0)).

    cd solver/proof && python3 RAW/I414-mac/c8_old_bound.py <runsdir> <x, comma separated> [M] [h]
Exit 0 if C8 holds under the old bound, 3 if not.
"""
import os
import sys

sys.path.insert(0, os.getcwd())
import fixed_point_M as FPM  # noqa: E402
import lemma6b1_cover as LC  # noqa: E402
import lemma6b1_cover_M as LCM  # noqa: E402

runs, x = sys.argv[1], sys.argv[2]
M = int(sys.argv[3]) if len(sys.argv) > 3 else 5
h = sys.argv[4] if len(sys.argv) > 4 else "1e-18"
FPM.ZEROS[M] = x.split(",")
LCM.RUNSDIR = runs
LC.a1_outer = lambda: str(LC.U_OUT)          # the old C8: the bands must pass u_out only
status, res = LCM.full_check(M, h, drop_row=0)
c8 = [f for f in res["fails"] if f.startswith("rows do not cover")]
print(f"OLD-BOUND CONTROL (u1 = u_out = {LC.U_OUT}), row 0 dropped: check exit {status}, C8 failures {len(c8)}: {c8}")
sys.exit(0 if not c8 else 3)
