"""#1129 step 2 diagnostic (no pass/fail): where do hp's horizon series (a 2) and the mpmath profile still differ, after
the d/dtheta matrices are matched (s2prec --dmat=hp leaves S1 at 2.3e-70)? For order ranges k1 + 1..k2: hp's
F(ks k2, a 2) - F(ks k1, a 2) at z0 against the profile's orders k1 + 1..k2 summed at t_J and mapped to rows (sign +1),
for each profile given (absolute max over rows, and relative to max|hp diff|). All sums at 1024 bits.
Usage: s0scan.py START.npz AMPL.npz[,AMPL2.npz,...] OUT.json [--ranges=0:20,20:60,60:200,200:498]"""
import sys
import os
import json
import time

import numpy as np
from flint import arb, ctx

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import planted_s2 as q  # noqa: E402
from band1_family import opt  # noqa: E402


def main():
    state, ampls, outp = sys.argv[1], sys.argv[2].split(","), sys.argv[3]
    t0 = time.time()
    z, mt, M, L, D, N = q.setup(state)
    x, t = q.tj(mt, q.A0M)
    rows = q.Rows(M, L, x, q.KFREEZE)
    rg = [tuple(int(v) for v in r.split(":")) for r in opt("ranges", "0:20,20:60,60:200,200:498").split(",")]
    ks = sorted({k for r in rg for k in r})
    F = {k: q.hp_rows(q.solver(mt, D, k, q.A0M), z) for k in ks}
    print(f"hp F at ks {ks}: {time.time() - t0:.0f} s", flush=True)
    ctx.prec = q.BC
    tc = arb(t)
    Ys = {}
    for p in ampls:
        Y = np.load(p)
        Ys[os.path.basename(p)] = {f: [np.array([arb(str(s)) for s in Y[f][k]], dtype=object) for k in range(N)]
                                   for f in q.BANDF}
    out = {}
    for k1, k2 in rg:
        dF = q.sub(F[k2], F[k1])
        big = q.amax(dF)
        line = [f"orders {k1 + 1}..{k2}: max|hp diff| {big:.3e}"]
        for nm, Y in Ys.items():
            part = {f: q.horner(lambda k, f=f: Y[f][k], tc, k1 + 1, k2, M) for f in q.BANDF}
            d = q.sub(dF, rows(part, 1))
            g = {gn: q.amax(d[(3 + gi) * M:(4 + gi) * M]) for gi, gn in enumerate(("p", "m", "c"))}
            out[f"{k1}:{k2}:{nm}"] = {"hp": big, "abs": q.amax(d), **g}
            line.append(f"{nm}: abs {q.amax(d):.3e} (p {g['p']:.2e}, m {g['m']:.2e}, c {g['c']:.2e}), rel "
                        f"{q.amax(d) / big if big else float('nan'):.2e}")
        print("; ".join(line), flush=True)
    json.dump(out, open(outp, "w"), indent=1)
    print(f"s0scan: {time.time() - t0:.0f} s", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
