"""S12 step 1: the stored plan of the D 3.05 state against the plan the kernel makes for it (Solver.plan at tol 1e-32,
hmax 0.05), at M 256 and at M 160 (the resampled state). Segments, steps per segment, total steps, the largest change of a
step point."""
import sys
import numpy as np
from hpkernel.driver import load, make_solver

for path in sys.argv[1:]:
    zh, zl, m = load(path)
    s = make_solver(m["D"], m["M"], nodes=m["nodes"], kt=m["kt"], kc=m["kc"], ks=m["ks"], threads=8)
    old = m["segs"]
    s.set_segs(old)
    new = s.plan(zh, zl, 1e-32, 0.05)
    print(f"{path.split('/')[-1]}: D {m['D']}, M {m['M']}, kt {m['kt']}, nodes {len(m['nodes'])}, segments stored {len(old)}, kernel {len(new)}")
    so, sn = [len(g) - 1 for g in old], [len(g) - 1 for g in new]
    print(f"  steps per segment stored {so} total {sum(so)}")
    print(f"  steps per segment kernel {sn} total {sum(sn)}")
    ends_ok = len(old) == len(new) and all(abs(a[0] - b[0]) == 0 and abs(a[-1] - b[-1]) == 0 for a, b in zip(old, new))
    print(f"  segment ends equal: {ends_ok}; segments with a different step count: {[i for i, (a, b) in enumerate(zip(so, sn)) if a != b]}")
    d = [max(abs(x - y) for x, y in zip(a, b)) if len(a) == len(b) else float('nan') for a, b in zip(old, new)]
    print(f"  largest step-point change per segment (nan: count differs): {['%.2e' % v for v in d]}")
