"""#1129 step 2 diagnostic (no pass/fail): after s2prec --dmat=hp, R_B and hp's band rows F(1517, a 8) - F(N - 1, a 2)
at z0 still differ by 2.3e-70 (S1's bar 1e-70). Does hp's band depend on its slaving solves' octo-double refinement
steps (HP_SLAVE_REFINE_OD, read once per process; hp's default 4)? This prints hp's band at z0 under the process's
setting against s2prec's R_B, per row group, and saves the band rows as strings for a comparison between settings.
Usage: [HP_SLAVE_REFINE_OD=n] hprefine.py START.npz S2PREC.json OUT.json"""
import sys
import os
import json
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import planted_s2 as q  # noqa: E402


def main():
    state, s2p, outp = sys.argv[1:4]
    t0 = time.time()
    ref = os.environ.get("HP_SLAVE_REFINE_OD", "default (4)")
    z, mt, M, L, D, N = q.setup(state)
    rec = json.load(open(s2p))
    RB = q.add(q.from_strs(rec["RB1"]), q.from_strs(rec["RB2"]))
    FA = q.hp_rows(q.solver(mt, D, N - 1, q.A0M), z)
    FF = q.hp_rows(q.solver(mt, D, q.KSF, q.AF), z)
    hb = q.sub(FF, FA)
    d = q.sub(hb, RB)
    grp = {"p": range(3 * M, 4 * M), "m": range(4 * M, 5 * M), "c": range(5 * M, 6 * M)}
    out = {"refine_od": ref, "all": q.amax(d), "band": q.amax(hb)}
    for g, rg in grp.items():
        out[g] = q.amax([d[i] for i in rg])
    print(f"HP_SLAVE_REFINE_OD {ref}: max|hp band - R_B (s2prec dmat {rec['dmat']}, dps {rec['dps']})| "
          f"{out['all']:.3e} (p {out['p']:.3e}, m {out['m']:.3e}, c {out['c']:.3e}); max|hp band| {out['band']:.3e}; "
          f"{time.time() - t0:.0f} s", flush=True)
    out["hb"] = q.strs(hb)
    json.dump(out, open(outp, "w"), indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
