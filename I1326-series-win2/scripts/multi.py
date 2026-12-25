"""multi.py N KS M:J,M:J,... [--a=0.045]: plain Newton (conv_v.newton) from next_solution.py's blend for each law, at each (M, J), D 46"""
import sys, time, numpy as np
from conv_v import ConvV, newton
S = "D:/choptuik-1326ser-out/states/"
kw = dict(v[2:].split("=", 1) for v in sys.argv[1:] if v.startswith("--")); args = [v for v in sys.argv[1:] if not v.startswith("--")]
n = int(args[0]); ks = [int(c) for c in args[1]]; A = float(kw.get("a", 0.045)); LAWS = {"n": lambda k: k, "1/(n+1)": lambda k: 1 / (k + 1), "1/(n+2)": lambda k: 1 / (k + 2), "sqrt": lambda k: k ** 0.5}
for M, J in ((int(p), int(q)) for p, q in (v.split(":") for v in args[2].split(","))):
    s = ConvV(M, J, A, 1 / 44); known = {}
    for k in ks:
        z = np.load(S + f"{kw.get('pre', '')}c{k}_{kw.get('ref', '17_80')}_46.npz"); t = ConvV(int(z["M"]), int(z["J"]), float(z["a"]), float(z["e"])); known[k] = s.lift(t, z["x"])
    for law in kw.get("laws", "sqrt,1/(n+2),1/(n+1),n").split(","):
        v = LAWS[law]; x = sum(np.prod([(v(n) - v(i)) / (v(k) - v(i)) for i in ks if i != k]) * known[k] for k in ks); t0 = time.time(); y, r, st = newton(s, x, it=30); r = np.linalg.norm(s.res(y)); q = s.report(y)
        Y = s.unpack(y)[0][0, s.o[s.p]]; print(f"{n} from {args[1]} {law:8s} M {M} J {J}: |R| {r:.1e}  Delta {q['Delta']:.8f}  A {q['A']:.5f}  h3 {abs(Y[1] / Y[0]):.4f}  radius {q['radius']:.3f}  {time.time() - t0:.0f} s", flush=True)
        if r < 1e-9: np.savez(S + f"multi{kw.get('pre', '')}{kw.get('ref', '17_80')}_{n}_{args[1]}_{law.replace('/', '-')}_{M}_{J}.npz", M=M, J=J, a=A, e=1 / 44, x=y)
