"""lmrow.py --law=LAW --n=N [--nrow=4] [--W=W:its,...] [--out=] K=STATE.npz...: blend the states (one D, a, M, J) into a start for solution n, hold the blend's first
center harmonics and omega softly by Levenberg-Marquardt, then plain Newton"""
import sys, time
import numpy as np
from conv_v import ConvV, newton
kw = dict((v[2:].split("=", 1) + [""])[:2] for v in sys.argv[1:] if v.startswith("--")); states = {}
for spec in (v for v in sys.argv[1:] if not v.startswith("--")):
    k, p = spec.split("=", 1); z = np.load(p); s = ConvV(int(z["M"]), int(z["J"]), float(z["a"]), float(z["e"])); states[int(k)] = z["x"]
LAWS = {"n": lambda k: k, "1/(n+1)": lambda k: 1 / (k + 1), "1/(n+2)": lambda k: 1 / (k + 2), "sqrt": lambda k: k ** 0.5}
n = int(kw["n"]); ks = sorted(states); v = LAWS[kw["law"]]; z = sum(np.prod([(v(n) - v(i)) / (v(k) - v(i)) for i in ks if i != k]) * states[k] for k in ks); t0 = time.time()
N = len(z); idx = list(range(2 * int(kw.get("nrow", 4)))) + [N - 1]; B = np.zeros((len(idx), N))
for i, j in enumerate(idx): B[i, j] = 100.0 if j == N - 1 else 1.0
d = B @ z
def known(x): return min(abs(2 * np.pi / x[s.n] - 2 * np.pi / t[s.n]) for t in states.values())
def line(tag, x):
    h = s.report(x); Y = s.unpack(x)[0][0, s.o[s.p]]
    print(f"   {tag}: |R| {np.linalg.norm(s.res(x)):.1e}  Delta {h['Delta']:.8f}  A {abs(Y[0]):.5f}  h3 {abs(Y[1] / Y[0]):.4f}  tails {h['tail_j']:.0e} {h['tail_mu']:.0e}  nearest given {known(x):.1e}  {time.time() - t0:.0f} s", flush=True)
line("blend", z); mu = 1e-3
if "start" in kw: z = np.load(kw["start"])["x"]; line("start", z)
for W, its in ((float(p), int(k)) for p, k in (c.split(":") for c in kw.get("W", "10:25,1:15").split(","))):
    R, Jm = s.res(z, True); F = np.linalg.norm(np.concatenate([R, W * (B @ z - d)]))
    mu = 1e-3; slow = 0
    for it in range(its):
        H = np.concatenate([Jm, W * B]); r = np.concatenate([R, W * (B @ z - d)]); D = np.linalg.norm(H, axis=0); D = np.maximum(D, 1e-8 * D.max())
        while True:
            Qh, Rh = np.linalg.qr(np.concatenate([H / D, mu * np.eye(len(z))])); dz = np.linalg.solve(Rh, -(Qh[:len(r)].T @ r)) / D
            G = np.linalg.norm(np.concatenate([s.res(z + dz), W * (B @ (z + dz) - d)]))
            if G < F or mu > 1e6: break
            mu *= 4
        if G >= F: break
        slow = slow + 1 if G > 0.99 * F else 0
        z = z + dz; F = G; mu = max(mu / 3, 1e-6); R, Jm = s.res(z, True); line(f"W {W:g} it {it}", z)
        if "out" in kw: np.savez(kw["out"], M=s.M, J=s.J, a=s.a, e=s.e, x=z)
        if np.linalg.norm(R) < 1e-7 or slow >= 2: break
if "held-only" in kw: sys.exit(0)
x = newton(s, z, it=25, show=True)[0]; line("newton", x)
if "out" in kw: np.savez(kw["out"].replace(".npz", "_newton.npz"), M=s.M, J=s.J, a=s.a, e=s.e, x=x)
