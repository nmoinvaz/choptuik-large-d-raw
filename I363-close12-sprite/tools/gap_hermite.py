"""Hermite interpolation of F_+-3/A across the open gap of the circle from the stored du/dx at the two fronts, and the same on stretches that
were walked (the interpolant against the walked points). Reads the records, writes nothing. Usage: gap_hermite.py FWD_FILE REV_FILE"""
import sys, json, numpy as np
def recs(fn):
    return [q for q in (json.loads(l) for l in open(fn)) if q["stage"].startswith("arc") and not q.get("seed") and abs(abs(complex(*q["x"])) - 12) < 1e-9 * 12]
c = lambda z: complex(*z)
def pt(q):
    x = c(q["x"]); u = np.array([c(q["u"][0]), c(q["u"][1])]); du = np.array([c(q["du"][0]), c(q["du"][1])])
    return np.angle(x), u, du * 1j * x            # d u / d theta = du/dx * i x
def herm(p0, p1, th):
    t0, u0, d0 = p0; t1, u1, d1 = p1; h = t1 - t0; s = (th - t0) / h
    h00, h10, h01, h11 = 2*s**3-3*s**2+1, s**3-2*s**2+s, -2*s**3+3*s**2, s**3-s**2
    return h00*u0 + h10*h*d0 + h01*u1 + h11*h*d1
F, R = recs(sys.argv[1]), recs(sys.argv[2])
p0 = pt(F[-1]); p1 = pt(max(R, key=lambda q: abs(np.angle(c(q["x"])) - p0[0]) * -1 if False else -np.angle(c(q["x"]))))
p1 = pt(min(R, key=lambda q: np.angle(c(q["x"]))))              # the reverse front: the smallest angle reached on the circle
print(f"forward front arg {p0[0]:.5f}, reverse front arg {p1[0]:.5f}, gap {p1[0]-p0[0]:.5f} rad")
th = np.linspace(p0[0], p1[0], 401)
for k, name in enumerate(("F_3/A", "F_-3/A")):
    v = np.array([herm(p0, p1, t)[k] for t in th])
    steps = np.angle(v[1:] / v[:-1])
    print(f"{name}: |u| at the ends {abs(p0[1][k]):.4g} {abs(p1[1][k]):.4g}; Hermite interpolant: min |u| {abs(v).min():.4g}, phase change {steps.sum():+.4f} rad "
          f"(end values' principal step {np.angle(p1[1][k]/p0[1][k]):+.4f}), largest step {abs(steps).max():.3f}")
# test of the interpolation: on walked stretches of 0.10 rad (and 0.05), the interpolant between two walked points against the walked points between
for name, recs_ in (("forward", F), ("reverse", R)):
    pts = sorted(((np.angle(c(q["x"])), q) for q in recs_), key=lambda a: a[0])
    ths = np.array([a[0] for a in pts])
    for span in (0.05, 0.10):
        worst = 0.0; n = 0
        for i in range(0, len(pts)):
            j = np.searchsorted(ths, ths[i] + span)
            if j >= len(pts) or abs(ths[j] - ths[i] - span) > 0.01: continue
            a, b = pt(pts[i][1]), pt(pts[j][1])
            for m in range(i + 1, j):
                w = pt(pts[m][1]); h = herm(a, b, w[0])
                worst = max(worst, float(np.max(np.abs(h - w[1]) / np.abs(w[1])))); n += 1
        print(f"{name} walked points: Hermite over {span} rad, {n} interior points, worst relative error {worst:.2e}")
