#!/usr/bin/env python3
"""cmp_f3.py TREE F3  compare the dh370 F3 run's refine logs (tags s5a-s5d) with this folder's rerun logs (tags rr?), the audit's comparison."""
import os
import sys

tree, f3 = sys.argv[1:3]
sys.path.insert(0, os.path.join(tree, "solver/proof"))                  # step5_compare, imported by audit_run
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../I1158-dh370/audit"))
import audit_run as AR  # noqa: E402

for name, tag, s5 in [("M3_b", "rrb", "M3_s5b"), ("M3_c", "rrc", "M3_s5c"), ("M5_a", "rra", "M5_s5a"), ("M5_b", "rrb", "M5_s5b"), ("M5_c", "rrc", "M5_s5c"), ("M5_d", "rrd", "M5_s5d")]:
    n = os.path.join(f3, f"logs/A_M_refine_{s5}.log")
    o = os.path.join(tree, f"solver/proof/logs/A_M_refine_{name[:2]}_{tag}.log")
    r = AR.compare(n, o, {})
    print(f"F3 {s5} against rerun {name}: {r['status']}", {k: v for k, v in r.items() if k in ("lines", "differ")})
