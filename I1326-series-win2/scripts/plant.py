"""plant.py M:J: predict 4 from 1,2,3 and 5 from 2,3,4 (sqrt blend, a 0.045); plain Newton and deflated Newton, against the known states at the same (M, J)"""
import sys, time, numpy as np
from conv_v import ConvV, newton
S = "D:/choptuik-1326ser-out/states/"; M, J = map(int, sys.argv[1].split(":")); s = ConvV(M, J, 0.045, 1 / 44); idx = np.concatenate([np.arange(2 * s.K), [s.n]]); known = {}
for k in range(1, 6):
    z = np.load(S + f"c{k}_17_80_46.npz"); t = ConvV(int(z["M"]), int(z["J"]), float(z["a"]), float(z["e"])); x = newton(s, s.lift(t, z["x"]), it=25)[0]; known[k] = x
    print(f"known {k}: |R| {np.linalg.norm(s.res(x)):.0e} Delta {s.report(x)['Delta']:.8f} A {s.report(x)['A']:.5f}", flush=True)
def eta(y, roots):
    g = np.zeros(len(idx)); le = 0.0
    for r in roots:
        d = y[idx] - r[idx]; d2 = d @ d; le += np.log1p(1 / d2); g += -2 * d / (d2 * (d2 + 1))
    return le, g
def solve(x, roots, it=40):
    f, Jm = s.res(x, True); le, g = eta(x, roots)
    for k in range(it):
        dn = np.linalg.solve(Jm, -f); d = dn / (1 - g @ dn[idx]); c0 = le + np.log(np.linalg.norm(f)); lam = 1.0
        while True:
            y = x + lam * d; fy = s.res(y)
            if eta(y, roots)[0] + np.log(np.linalg.norm(fy)) < c0 + np.log1p(-0.1 * lam) or lam < 1 / 64: break
            lam /= 2
        x = y; rn = np.linalg.norm(fy)
        if rn < 1e-6 or not np.isfinite(rn) or rn > 1e9: break
        f, Jm = s.res(x, True); le, g = eta(x, roots)
    x = newton(s, x, it=10)[0]; return x, np.linalg.norm(s.res(x))
for n, ks in ((4, (1, 2, 3)), (5, (2, 3, 4)), (5, (3, 4))):
    w = {k: np.prod([(n ** .5 - i ** .5) / (k ** .5 - i ** .5) for i in ks if i != k]) for k in ks}; x0 = sum(w[k] * known[k] for k in ks)
    for name, roots in (("plain", []), ("deflated", [known[k] for k in range(1, n)])):
        t0 = time.time(); x, r = solve(x0, roots); q = s.report(x); hit = [k for k in known if np.linalg.norm(x[idx] - known[k][idx]) < 1e-6]
        print(f"M {M} J {J}: {n} from {ks} {name:8s}: |R| {r:.0e} Delta {q['Delta']:.8f} A {q['A']:.5f} is {hit} (wanted [{n}])  {time.time() - t0:.0f} s", flush=True)
