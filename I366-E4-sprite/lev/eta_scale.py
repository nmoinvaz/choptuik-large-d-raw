# scratch: R_Phi of the last cells of the E4 path with lemma S's eta ball scaled by f (what a tighter ball could give at best)
import sys, os, json, math
HERE = os.path.expanduser("~/w366p/solver/proof"); sys.path.insert(0, HERE)
U, R1, RP, L0 = "0.01359556", "0.00888", "0.139", 63.7
sys.argv = [sys.argv[0], "consts", f"--rp={RP}", f"--ustar={U}", f"--r1={R1}", f"--L0={L0}", "--delta=1,1000,10,20"]
import b1_ustar_table as T
import b5_bounds as BB
from flint import arb
u = float(U); r1 = float(R1); a = math.pi/2+0.3; c = math.log(u/r1)/a
cells, rmax = T.path_cells(BB, u, r1, c, RP, 0.3, 120, 0.002)
orig = BB.inner_rep
sel = [40, 80, 100, 110, 115, 119]
for f in (1.0, 0.4, 0.1, 0.0):
    BB.inner_rep = lambda *a, f=f: (lambda rep: (rep.__setitem__("eta", {k: (v[0]*arb(f), v[1]) for k, v in rep["eta"].items()}), rep)[1])(orig(*a))
    row = []
    for i in sel:
        BB.make_cells = lambda Z, alpha, cell=cells[i], **kw: [cell]
        r = BB.run(kappa=0.3, Z=u, rp=RP, k=12, box=("2e-6", "1e-6"), n0exp=L0, gamma=0.3, kappa1=0.6, rhoW=arb("1e12"), verbose=False)
        row.append((i, round(r["R_phi"], 2), round(r["Gmax"], 2)))
    print("f", f, row, flush=True)
