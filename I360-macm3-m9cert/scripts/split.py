"""split.py REPO M7_BOX.json: the first-order term sum_j rad(Y l V0)_ij w_j / w_i of an M = 7 box, split into the
outer columns (j = 0, 1: width h) and the inner ones; only the outer part shrinks with h.  Also V0's own radius per
column.  The two parts must add to margins.py's row sum.  Run from solver/proof.  --mutate=swap puts h on the inner
columns and must change the sum (exit 1)."""
import json
import os
import sys

sys.path.insert(0, os.path.join(sys.argv[1], "solver", "proof"))
import certify_M as CM
import certify_M2 as C
from flint import ctx

bx = json.load(open(sys.argv[2]))
A = C.assemble(bx)
ctx.prec = CM.KPREC
m = bx["M"] + 1
w = [float(bx["h"])] * 2 + [float(bx["w"][(i // 2) % len(bx["w"])]) for i in range(bx["M"] - 1)]
wc = w[2:4] + w[2:] if "--mutate=swap" in sys.argv else w
part = lambda i, J: sum(float(A["G1"][i][j].rad()) * wc[j] for j in J) / w[i]
out, inn = [part(i, range(2)) for i in range(m)], [part(i, range(2, m)) for i in range(m)]
print(f"h = {bx['h']} w = {bx['w']}")
print("  outer columns: " + " ".join(f"{v:.1e}" for v in out))
print("  inner columns: " + " ".join(f"{v:.1e}" for v in inn))
total = out[6] + inn[6]
ok = abs(total / 6.3e-2 - 1) < 0.02
print(f"  row 7 sum {total:.2e} against margins.py's 6.3e-02: {'PASS' if ok else 'FAIL'}")
sys.exit(0 if ok else 1)
