"""where one M = 5 residual at the second zero spends its time: stage timings, step counts, stack dump at 90 s"""
import faulthandler, sys, time
import numpy as np
sys.path.insert(0, ".")
import inner_np as I
import scipy.integrate as si
faulthandler.dump_traceback_later(90, exit=True)
x = np.array([3.770594553, 1.128592497, 0.280366556, 0.010353517, 0.025880418, 0.003418834])
M = int(sys.argv[1])
x = x[:2 + 2 * ((M - 1) // 2)]
w = I.W0 * x[1]
m = I.Inner(M, w, I.Fh_from(x, M), True)
r0 = m.r0_for(); phi = (np.pi / 2 + I.DELTA) / 2
t = time.time()
Y, jt, terr = m.series_at(r0 * np.exp(1j * phi), J=int(1.2 / (2 * r0 * r0)) + 40)
print(f"M {M}: r0 {r0:.4f}, series J {int(1.2 / (2 * r0 * r0)) + 40}, used {jt}, tail ratio {terr:.1e}, |Y| {np.abs(Y).max():.2e}, {time.time() - t:.1f} s", flush=True)
orig = si.solve_ivp
def traced(*a, **k):
    t0 = time.time(); s = orig(*a, **k)
    print(f"  solve_ivp {a[1]}: nfev {s.nfev}, {time.time() - t0:.1f} s, |y_end| {np.abs(s.y[:, -1]).max():.2e}", flush=True); return s
I.solve_ivp = traced
for b in (0.12, 0.15, 0.2):
    t = time.time(); Yb = m.integrate(Y, "ray", r0, b, phi)
    print(f"ray r0 -> {b}: {time.time() - t:.1f} s", flush=True)
for b in (0.1129, 0.15, 0.2):
    Yb = m.integrate(Y, "ray", r0, b, phi)
    t = time.time()
    try:
        Ye = m.integrate(Yb, "arc", phi, 0.0, b)
        print(f"arc at r {b}: {time.time() - t:.1f} s", flush=True)
    except Exception as ex:
        print(f"arc at r {b}: failed after {time.time() - t:.1f} s: {ex}", flush=True)
