"""C2: the evaluator's peak height equals a direct march to (x_pk, theta_pk), relative 1e-8; --mutate=shift moves theta_pk by one grid step."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402

import files1204 as F  # noqa: E402
import lib1204 as L  # noqa: E402

shift = "--mutate=shift" in sys.argv
rows, bad = [], 0
for which in ("H", "L"):
    for D, f in F.chain(which):
        r = L.sample_state(f)
        P = L.Pulse(r["D"], r["M"], r["p"], r["m"], r["a"])
        for name in L.FIELDS:
            m = L.measure(P, name)
            th = m["th_pk"] + (np.pi / r["M"] if shift else 0.0)
            p, mm, a = L.march_point(f, m["x_pk"])
            c = {"p": L.fourier_pt(p, True, th), "m": L.fourier_pt(mm, True, th), "a": L.fourier_pt(a, False, th)}
            direct = float(L.Pulse.combine(name, c))
            rel = abs(direct - m["h"]) / abs(m["h"])
            ok = rel > 1e-6 if shift else rel <= 1e-8
            bad += not ok
            rows.append(dict(chain=which, D=D, field=name, h=m["h"], direct=direct, rel=rel))
            print("%s D %.4f %-4s h %.10g direct %.10g rel %.2e %s" % (which, D, name, m["h"], direct, rel, "ok" if ok else "FAIL"), flush=True)
json.dump(dict(mutate="shift" if shift else "", rows=rows, bad=bad), open("c2_shift.json" if shift else "c2.json", "w"), indent=1)
sys.exit(1 if bad else 0)
