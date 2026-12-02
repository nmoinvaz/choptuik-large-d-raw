"""#1129 step 2 diagnostic (no pass/fail): S1 failed at z0 (max|R_B - hp's band rows| 1.2e-59, bar 1e-70; ratio to R_B1
about 3.8e-16 in every row group). Does R_B depend on the precision of its chain? The same chain as planted_s2's
z0eval (profile to order N + 2, s_1 and s_2 in s form, sums at t_J at 1024 bits, the s~_0/t term kept), with the
profile at DPS digits and the solves at that profile's bits; R_B against z0eval's (127 digits, 425 bits) and against
hp's F(1517, a 8) - F_A0(z0). Also the order-0 terms s~_0 of s_1 and s_2 (absolute, and over the largest term at t_J).
--dmat=hp: the d/dtheta matrices as hp's octo-double lanes apply them (profile_s.dmat_hp: hi + lo + c, about 1e-45
relative from the exact ones) in the profile and in the band solves alike, in place of the exact ones.
Usage: s2prec.py START.npz Z0.json OUT.json [--dps=160] [--dmat=exact|hp] [--L=800] [--tmp=DIR]"""
import sys
import os
import json
import time

import numpy as np
import mpmath as mp
from flint import arb, fmpq_poly, ctx

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import planted_s2 as q  # noqa: E402
import a1_step as a1  # noqa: E402
import band2 as b2  # noqa: E402
import band2s as b2s  # noqa: E402
from band1_family import opt  # noqa: E402


def main():
    state, z0p, outp = sys.argv[1:4]
    dps, Lb, dm = int(opt("dps", "160")), int(opt("L", "800")), opt("dmat", "exact")
    assert dm in ("exact", "hp"), dm
    z, mt, M, L, D, N = q.setup(state)
    rec = json.load(open(z0p))
    sign = int(rec["S0"]["sign"])
    x, t = q.tj(mt, q.A0M)
    rows = q.Rows(M, L, x, q.KFREEZE)
    t0 = time.time()
    print(f"s2prec start {q.utc()}; {state}; dps {dps}, dmat {dm}, L {Lb}", flush=True)
    ampl = os.path.join(q.TMP, f"z0_ampl_dps{dps}" + ("_dmathp" if dm == "hp" else "") + ".npz")
    sys.path.insert(0, a1.SPATH)
    sys.path.insert(0, a1.MOBDEF)
    import mobius_mp
    from profile_s import profile, dmat_hp
    if dm == "hp":
        mp.mp.dps = dps
        Do, De, Dox, Dex, rel = dmat_hp(M)
        dev = max(max(abs(x - y) for x, y in zip(mobius_mp.dmat_odd_mp(M).flat, Dox.flat)),
                  max(abs(x - y) for x, y in zip(mobius_mp.dmat_even_mp(M).flat, Dex.flat)))
        assert 0 < rel < mp.mpf("1e-45") and dev < mp.mpf(10) ** (8 - dps), (rel, dev)
        print(f"dmat hp: largest relative difference from the exact matrices 1e{float(mp.log10(rel)):.1f}; "
              f"mobius_mp's exact against dmat_hp's exact {float(dev):.1e}", flush=True)
        mobius_mp.dmat_odd_mp = lambda m: Do
        mobius_mp.dmat_even_mp = lambda m: De
    if not os.path.exists(ampl):
        mt2, a, _, sec, Dl, coef = profile(state, a1.MOBDEF, N + 2, dps, q.A0M, "0", "exact", "exact")
        np.savez_compressed(ampl, **coef, prec=mp.mp.prec, dps=dps, K=N + 2, a=a, D=mt2["D"], Delta=str(Dl))
        print(f"profile: K {N + 2}, dps {dps} ({mp.mp.prec} bits), a {a}: series {sec:.0f} s", flush=True)
    else:
        print(f"profile reused: {ampl}", flush=True)
    pr = a1.load(ampl, state, a1.MOBDEF)
    Rq = a1.residuals(pr)
    prec = pr.prec
    ops1 = b2s.OpsS(pr, Rq, Lb + 6, prec)
    At1, _ = b2.solve(ops1, ops1.F1, 1, Lb + 3, lab="s_1")
    del ops1
    S1 = {f: [fmpq_poly([b2.q_of(At1[f][j + 1][i]) for j in range(Lb + 3)]) for i in range(pr.M)]
          for f in b2s.FIELDS}
    ops = b2s.OpsS(pr, Rq, Lb + 3, prec)
    frc = ops.q2(S1)
    At2, _ = b2.solve(ops, frc, 2, Lb, lab="s_2")
    del ops, frc
    bv = q.band_vals(pr, At1, At2, t, Lb)
    R1, R2 = rows(bv[1], sign), rows(bv[2], sign)
    out = {"dps": dps, "prec": prec, "L": Lb, "dmat": dm}
    ctx.prec = q.BC
    tc = arb(t)
    for k, At in ((1, At1), (2, At2)):
        s0 = max(abs(float(arb(At[f][0][i]).mid())) for f in q.BANDF for i in range(M))
        big = max(abs(float((arb(At[f][m][i]) * tc ** m).mid())) for f in q.BANDF for i in range(M)
                  for m in range(len(At[f])))
        out[f"s0_{k}"], out[f"big_{k}"] = s0, big
        print(f"s_{k}: max|s~_0| {s0:.3e}; largest term of s~ at t_J {big:.3e}", flush=True)
    R1o, R2o = q.from_strs(rec["RB1"]), q.from_strs(rec["RB2"])
    out["dR1"], out["dR2"] = q.amax(q.sub(R1, R1o)), q.amax(q.sub(R2, R2o))
    print(f"against z0eval's (127 digits, 425 bits, exact dmat): max|dR_B1| {out['dR1']:.3e}, max|dR_B2| {out['dR2']:.3e}",
          flush=True)
    FA0 = q.from_strs(rec["FA0"])
    hb = q.sub(q.hp_rows(q.solver(mt, D, q.KSF, q.AF), z), FA0)
    out["new_vs_hp"] = q.amax(q.sub(q.add(R1, R2), hb))
    out["old_vs_hp"] = q.amax(q.sub(q.add(R1o, R2o), hb))
    print(f"against hp's F({q.KSF}, a {q.AF:g}) - F_A0: this R_B {out['new_vs_hp']:.3e}, z0eval's "
          f"{out['old_vs_hp']:.3e}; {time.time() - t0:.0f} s", flush=True)
    out["RB1"], out["RB2"] = q.strs(R1), q.strs(R2)
    json.dump(out, open(outp, "w"), indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
