"""lm_check's far start (Delta + 1e-2 on lowD_D4.0000_M48), the Python LM loop alone with verbose records and it_max 40:
which |F|_2 each step reaches, and whether and when it hands over to Newton (newton_after 1e-22). Run from hp/."""
import sys
import numpy as np
from hpkernel import driver as drv
import lm_check as C

zh, zl, meta = drv.load(C.STATES)
s = C.solver(meta, zh, zl, 4)
start = (zh.copy(), zl.copy())
start[0][-1] += 1e-2
it_max = int(sys.argv[1]) if len(sys.argv) > 1 else 40
a, b, h = drv.lm_solve(s, np.array(start[0]), np.array(start[1]), tol=C.TOL, it_max=it_max, verbose=True,
                       newton_after=C.NEWTON_AFTER, engine="py")
print(f"records {len(h)}, LM {sum(1 for r in h if r.get('lm'))}, Newton {sum(1 for r in h if not r.get('lm'))}, "
      f"end {C.end_of(h)}, Delta {float(a[-1]):.17g}")
