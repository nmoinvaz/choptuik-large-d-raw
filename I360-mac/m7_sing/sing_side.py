"""Which side of the positive real u-axis y+'s nearest singularity lies on, at M = 5 and 7 (NOT rigorous: the
double-precision continuation and root test of lemma6b1_estimate_M.py, continued along |u| = rho from -3pi/4 to t)."""
import sys
import numpy as np
sys.path.insert(0, ".")
import lemma6b1_estimate_M as E

M = int(sys.argv[1])
y0, w, N = E.start(M, 262.0)
sr = E.integrate(lambda t: (t * E.E3, E.E3), y0, 262.0, 8.0, M, w)
print(f"M = {M}, w = {w.real:.6f}, ray ok {sr.success}")
for rho in (20, 25, 30, 35, 40):
    ts = (-0.4, -0.2, -0.1, -0.05, 0.0, 0.05, 0.1, 0.2, 0.4)
    sa = E.integrate(lambda t, r=rho: (r * np.exp(1j * t), 1j * r * np.exp(1j * t)), E.val(sr, rho), -3 * np.pi / 4,
                     max(ts), M, w)
    row = []
    for t in ts:
        est = E.root_test(M, rho * np.exp(1j * t), E.val(sa, t), w)
        row.append(f"{t:+.2f}: {est[-1]:5.2f}")
    print(f"|u| = {rho}: arc ok {sa.success}; radius at arg u = " + ", ".join(row), flush=True)
