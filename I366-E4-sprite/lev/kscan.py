# scratch: lemma S at r_p = 0.139 with the weight exponent k and the tight ball: contraction and the last cells' R_Phi
import sys, os, math
sys.path.insert(0, os.getcwd())
sys.argv = [sys.argv[0], "consts", "--rp=0.139", "--ustar=0.01359556", "--r1=0.00888", "--L0=63.7", "--delta=1,1000,10,20", "--tight=1.05"]
import b1_ustar_E4_levers as LV
LV.install_tight("1.05")
import b1_ustar_table as T
import b5_bounds as BB
from flint import arb
u=0.01359556; r1=0.00888; a=math.pi/2+0.3; c=math.log(u/r1)/a
cells, rmax = T.path_cells(BB, u, r1, c, "0.139", 0.3, 120, 0.002)
for k in (12, 14, 16, 18, 20, 24):
    row = []
    for i in (60, 100, 119):
        BB.make_cells = lambda Z, alpha, cell=cells[i], **kw: [cell]
        try:
            r = BB.run(kappa=0.3, Z=u, rp="0.139", k=k, box=("2e-6", "1e-6"), n0exp=63.7, gamma=0.3, kappa1=0.6, rhoW=arb("1e12"), verbose=False)
            row.append((i, round(r["R_phi"], 1), round(r["Gmax"], 1), round(r["lemmaS_lip"], 4), r["lemmaS_ok"]))
        except Exception as e:
            row.append((i, "err", str(e)[:50]))
    print("k", k, row, flush=True)
