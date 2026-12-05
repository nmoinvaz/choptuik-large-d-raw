"""R13 and C8 of PASS_RULES.md (amendment A3): Cauchy-integral evaluation of the continuation at complex D.

    nice -n 10 ~/venv/bin/python -I run_cauchy.py
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mpmath as mp  # noqa: E402

import cutcont as C  # noqa: E402

mp.mp.dps = 60


def integral(F, D, sign=1):
    cs = [mp.mpf(s) for s in F.cs]
    Ds = mp.mpf(F.nss) + 2
    a, b = (Ds + 3) / 2, (3 - Ds) / 2

    def rho(th):
        return sign * mp.im(C.series_value(cs, 2 * mp.expjpi(-th / mp.pi) - 1))

    f = lambda th: rho(th) * b * mp.sin(th) / (a + b * mp.cos(th) - D)  # noqa: E731
    dinf = mp.re(C.series_value(cs, mp.mpf(-1)))
    return dinf + mp.quad(f, mp.linspace(0, mp.pi, 9)) / mp.pi


def main():
    out, ok = {}, True
    for K in (48, 56):
        F = C.Formula(C.load(K))
        for re, im in (("10", "1"), ("5", "1")):
            D = C.cplx(re, im)
            ser = F.value(D)
            try:
                integ = integral(F, D)
                d = abs(integ - ser)
                dc = abs(integral(F, D, -1) - ser)
                good = d <= mp.mpf("1e-20") and dc > mp.mpf("1e-20")
                print(f"R13 K{K} D {re}+{im}i: |integral - series| = {mp.nstr(d, 4)}; control C8 (rho -> -rho) {mp.nstr(dc, 4)}: {'PASS' if good else 'FAIL'}")
                out[f"K{K}_{re}+{im}i"] = dict(ok=bool(good), diff=mp.nstr(d, 4), control=mp.nstr(dc, 4))
                ok &= good
            except Exception as e:
                print(f"R13 K{K} D {re}+{im}i: not done ({type(e).__name__}: {e})")
                out[f"K{K}_{re}+{im}i"] = dict(ok=False, error=str(e))
                ok = False
    json.dump(out, open(os.path.join(HERE, "cauchy.json"), "w"), indent=1)
    print("ALL PASS" if ok else "SOME FAILED OR NOT DONE")


main()
