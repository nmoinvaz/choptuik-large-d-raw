"""#1204 step 3, a proposal of which terms balance: term sizes of the marching equations at the stored pulses' peaks (HX and LX chains of stage3.json).
a-equation 2 x a_x = a (p^2 + m^2) + (D-3)(a - a^3): all three terms are in the stored fields, and the equation's residual checks the reading
(the --mutate controls change the equation and must raise it). p- and m-equations divided by c: the term G/c = (D-3)(a^2 - 1) against the unit terms.
python -I step3.py [--mutate=drop3|n2]   writes step3.log (no --mutate) and exits 0 iff the residual is below 1e-3 at every a-peak (with --mutate it must exceed that, exit 0 iff it does)."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402

import files3 as F3  # noqa: E402
import lib1204 as L  # noqa: E402
import tilt1204 as T  # noqa: E402

MUT = next((a.split("=")[1] for a in sys.argv[1:] if a.startswith("--mutate=")), "")
log = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    log.append(s)


def read(D, f):
    r = L.sample_state(f) if D > 3.0449 else T.sample_tilted(f)
    return L.Pulse(r["D"], r["M"], r["p"], r["m"], r["a"])


def at(P, c, x, th, der=0):
    """component c (p, m, a) at (x, th); der = 1: d/d ln x"""
    return float(np.real(P.sp[c](np.log(x), der) @ np.exp(1j * P.k * th)))


res = json.load(open("stage3.json"))["res"]
bad = 0
for which in "HL":
    Ds = [D for D, _ in F3.chain(which)]
    say("== chain %sX: a-equation at the peak of a - 1 (A1 = 2 x a_x, A2 = a (p^2 + m^2), A3 = eps (a - a^3); resid = (A1 - A2 - A3)/A2), G/c = eps (a^2 - 1) at the |p| and |m| peaks" % which)
    say("   %-8s %-8s %-8s %-8s %-9s %-9s %-10s | G/c at |p| pk, |m| pk | eps a_max^2 / e_max" % ("D", "eps", "a_pk", "e_pk", "A1/A2", "A3/A2", "resid"))
    for i, (D, f) in enumerate(F3.chain(which)):
        P = read(D, f)
        eps = D - 3.0
        ma, me = res[which]["am1"]["meas"][i], res[which]["e"]["meas"][i]
        mp_, mm_ = res[which]["absp"]["meas"][i], res[which]["absm"]["meas"][i]
        x, th = ma["x_pk"], ma["th_pk"]
        p, m, a = at(P, "p", x, th), at(P, "m", x, th), at(P, "a", x, th)
        A1 = 2 * at(P, "a", x, th, 1)
        A2 = a * (p * p + m * m)
        e1 = {"": eps, "drop3": 0.0, "n2": 2 * eps}[MUT]
        A3 = e1 * (a - a ** 3)
        resid = (A1 - A2 - A3) / A2
        gc = [eps * (at(P, "a", mm["x_pk"], mm["th_pk"]) ** 2 - 1) for mm in (mp_, mm_)]
        bal = eps * (ma["h"] + 1) ** 2 / me["h"]
        say("   %-8.5f %-8.5f %-8.4f %-8.4f %-9.4f %-9.4f %-10.2e | %.3f %.3f | %.4f" % (D, eps, a, p * p + m * m, A1 / A2, A3 / A2, resid, gc[0], gc[1], bal))
        if D < 3.1 and (abs(resid) >= 1e-3 if not MUT else abs(resid) < 1e-3):
            bad += 1
if MUT:
    say("control --mutate=%s: %d of the D < 3.1 rows kept residual < 1e-3 (must be 0 for the check to be able to fail)" % (MUT, bad))
else:
    say("a-equation residual below 1e-3 at every D < 3.1 row: %s" % ("yes" if bad == 0 else "NO, %d rows" % bad))
    open("step3.log", "w").write("\n".join(log) + "\n")
sys.exit(1 if bad else 0)
