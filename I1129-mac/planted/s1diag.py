"""#1129 step 2 diagnostic (no pass/fail): S1 failed at z0 (max|R_B - hp's band rows| 1.2e-59, bar 1e-70; the same with
band 2 dropped). Is hp's Y - A_0 independent of (ks, a), and how is the gap shaped? For each hp configuration (ks, a):
max|F(ks, a) - F_A0(z0)| - R_B1 - R_B2 per row group (p, m, c), its distance from F(1517, a 8), and the ratio
(hp band - R_B)/R_B1 per group (min, median, max over rows with |R_B1| > 1e-50). All at 1024 bits.
Usage: s1diag.py START.npz Z0.json OUT.json [--cfg=ks:a,ks:a,...]"""
import sys
import os
import json

import numpy as np
from flint import ctx

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import planted_s2 as q  # noqa: E402
from band1_family import opt  # noqa: E402


def main():
    z, mt, M, L, D, N = q.setup(sys.argv[1])
    rec = json.load(open(sys.argv[2]))
    FA0, R1, R2 = q.from_strs(rec["FA0"]), q.from_strs(rec["RB1"]), q.from_strs(rec["RB2"])
    RB = q.add(R1, R2)
    cfg = [(int(c.split(":")[0]), float(c.split(":")[1]))
           for c in opt("cfg", "1517:8,1717:8,1517:16,1717:16,1717:4,1717:2").split(",")]
    out, ref = {}, None
    grp = {"p": range(3 * M, 4 * M), "m": range(4 * M, 5 * M), "c": range(5 * M, 6 * M)}
    for ks, a in cfg:
        try:
            F = q.hp_rows(q.solver(mt, D, ks, a), z)
        except BaseException as e:  # noqa: BLE001
            print(f"ks {ks} a {a}: not available ({type(e).__name__}: {e})", flush=True)
            continue
        hb = q.sub(F, FA0)
        d = q.sub(hb, RB)
        ctx.prec = q.BC
        r = {"all": q.amax(d), "rest": q.amax([d[i] for i in list(range(3 * M)) + [L - 1]])}
        for g, rg in grp.items():
            r[g] = q.amax([d[i] for i in rg])
            rat = sorted(float((d[i] / R1[i]).mid()) for i in rg if abs(float(R1[i].mid())) > 1e-50)
            r[g + "_ratio"] = (rat[0], rat[len(rat) // 2], rat[-1]) if rat else None
        if ref is None:
            ref = hb
        r["vs_first"] = q.amax(q.sub(hb, ref))
        out[f"{ks}:{a:g}"] = r
        print(f"ks {ks} a {a:g}: max|hp band - R_B| {r['all']:.3e} (p {r['p']:.3e}, m {r['m']:.3e}, c {r['c']:.3e}; "
              f"rows outside the horizon block {r['rest']:.1e}); against the first config {r['vs_first']:.3e}; "
              "ratio to R_B1 (min, median, max): " + ", ".join(
                  f"{g} " + ("-" if r[g + '_ratio'] is None else "(%.3e, %.3e, %.3e)" % r[g + "_ratio"])
                  for g in grp), flush=True)
    json.dump(out, open(sys.argv[3], "w"), indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
