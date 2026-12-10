"""PR 4's driver.py on a build with PR 5: newton_solve's loop on Solver.newton_loop from Delta + 1e-6 at D 4, M 48,
engine "rust", to show the error the observer raises. Run from hp/ of the PR 4 worktree through run_with_driver.py."""
import numpy as np
from hpkernel import driver as drv
import lm_check as C

zh, zl, meta = drv.load(C.STATES)
s = C.solver(meta, zh, zl, 4)
d = zh.copy()
d[-1] += 1e-6
print("newton_loop signature:", s.newton_loop.__text_signature__)
try:
    drv.newton_solve(s, d, zl.copy(), tol=1e-27, it_max=8, verbose=False, engine="rust")
    print("no error")
except Exception as e:
    print(f"{type(e).__name__}: {e}")
