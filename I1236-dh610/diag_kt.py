import sys
sys.path.insert(0, "/home/nathan/Source/choptuik-1236/hp")
import numpy as np
import complexd as cd
from hpkernel.driver import load, make_solver
zh, zl, m = load(sys.argv[1])
zh, zl = np.asarray(zh), np.asarray(zl)
for kt, kc in [tuple(int(y) for y in x.split(":")) for x in sys.argv[2].split(",")]:
    s = make_solver(m["D"], m["M"], nodes=m["nodes"], kt=kt, kc=kc, ks=m["ks"], threads=4)
    s.set_segs(m["segs"])
    ch, cl = cd.lift(s, zh, zl)
    out = []
    for eta in (0.0, 0.03, 0.0625, 0.08):
        fh = np.asarray(s.residual_c(ch, cl, eta, 0.0)[0])
        out.append(f"{eta:g}: {np.abs(fh).max():.2e}")
    print(f"kt {kt} kc {kc}: max|F| at eta", "; ".join(out), flush=True)
