"""defl.py M:J KS [--a=0.037] [--law=sqrt] [--n=6] [--rounds=6]: deflated Newton (Farrell, Birkisson, Funke 2015) from next_solution.py's blend.
The known solutions 2..5 and every root found are deflated by 1 + 1/d^2, d the distance in (center row, omega); the step is d_newton/(1 - g.d_newton)."""
import sys, time, numpy as np
from conv_v import ConvV, newton
S = "D:/choptuik-1326ser-out/states/"
kw = dict(v[2:].split("=", 1) for v in sys.argv[1:] if v.startswith("--")); args = [v for v in sys.argv[1:] if not v.startswith("--")]
M, J = map(int, args[0].split(":")); ks = [int(c) for c in args[1]]; A = float(kw.get("a", 0.037)); n = int(kw.get("n", 6)); law = kw.get("law", "sqrt")
LAWS = {"n": lambda k: k, "1/(n+1)": lambda k: 1 / (k + 1), "1/(n+2)": lambda k: 1 / (k + 2), "sqrt": lambda k: k ** 0.5}
s = ConvV(M, J, A, 1 / 44); known = {}
def load(p): z = np.load(p); t = ConvV(int(z["M"]), int(z["J"]), float(z["a"]), float(z["e"])); return t, z["x"]
for k in range(2, n):
    t, x = load(S + f"c{k}_21_100_46.npz"); x, r, st = newton(s, s.lift(t, x), it=25); r = np.linalg.norm(s.res(x)); known[k] = x
    print(f"reference {k}: |R| {r:.1e} Delta {s.report(x)['Delta']:.8f} A {s.report(x)['A']:.5f}", flush=True)
v = LAWS[law]; x0 = sum(np.prod([(v(n) - v(i)) / (v(k) - v(i)) for i in ks if i != k]) * known[k] for k in ks)
cols = []
for part in (0, 1):
    pass
idx = np.concatenate([np.arange(2 * s.K), [s.n]])            # Y at v^0 (re, im by harmonic) and omega
roots = [known[k][idx] for k in range(2, n)]
def eta(y):
    g = np.zeros(len(idx)); le = 0.0
    for r in roots:
        d = y[idx] - r; d2 = d @ d; le += np.log1p(1 / d2); g += -2 * d / (d2 * (d2 + 1))
    return le, g
for rnd in range(int(kw.get("rounds", 6))):
    x = x0.copy(); t0 = time.time(); f, Jm = s.res(x, True); le, g = eta(x); ok = False
    for it in range(40):
        dn = np.linalg.solve(Jm, -f); beta = g @ dn[idx]; d = dn / (1 - beta); c0 = le + np.log(np.linalg.norm(f)); lam = 1.0
        while True:
            y = x + lam * d; fy = s.res(y); ly = eta(y)[0]
            if ly + np.log(np.linalg.norm(fy)) < c0 + np.log1p(-0.1 * lam) or lam < 1 / 64: break
            lam /= 2
        step = np.abs(d[-1]); x = y; rn = np.linalg.norm(fy); q = s.report(x)
        if "show" in kw: print(f"   round {rnd} it {it}: |R| {rn:.1e} damping {lam:.2g} Delta {q['Delta']:.6f} A {q['A']:.4f}", flush=True)
        if rn < 1e-6 or step < 1e-10: ok = True; break
        if not np.isfinite(rn) or rn > 1e9: break
        f, Jm = s.res(x, True); le, g = eta(x)
    x, r, st = newton(s, x, it=10); r = np.linalg.norm(s.res(x)); q = s.report(x); Y = s.unpack(x)[0][0, s.o[s.p]]
    print(f"round {rnd}: |R| {r:.1e} Delta {q['Delta']:.8f} A {q['A']:.5f} h3 {abs(Y[1] / Y[0]):.4f} radius {q['radius']:.3f} tails {q['tail_j']:.0e} {q['tail_mu']:.0e}  {time.time() - t0:.0f} s", flush=True)
    if r > 1e-8: print("   not converged: stop"); break
    np.savez(S + f"defl_{n}_{args[1]}_{law.replace('/', '-')}_{M}_{J}_a{A}_{rnd}.npz", M=M, J=J, a=A, e=1 / 44, x=x); roots.append(x[idx])
