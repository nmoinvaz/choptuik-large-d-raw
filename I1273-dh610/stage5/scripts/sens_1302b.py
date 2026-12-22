"""Post hoc readings after the registered score (raw I1273-mac-close): not part of the rule.
  python sens.py CHECKOUT
1 the registered rule with rows left out or weights changed; 2 S1B's beta0 over the windows with its noise std;
3 beta0 = 0 with one more term (S3: c + a s + b s^2 + d s^3 in y, s = sqrt(e)) against S1B on the same rows and cuts;
4 where y turns: its order on the walk and on the uniform rows; 5 the rows against S1B below D 3.0193"""
import csv, math, os, sys
sys.path.insert(0, os.path.join(sys.argv[1], "solver"))
import numpy as np
import lowD_beta_resolved as R
import lowD_beta_forms as B
la = R.la

def sub(d, keep):
    q = B.Data(d.e[keep], d.y[keep], d.M[keep])
    q.err, q.stretched, q.used = d.err[keep], d.stretched[keep], d.used[keep]
    return q

d = R.load()
print("1. the rule on other row sets")
W = R.WMAX
uni = ~d.stretched
cases = [("registered", np.ones(len(d.e), bool), W), ("no uniform row below D 3.024", ~(uni & (d.e < 0.0239)), W),
         ("no uniform row below D 3.032", ~(uni & (d.e < 0.0319)), W), ("no uniform M 320 row", ~(uni & (d.M == 320)), W),
         ("every eighth walk row", d.stretched & (np.arange(len(d.e)) % 8 == 0) | uni, W),
         ("stage 5 left out (D < 3.00696875): the rows of the 2026-12-22 table", d.e >= 0.00696875 - 1e-12, W),
         ("walk rows of stage 4 only left out (D < 3.00771875)", d.e >= 0.00771875 - 1e-12, W),
         ("no weight cap", np.ones(len(d.e), bool), 1e9), ("weight cap 0.03", np.ones(len(d.e), bool), 0.03)]
for name, keep, w in cases:
    R.WMAX = w
    q = sub(d, keep)
    sc = R.score(q)
    b = sc["S1B"]
    print(f"  {name}: {len(q.e)} rows, {B.describe(R.rule(sc))}; S1B Q {b['Q']:.2f} Z {b['Z']:.2f} H {b['H']:.2f} S {b['S']:.2f}, beta0 "
          f"{b['fits'][0.1]['x'][0]:+.2e}; PW1 Q {sc['PW1']['Q']:.2f} H {sc['PW1']['H']:.2f}")
R.WMAX = W
print("2. S1B's coefficients over the windows (noise std from the fit's covariance at the rows' units)")
sc = R.score(d)
w = np.minimum(B.weights(d.x), W)
def lin(cols, m, y=None):
    rw = np.sqrt(w[m]) / d.unit[m]
    A = cols[m] * rw[:, None]
    s = la.lstsq(A, (d.y if y is None else y)[m] * rw)
    P = la.dd_inv(A.T @ A) @ (A.T * rw)
    std = np.sqrt((P ** 2 @ d.unit[m] ** 2))
    return np.asarray(s.x, float), std
s = d.s
for m in R.WINDOWS:
    k = d.e <= m + 1e-9
    x, sd = lin(np.c_[1 / s, np.ones_like(s), s], k)
    z = -x[0] / x[1]
    print(f"  D <= {3 + m:g}: beta0 {x[0]:+.3e} (std {sd[0]:.1e}), c {x[1]:.5f} ({sd[1]:.1e}), c a {x[2]:+.5f} ({sd[2]:.1e}); beta = 0 at e = {z * z:.1e}")
