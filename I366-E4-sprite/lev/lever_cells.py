# scratch: per-cell R_Phi, R_C, T_F over the E4 path cells (b1_ustar_table.path_cells + b5_bounds.run on one cell at a time)
import sys, os, json, math
HERE = os.path.expanduser("~/w366p/solver/proof")
sys.path.insert(0, HERE)
U, R1, RP, L0 = "0.01359556", "0.00888", "0.139", 63.7
sys.argv = [sys.argv[0], "consts", f"--rp={RP}", f"--ustar={U}", f"--r1={R1}", f"--L0={L0}", "--width=0.002", "--delta=1,1000,10,20"]
import b1_ustar_table as T
import b5_bounds as BB
from flint import arb
u = float(U); r1 = float(R1); a = math.pi/2+0.3
c = math.log(u/r1)/a
cells, rmax = T.path_cells(BB, u, r1, c, RP, 0.3, 120, 0.002)
print(len(cells), float(rmax.upper()))
out = []
for i, cell in enumerate(cells):
    BB.make_cells = lambda Z, alpha, cell=cell, **kw: [cell]
    r = BB.run(kappa=0.3, Z=u, rp=RP, k=12, box=("2e-6", "1e-6"), n0exp=L0, gamma=0.3, kappa1=0.6, rhoW=arb("1e12"), verbose=False)
    z, rlo, rhi = cell
    zm = complex(float(z.real.mid()), float(z.imag.mid()))
    out.append(dict(i=i, rlo=float(rlo.lower()), rhi=float(rhi.upper()), arg=math.atan2(zm.imag, zm.real), R_phi=r["R_phi"], R_C=r["R_C"], TF=r["TF"]))
    if i % 20 == 0: print(i, out[-1], flush=True)
json.dump(out, open(os.path.expanduser("~/out366p/lev/cells_E4.json"), "w"), indent=1)
