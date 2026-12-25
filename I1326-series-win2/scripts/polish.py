"""polish.py IN.npz M:J[,M:J...] [--a=] [--D=] [--it=40] [--out=PREFIX]: conv_v's Newton from a stored state, lifted up the given (M, J)"""
import sys, time, numpy as np
from conv_v import ConvV, newton
kw = dict(v[2:].split("=", 1) for v in sys.argv[1:] if v.startswith("--")); args = [v for v in sys.argv[1:] if not v.startswith("--")]
z = np.load(args[0]); t = ConvV(int(z["M"]), int(z["J"]), float(z["a"]), float(z["e"])); x = z["x"]
a = float(kw.get("a", z["a"])); e = 1 / (float(kw["D"]) - 2) if "D" in kw else float(z["e"])
for k, (M, J) in enumerate((int(p), int(q)) for p, q in (v.split(":") for v in args[1].split(","))):
    s = ConvV(M, J, a, e); t0 = time.time(); x = s.lift(t, x); r0 = np.linalg.norm(s.res(x)); x, r, st = newton(s, x, it=int(kw.get("it", 40)), show=True); t = s; h = s.report(x); Y = s.unpack(x)[0][0, s.o[s.p]]
    print(f"M {M} J {J} a {a}: |R| {r0:.1e} -> {r:.1e}, step {st:.0e}, Delta {h['Delta']:.10f}  A {h['A']:.7f}  h3 {abs(Y[1] / Y[0]):.4f}  radius {h['radius']:.3f} tails {h['tail_j']:.0e} {h['tail_mu']:.0e}  {time.time() - t0:.0f} s", flush=True)
    if "out" in kw: np.savez(f"{kw['out']}_{M}_{J}.npz", M=M, J=J, a=a, e=e, x=x)
