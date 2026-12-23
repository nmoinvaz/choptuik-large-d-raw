import sys, math
sys.path.insert(0,'/home/sprite/w364w/solver/proof'); sys.argv=[sys.argv[0]]
import j1_h2_second as J
from flint import ctx
ctx.prec=320
S,DP,Mo,LS=J.prepare("1e-9")
cells=J.path_cells(0.0045,0.01)
for i in (0,len(cells)//2,len(cells)-1):
    c=J.cell_consts(Mo,S,DP,cells[i]["zb"])
    print(i,cells[i]["kind"],"TF",c["TF"].round(3),"RPhi",c["RPhi"].round(2))