print("3. beta0 = 0 with one more term, and S1B with one more term: weighted rms in units on D <= 3.1, held-out rms in units (cuts D 3.0135, 3.025, 3.035)")
for name, cols in (("S1B", np.c_[1 / s, np.ones_like(s), s]), ("S2", np.c_[np.ones_like(s), s, s * s]),
                   ("S3", np.c_[np.ones_like(s), s, s * s, s ** 3]), ("S1B + s^2", np.c_[1 / s, np.ones_like(s), s, s * s]),
                   ("S4", np.c_[np.ones_like(s), s, s * s, s ** 3, s ** 4])):
    al = np.ones(len(s), bool)
    x, sd = lin(cols, al)
    r = (d.y - cols @ x) / d.unit
    q = math.sqrt(float(np.sum(w * r * r) / np.sum(w)))
    hs = []
    for cut in R.CUTS:
        ft = d.e > cut + 1e-9
        x1, _ = lin(cols, ft)
        ho = ~ft
        h = (cols[ho] @ x1 - d.y[ho]) / d.unit[ho]
        hs.append(math.sqrt(float(np.sum(w[ho] * h * h) / np.sum(w[ho]))))
    e0 = np.array([0.001, 0.005])
    s0 = np.sqrt(e0)
    c0 = {"S1B": np.c_[1 / s0, np.ones(2), s0], "S2": np.c_[np.ones(2), s0, s0 ** 2], "S3": np.c_[np.ones(2), s0, s0 ** 2, s0 ** 3],
          "S1B + s^2": np.c_[1 / s0, np.ones(2), s0, s0 ** 2], "S4": np.c_[np.ones(2), s0, s0 ** 2, s0 ** 3, s0 ** 4]}[name]
    print(f"  {name}: rms {q:.2f}, held-out {' '.join(f'{h:.2f}' for h in hs)}; y(3.001), y(3.005) {c0[0] @ x:.5f} {c0[1] @ x:.5f}; "
          "coefficients " + " ".join(f"{a:+.4g} ({b:.1g})" for a, b in zip(x, sd)))
print("4. the order of y")
o = np.argsort(d.e)
st = o[d.stretched[o]]
un = o[~d.stretched[o]]
dy = np.diff(d.y[st])
print(f"  walk: y rises with D at {int((dy > 0).sum())} of {len(dy)} neighbours, {d.y[st[0]]:.6f} at D {3 + d.e[st[0]]:.8f} to {d.y[st[-1]]:.6f} at D "
      f"{3 + d.e[st[-1]]:.8f}; highest {d.y[st].max():.6f} at D {3 + d.e[st[np.argmax(d.y[st])]]:.8f}")
du = np.diff(d.y[un])
print(f"  uniform: y falls with D at {int((du < 0).sum())} of {len(du)} neighbours, {d.y[un[0]]:.6f} at D {3 + d.e[un[0]]:.4f}")
x = sc["S1B"]["fits"][0.1]["x"]
g = np.linspace(0.00697, 0.03, 20000)
yy = B.predict(sc["S1B"]["fits"][0.1], g)
print(f"  S1B's maximum {yy.max():.6f} at D {3 + g[np.argmax(yy)]:.5f}")
print("5. every row below D 3.0193 against S1B: row minus form")
with open(R.TABLE, newline="") as f:
    for r in csv.DictReader(f):
        e = float(r["D"]) - 3
        if 0.0109 < e < 0.0195 or (e < 0.0109 and r["grid"] == "uniform" and int(round(e / 3.125e-5)) % 8 == 0):
            print(f"  D {r['D']} M {r['M']}: {float(r['beta_over_sqrt_e']) - float(B.predict(sc['S1B']['fits'][0.1], e)[0]):+.2e}")
print("6. residuals of S1B on the usable rows, in units (runs of one sign)")
res = (d.y - B.predict(sc["S1B"]["fits"][0.1], d.e)) / d.unit
print("  " + " ".join(f"{3 + a:.5f}:{b:+.2f}" for a, b in list(zip(d.e[o], res[o]))[::6] + list(zip(d.e[o], res[o]))[62::1]))
