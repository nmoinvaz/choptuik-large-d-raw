import sys
sys.path.insert(0, "/home/nathan/Source/choptuik-1222/hp")
import form_s_nk_true_test as T
for sh, jh in ((115, 80), (120, 80), (125, 80)):
    o = dict(n="40", cond="30", weak="4", drift="1e-8", bar="1e-30", solve_hexp=str(sh), judge_hexp=str(jh), mutate="none")
    out = []
    T.part_stub(o, out)
    print(f"solve 2^-{sh}, judge 2^-{jh}")
    print("\n".join(out), flush=True)
