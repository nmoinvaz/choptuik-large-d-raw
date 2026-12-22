"""Step 1: the stored 65-term fit (n_s -14, K 64) rebuilt from the old rows (tables 972dbf4b, walk to W126)."""
import json, os, sys
sys.path.insert(0, "/Users/nathan/Source/choptuik-1206r/hp")
import formula_cut_lowD as L
from flint import arb, ctx
rows, calib = L.build_rows(L.raw_dir())
print("rows", len(rows))
cell = L.Cell(rows, -14.0, 64, 1024)
ctx.prec = 1024
c = [x.mid().str(50, radius=False) for x in cell.cf]
J = json.load(open(os.path.join(L.DATA, "formula_cut_lowD_ns-14_K64.json")))
same = sum(a == b for a, b in zip(c, J["c"]))
print("coefficient strings equal:", same, "of", len(c))
dinf = cell.sf.delta_inf(cell.cf).mid().str(25, radius=False)
print("Delta_inf", dinf, "stored", J["Delta_inf"])
sys.exit(0 if same == len(c) else 1)
