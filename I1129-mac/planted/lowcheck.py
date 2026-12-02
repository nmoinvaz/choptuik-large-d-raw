"""#1129 step 2 diagnostic (no pass/fail): orders 1..K of the horizon series (a 2) at t_J, mapped to hp's rows, from
three sources: hp's F(ks k) - F(ks k - 1) at z0; the mpmath profile at DPS digits with hp's d/dtheta matrices
(profile_s.profile dmat hp); and a stored profile (AMPL). Per order: max|hp - new|, max|stored - new|, over max|hp|.
Usage: lowcheck.py START.npz AMPL.npz OUT.json [--K=6] [--dps=200] [--de1=0|1]"""
import sys
import os
import json
import time

import numpy as np
import mpmath as mp
from flint import arb, ctx

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import planted_s2 as q  # noqa: E402
import a1_step as a1  # noqa: E402
from band1_family import opt  # noqa: E402


def main():
    state, ampl, outp = sys.argv[1:4]
    K, dps = int(opt("K", "6")), int(opt("dps", "200"))
    t0 = time.time()
    z, mt, M, L, D, N = q.setup(state)
    x, t = q.tj(mt, q.A0M)
    rows = q.Rows(M, L, x, q.KFREEZE)
    F = [q.hp_rows(q.solver(mt, D, k, q.A0M), z) for k in range(K + 1)]
    sys.path.insert(0, a1.SPATH)
    from profile_s import profile
    if opt("de1", "0") == "1":
        sys.path.insert(0, a1.MOBDEF)
        import mobius_mp
        mobius_mp.HP_DE_ONE = True
        print("X_0 with hp's - w D_e 1 term (mobius_mp.HP_DE_ONE)", flush=True)
    _, a, _, sec, _, coef = profile(state, a1.MOBDEF, K, dps, q.A0M, "0", "exact", "hp")
    print(f"profile K {K}, dps {dps}, a {a}, dmat hp: {sec:.0f} s", flush=True)
    ctx.prec = q.BC
    tc = arb(t)
    Y = np.load(ampl)
    out = {}
    for k in range(1, K + 1):
        new = {f: [arb(str(s)) * tc ** k for s in coef[f][k]] for f in q.BANDF}
        old = {f: [arb(str(s)) * tc ** k for s in Y[f][k]] for f in q.BANDF}
        Rn, Ro = rows(new, 1), rows(old, 1)
        hd = q.sub(F[k], F[k - 1])
        big = q.amax(hd)
        r = {"hp": big, "hp_new": q.amax(q.sub(hd, Rn)), "old_new": q.amax(q.sub(Ro, Rn)),
             "hp_old": q.amax(q.sub(hd, Ro))}
        out[str(k)] = r
        print(f"order {k}: max|hp| {big:.3e}; hp - new (dps {dps}) {r['hp_new']:.3e} (rel {r['hp_new'] / big:.2e}); "
              f"stored - new {r['old_new']:.3e} (rel {r['old_new'] / big:.2e}); hp - stored {r['hp_old']:.3e}", flush=True)
    json.dump(out, open(outp, "w"), indent=1)
    print(f"lowcheck: {time.time() - t0:.0f} s", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
