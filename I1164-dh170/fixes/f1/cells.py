import os, sys, json
os.environ["DETLA_LA"] = "flint"
sys.argv = ["x"]
from flint import arb, ctx
sys.path.insert(0, os.getcwd())
import b5_bounds as B
for prec in (53, B.PREC):
    ctx.prec = prec
    cells = B.make_cells(arb("0.0085"), arb("0.3") if False else 0.9, )
    print(prec, len(cells), cells[1][1].str(25, radius=True), cells[1][2].str(25, radius=True), cells[3][0].real.str(25, radius=True))
print("ctx.prec at run:", [l for l in open("b5_bounds.py").read().splitlines() if "make_cells(" in l])
