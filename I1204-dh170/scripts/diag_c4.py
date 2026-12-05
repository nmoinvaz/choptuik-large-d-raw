"""Diagnostic for C4 (not a pass rule): why the lobe drift reads r_k = 0.65 d and, at d = 0.1, q = 0.217 (above 0.2)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402

import lib1204 as L  # noqa: E402
import planted as PL  # noqa: E402

Ds = [3.2, 3.15, 3.1, 3.075, 3.05, 3.045]
Ms = [192, 256, 320, 320, 384, 384]
P0 = PL.pulses(Ds, Ms)
c = PL.SCALE["exact"]
for d in (0.1, 0.03):
    Pd = PL.pulses(Ds, Ms, d=d)
    print("d", d)
    print("  D     u_pk   exp(-u^2/2)  w_th(d)/w_th(0)  w_x(d)/w_x(0)  h(d)/h(0)")
    for D, a, b in zip(Ds, P0, Pd):
        r = (D - 3) / 0.1
        m0, md = L.measure(a, "am1"), L.measure(b, "am1")
        u = (md["x_pk"] - 0.0254 * r ** 0.43) / (c["sx"] * r ** 0.43)
        print("  %.3f %6.3f %8.3f %12.4f %14.4f %12.4f" % (D, u, np.exp(-u * u / 2), md["w_th"] / m0["w_th"], md["w_x"] / m0["w_x"], md["h"] / m0["h"]))
