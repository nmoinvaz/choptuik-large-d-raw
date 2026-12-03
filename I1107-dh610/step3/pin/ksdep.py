"""#1107: the residual at a stored state with the horizon series' order ks changed (no solve): max|F| and the horizon
tail per ks. The state's unknowns do not depend on ks. usage: ksdep.py OUT STATE KS1,KS2,..."""
import sys, json, os
sys.path.insert(0, "/home/nathan/Source/choptuik-1107-frat/hp/i1107")
import numpy as np
from negn_dd import ProblemDD
from negn_march import load_state
out, path, kss = sys.argv[1], sys.argv[2], [int(v) for v in sys.argv[3].split(",")]
cfg = json.load(open(os.path.join(out, "config.json")))
z, e, kr = load_state(path)
F0 = None
for ks in kss:
    prob = ProblemDD(M=cfg["M"], kc=cfg["kc"], ks=ks, xm=cfg["xm"], jP=cfg.get("jP"), xh=cfg.get("xh"),
                     nsteps=cfg.get("nsteps", 1), kt=cfg.get("kt", 80))
    prob.kr = kr
    try:
        with np.errstate(over="ignore", invalid="ignore"):
            F, dg = prob.residual(z, e, diag=True)
        f = F[0] + F[1]
        if F0 is None:
            F0 = f
        print("%s e %.5f ks %d: max|F| %.2e, max|F - F(ks %d)| %.2e, tail_h %.1e" % (
            path.rsplit("/", 1)[-1], float(e[0]), ks, float(np.max(np.abs(f))), kss[0], float(np.max(np.abs(f - F0))),
            dg["tail_h"]), flush=True)
    except Exception as ex:
        print("%s ks %d: raised %s" % (path.rsplit("/", 1)[-1], ks, repr(ex)[:80]), flush=True)
