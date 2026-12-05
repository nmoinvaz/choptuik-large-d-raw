"""R10' and R12 (PASS_RULES.md amendment A2): the 256-bit stored solve against a 1024-bit solve, on the polynomial truth and on the real rows.
Writes prec.json.

    nice -n 10 ~/venv/bin/python -I run_prec.py
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
HP = os.path.expanduser("~/w1227/hp")
sys.path.insert(0, HERE)
sys.path.insert(0, HP)
import mpmath as mp  # noqa: E402
from flint import arb, ctx  # noqa: E402

import cutcont as C  # noqa: E402

COMMIT, TILTED = "b540c8c9e", os.path.join(HERE, "inputs", "tilted_points_a7.csv")
NS = -18.2
PTS = [("10", s) for s in ("1e-6", "0.25", "0.5", "1", "2")] + [("5", "1"), ("20", "1")]
PTS += [(r, i) for r in ("5", "10", "20", "50") for i in ("0", "0.5", "1", "2", "4", "8")]


def main():
    import formula_cut_refit as R
    R.set_roles = lambda rows: None
    rows = R.load_rows(COMMIT, TILTED, 1e-25)
    assert len(rows) == 1285
    bits = 1024
    T = R.basis(rows, NS, 56, bits)
    ctx.prec = bits
    zs = [R.zeta(r, NS) for r in rows]
    use = list(range(len(rows)))
    sy = {K: R.System(rows, T, use, K, bits) for K in (48, 56)}
    out = {}
    # R10': polynomial truth at 1024 bits
    ctx.prec = bits
    pl = [arb("1.5"), arb("0.7"), arb("-0.4"), arb("0.3")]
    yp = [pl[0] + z * (pl[1] + z * (pl[2] + z * pl[3])) for z in zs]
    mp.mp.dps = 60
    ok10 = True
    r10 = {}
    for K in (48, 56):
        c = sy[K].solve(yp)
        ctx.prec = bits
        F = C.Formula(dict(K=K, n_s_exact=C.load(48)["n_s_exact"], c=[x.mid().str(50, radius=False) for x in c]))
        worst = (mp.mpf(0), None)
        for re, im in PTS:
            D = C.cplx(re, im)
            z = F.zeta(D)[2]
            t = mp.mpf("1.5") + mp.mpf("0.7") * z - mp.mpf("0.4") * z ** 2 + mp.mpf("0.3") * z ** 3
            d = abs(F.value(D) - t)
            lim = max(mp.mpf("1e-30"), 3 * F.b_round(D))
            ok10 &= d <= lim
            if d / lim > worst[0]:
                worst = (d / lim, (re, im, mp.nstr(d, 3), mp.nstr(lim, 3)))
        r10[K] = dict(max_ratio_to_limit=mp.nstr(worst[0], 4), at=worst[1])
        print(f"R10' K{K} (1024 bits): max |fit - f_poly| / max(1e-30, 3 B_round) = {mp.nstr(worst[0], 4)} at {worst[1]}")
    out["R10prime"] = dict(ok=bool(ok10), detail=r10)
    print("R10'", "PASS" if ok10 else "FAIL")
    # R12: real rows, 1024-bit refit against the stored coefficients
    y = [r.y for r in rows]
    stored = {K: C.Formula(C.load(K)) for K in (48, 56)}
    fits = {}
    for K in (48, 56):
        c = sy[K].solve(y)
        ctx.prec = bits
        fits[K] = C.Formula(dict(K=K, n_s_exact=C.load(48)["n_s_exact"], c=[x.mid().str(80, radius=False) for x in c]))
    ok12 = True
    worst = {K: (mp.mpf(0), None) for K in (48, 56)}
    rows12 = []
    for re, im in PTS:
        D = C.cplx(re, im)
        sp = abs(stored[56].value(D) - stored[48].value(D))
        row = dict(Re=re, Im=im, spread=mp.nstr(sp, 4))
        for K in (48, 56):
            with mp.workdps(100):
                d = abs(stored[K].value(C.cplx(re, im)) - fits[K].value(C.cplx(re, im)))
            ratio = d / sp
            ok12 &= ratio <= mp.mpf("1e-6")
            row[f"diff{K}"] = mp.nstr(d, 4)
            row[f"ratio{K}"] = mp.nstr(ratio, 4)
            if ratio > worst[K][0]:
                worst[K] = (ratio, (re, im))
        rows12.append(row)
    for K in (48, 56):
        print(f"R12 K{K}: max |stored - 1024-bit| / spread = {mp.nstr(worst[K][0], 4)} at {worst[K][1]}")
    print("R12", "PASS" if ok12 else "FAIL")
    # coefficient-level comparison
    cd = {}
    for K in (48, 56):
        cs, cf = stored[K].cs, fits[K].cs
        with mp.workdps(100):
            dc = [abs(mp.mpf(a) - mp.mpf(b)) for a, b in zip(cs, cf)]
        cd[K] = dict(max_abs=mp.nstr(max(dc), 4), at_k=int(dc.index(max(dc))), by_k=[mp.nstr(v, 3) for v in dc[::8]])
        print(f"coefficients K{K}: max |stored - 1024| = {cd[K]['max_abs']} at k = {cd[K]['at_k']}; every 8th: {cd[K]['by_k']}")
    # C7: stored c_10 + 1e-12 must violate R12
    viol = False
    for K in (48, 56):
        J = C.load(K)
        c10 = mp.mpf(J["c"][10]) + mp.mpf("1e-12")
        J["c"][10] = mp.nstr(c10, 50)
        Fm = C.Formula(J)
        for re, im in PTS:
            sp = abs(stored[56].value(C.cplx(re, im)) - stored[48].value(C.cplx(re, im)))
            with mp.workdps(100):
                d = abs(Fm.value(C.cplx(re, im)) - fits[K].value(C.cplx(re, im)))
            viol |= d / sp > mp.mpf("1e-6")
    print("C7 (stored c_10 + 1e-12 violates R12 somewhere):", "PASS" if viol else "FAIL")
    out["R12"] = dict(ok=bool(ok12), worst={K: [mp.nstr(worst[K][0], 4), worst[K][1]] for K in (48, 56)}, rows=rows12, coef=cd, C7_ok=bool(viol))
    json.dump(out, open(os.path.join(HERE, "prec.json"), "w"), indent=1, default=str)


main()
