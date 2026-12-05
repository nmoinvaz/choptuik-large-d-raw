"""R1-R7 and controls C1-C3 of PASS_RULES.md. Writes checks.json; exit 1 if a check fails or a control does not fire.

    nice -n 10 ~/venv/bin/python -I run_checks.py
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mpmath as mp  # noqa: E402

import cutcont as C  # noqa: E402

TOL = mp.mpf("1e-30")
OUT = {}
FAIL = []


def rec(name, ok, **kw):
    OUT[name] = dict(ok=bool(ok), **kw)
    if not ok:
        FAIL.append(name)
    print(("PASS " if ok else "FAIL ") + name, {k: (mp.nstr(v, 5) if isinstance(v, (mp.mpf, mp.mpc)) else v) for k, v in kw.items()})


def main():
    mp.mp.dps = 60
    F = {K: C.Formula(C.load(K)) for K in (48, 56)}
    for K, f in F.items():
        assert f.K == K and len(f.cs) == K + 1
    # R1 + C1
    for K, f in F.items():
        for Ds in ("4", "10", "1000"):
            ref = mp.mpf(C.real_flint(f.J, Ds).mid().str(60, radius=False))
            mine = f.value(C.cplx(Ds))
            d = abs(mine - ref)
            rec(f"R1 K{K} D{Ds}", d <= TOL and abs(mp.im(mine)) <= TOL, diff=d, value=mp.re(mine), im=abs(mp.im(mine)))
            other = f.value(C.cplx(Ds), "other")
            dc = abs(other - ref)
            rec(f"C1 K{K} D{Ds} (control: must exceed 1e-30)", dc > TOL, diff=dc)
    # R2 + C2
    for K, f in F.items():
        Dp, Dm = C.cplx("10", "1"), C.cplx("10", "-1")
        a, b = f.value(Dp), f.value(Dm)
        d = abs(b - mp.conj(a))
        rec(f"R2 K{K} D10+1i", d <= TOL, diff=d, value_re=mp.re(a), value_im=mp.im(a))
        ah, bh = f.value(Dp, "halfplane"), f.value(Dm, "halfplane")
        dh = abs(bh - mp.conj(ah))
        rec(f"C2 K{K} (control, half-plane branch: must exceed 1e-30)", dh > TOL, diff=dh)
        ao, bo = f.value(Dp, "other"), f.value(Dm, "other")
        dof = abs(bo - mp.conj(ao))
        OUT[f"C2note K{K} plain other branch conj diff"] = mp.nstr(dof, 5)
        print("   note: the plain other branch is conjugate-symmetric, diff", mp.nstr(dof, 5))
    # grid of points used in steps 2 and 3
    pts = [("10", s) for s in ("1e-6", "0.25", "0.5", "1", "2")] + [("5", "1"), ("20", "1")]
    pts += [(r, i) for r in ("5", "10", "20", "50") for i in ("0", "0.5", "1", "2", "4", "8")]
    # R3, R4, R5
    worst3 = worst4 = worstB = mp.mpf(0)
    maxz = mp.mpf(0)
    for K, f in F.items():
        for re, im in pts:
            D = C.cplx(re, im)
            _, _, z = f.zeta(D)
            _, _, zh = f.zeta(D, "hp")
            maxz = max(maxz, abs(z))
            worst3 = max(worst3, abs(z - zh))
            v60 = f.value(D)
            with mp.workdps(100):
                v100 = f.value(C.cplx(re, im))
            worst4 = max(worst4, abs(v60 - v100) / max(1, abs(v60)))
            worstB = max(worstB, f.b_round(D))
    rec("R3 branch: max |zeta| (<1) and max |zeta - zeta_hp| (<=1e-50)", maxz < 1 and worst3 <= mp.mpf("1e-50"), max_abs_zeta=maxz, diff=worst3)
    rec("R4 60 vs 100 digits, max relative difference (<=1e-30)", worst4 <= TOL, diff=worst4)
    rec("R5 B_round max over grid (<=1e-16)", worstB <= mp.mpf("1e-16"), B_round=worstB)
    # R6 + C3, R7
    for K, f in F.items():
        D10 = C.cplx("10")
        an = f.deriv(D10)
        h = mp.mpf("1e-20")
        fd = (f.value(C.cplx("10") + h) - f.value(C.cplx("10") - h)) / (2 * h)       # central difference, O(h^2) = 1e-40
        rec(f"R6 K{K} dDelta/dD at 10, analytic vs central difference", abs(an - fd) <= mp.mpf("1e-25"), diff=abs(an - fd), deriv=mp.re(an), im=abs(mp.im(an)))
        mut = f.deriv(D10, mutate=True)
        rec(f"C3 K{K} (control, no 2/(3-D_s): must differ by >1e-25)", abs(mut - fd) > mp.mpf("1e-25"), diff=abs(mut - fd))
        v = f.value(C.cplx("10", "1e-6"))
        d7 = abs(mp.im(v) / mp.mpf("1e-6") - mp.re(an))
        rec(f"R7 K{K} Im Delta(10+1e-6i)/1e-6 vs derivative (<=1e-10)", d7 <= mp.mpf("1e-10"), diff=d7)
    json.dump(OUT, open(os.path.join(HERE, "checks.json"), "w"), indent=1, default=str)
    print("ALL PASS" if not FAIL else f"FAILED: {FAIL}")
    sys.exit(1 if FAIL else 0)


main()
