"""R8 (refit reproduces the stored coefficients), C4, R11 (evaluator against the 1285 data rows), C6 of PASS_RULES.md.

Uses hp/formula_cut_refit.py (load_rows, basis, System) for the refit, as the producer did, and cutcont.py (mpmath) for R11.
Writes refit_check.json and rows_used.csv (the real D set: decimal string, group, sigma).

    nice -n 10 ~/venv/bin/python -I run_refit.py
"""
import copy
import csv
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
HP = os.path.expanduser("~/w1227/hp")
sys.path.insert(0, HERE)
sys.path.insert(0, HP)
import mpmath as mp  # noqa: E402
from flint import ctx  # noqa: E402

import cutcont as C  # noqa: E402

COMMIT = "b540c8c9e"
TILTED = os.path.join(HERE, "inputs", "tilted_points_a7.csv")


def load_all_rows():
    import formula_cut_refit as R
    R.set_roles = lambda rows: None                   # every row is a fit row (Amendment 7: all rows)
    rows = R.load_rows(COMMIT, TILTED, 1e-25)
    return R, rows


def coefs(R, rows, T, K, use, bits=256):
    sy = R.System(rows, T, use, K, bits)
    c = sy.solve()
    ctx.prec = bits
    return [x.mid().str(50, radius=False) for x in c], sy.certified


def main():
    out = {}
    R, rows = load_all_rows()
    by = {}
    for r in rows:
        by[r.group] = by.get(r.group, 0) + 1
    print("rows", len(rows), by)
    assert len(rows) == 1285 and by == {"dd": 1236, "direct": 38, "tilted": 11}, by
    out["rows"] = len(rows)
    out["rows_by_group"] = by
    with open(os.path.join(HERE, "rows_used.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["D", "group", "sigma"])
        for r in rows:
            w.writerow([r.Ds, r.group, repr(r.sigma)])
    ns = -18.2
    T = R.basis(rows, ns, 56, 256)
    alluse = list(range(len(rows)))
    for K in (48, 56):
        J = C.load(K)
        cs, cert = coefs(R, rows, T, K, alluse)
        same = [a == b for a, b in zip(cs, J["c"])]
        ok = all(same) and len(cs) == len(J["c"])
        worst = max((abs(mp.mpf(a) - mp.mpf(b)) / abs(mp.mpf(b)) for a, b in zip(cs, J["c"])), default=0)
        print(f"R8 K{K}: {'PASS' if ok else 'FAIL'} coefficient strings equal {sum(same)}/{len(same)}, max relative difference {mp.nstr(worst, 3)}, ball solve certified {cert}")
        out[f"R8_K{K}"] = dict(ok=ok, equal=sum(same), n=len(same), max_rel_diff=mp.nstr(worst, 5), certified=cert)
        # C4: drop the lowest-D tilted row
        low = min((i for i, r in enumerate(rows) if r.group == "tilted"), key=lambda i: rows[i].D)
        cs4, _ = coefs(R, rows, T, K, [i for i in alluse if i != low])
        diff = max(abs(mp.mpf(a) - mp.mpf(b)) / abs(mp.mpf(b)) for a, b in zip(cs4, J["c"]))
        print(f"C4 K{K}: dropping D {rows[low].Ds}: max relative coefficient change {mp.nstr(diff, 3)} (control passes if > 1e-40): {'PASS' if diff > mp.mpf('1e-40') else 'FAIL'}")
        out[f"C4_K{K}"] = dict(ok=bool(diff > mp.mpf("1e-40")), max_rel_change=mp.nstr(diff, 5))
    # R11 and C6
    mp.mp.dps = 60
    ys = [mp.mpf(r.y.mid().str(70, radius=False)) for r in rows]
    for K in (48, 56):
        J = C.load(K)
        f = C.Formula(J)
        Jc = copy.deepcopy(J)
        Jc["n_s_exact"] = "-18.2"
        fc = C.Formula(Jc)
        bound = J["max_abs_residual_over_sigma"] + 1e-3
        res = [abs(mp.re(f.value(C.cplx(r.Ds))) - y) / r.sigma for r, y in zip(rows, ys)]
        resc = [abs(mp.re(fc.value(C.cplx(r.Ds))) - y) / r.sigma for r, y in zip(rows, ys)]
        m, mc = max(res), max(resc)
        i, ic = res.index(m), resc.index(mc)
        ok, okc = m <= bound, mc > 3.5
        print(f"R11 K{K}: max |formula - Delta|/sigma {mp.nstr(m, 5)} at D {rows[i].Ds} (bound {bound:.4f}): {'PASS' if ok else 'FAIL'}")
        print(f"C6  K{K}: decimal n_s: max {mp.nstr(mc, 5)} at D {rows[ic].Ds} (must exceed 3.5): {'PASS' if okc else 'FAIL'}")
        out[f"R11_K{K}"] = dict(ok=bool(ok), max_r_over_sigma=mp.nstr(m, 6), at=rows[i].Ds, bound=bound)
        out[f"C6_K{K}"] = dict(ok=bool(okc), max_r_over_sigma=mp.nstr(mc, 6), at=rows[ic].Ds)
    json.dump(out, open(os.path.join(HERE, "refit_check.json"), "w"), indent=1)
    allok = all(v["ok"] for k, v in out.items() if isinstance(v, dict) and "ok" in v)
    print("ALL PASS" if allok else "SOME FAILED")
    sys.exit(0 if allok else 1)


main()
