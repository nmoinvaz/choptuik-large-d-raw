"""margin_nodes.py i,j,k a b K DIR J M N [nk_point's options]: nk_box.py margin at the listed nodes only, by the frozen nk_box.margin, printing its lines as they come.
Run from OUT/code. It gives no verdict: that is nk_box.py margin's, over all N nodes."""
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.getcwd())
import nk_box

a = [v for v in sys.argv[1:] if not v.startswith("--")]
s = nk_box.Box(Fraction(a[1]), Fraction(a[2]), int(a[3]), a[4], int(a[5]), int(a[6]))
for i in map(int, a[0].split(",")):
    i, e, got, n, (r, eps, q) = nk_box.margin((s, int(a[7]), i))
    print(f"node {i}: e {e:.4e}, {got} weights enclosed, {n} balls; largest rise {r:.8f} at radius {eps:.1e}, constant {q:.3f}", flush=True)
