"""blend.py --D= --a= --J= [--M=17] [--n=N] [--laws=] [--out=PREFIX] K=STATE.npz...: the states moved to one D and map parameter a (the series recomposed by conv_v's lift, then Newton), blended by next_solution.py's laws into a start for solution n, then deflated Newton with the given states deflated"""
import sys, time
import numpy as np
from conv_v import ConvV, newton
import ast
src = ast.parse(open('next_solution.py').read()); src.body = [f for f in src.body if isinstance(f, ast.FunctionDef) and f.name in ('center', 'eta', 'deflated')]; exec(compile(src, 'next_solution.py', 'exec'))
kw = dict(v[2:].split("=", 1) for v in sys.argv[1:] if v.startswith("--")); D = float(kw["D"]); A = float(kw["a"]); M, J = int(kw.get("M", 17)), int(kw["J"]); e = 1 / (D - 2); s = ConvV(M, J, A, e)
states = {}
for spec in (v for v in sys.argv[1:] if not v.startswith("--")):
    k, p = spec.split("=", 1); z = [np.load(q) for q in p.split(",")]; t0 = time.time()                     # two files: linear in e between them as the start
    y = [s.lift(ConvV(int(q["M"]), int(q["J"]), float(q["a"]), float(q["e"])), q["x"]) for q in z]
    x = y[0] if len(y) == 1 else y[0] + (y[1] - y[0]) * (e - float(z[0]["e"])) / (float(z[1]["e"]) - float(z[0]["e"]))
    r0 = np.linalg.norm(s.res(x)); x, res, st = newton(s, x, it=25); res = np.linalg.norm(s.res(x)); h = s.report(x); y = s.unpack(x)[0][0, s.o[s.p]]
    print(f"state {k}: |R| {r0:.1e} -> {res:.1e}  Delta {h['Delta']:.8f}  A {h['A']:.5f}  h3 {abs(y[1] / y[0]):.4f}  {time.time() - t0:.0f} s", flush=True); states[int(k)] = x
    if "out" in kw: np.savez(f"{kw['out']}_{k}.npz", M=M, J=J, a=A, e=e, x=x, D=D)
if "n" in kw:
    n = int(kw["n"]); ks = sorted(states); LAWS = {"n": lambda k: k, "1/(n+1)": lambda k: 1 / (k + 1), "1/(n+2)": lambda k: 1 / (k + 2), "sqrt": lambda k: k ** 0.5}
    for law in kw.get("laws", "sqrt,1/(n+2),1/(n+1),n").split(","):
        v = LAWS[law]; x = sum(np.prod([(v(n) - v(i)) / (v(k) - v(i)) for i in ks if i != k]) * states[k] for k in ks); h = s.report(x); y = s.unpack(x)[0][0, s.o[s.p]]; t0 = time.time()
        print(f"start {n} from {ks} law {law}: Delta {h['Delta']:.8f}  A {h['A']:.5f}  h3 {abs(y[1] / y[0]):.4f}  |R| {np.linalg.norm(s.res(x)):.1e}", flush=True)
        xx = newton(s, x, it=25, show=True)[0]; d0 = [abs(2 * np.pi / xx[s.n] - 2 * np.pi / t[s.n]) for t in states.values()]
        if min(d0) < 1e-4 and np.linalg.norm(s.res(xx)) < 1e-6: print("landed on a given state, deflating", flush=True); xx = deflated(s, x, list(states.values()), it=int(kw.get("it", 30)))[0]
        r = np.linalg.norm(s.res(xx)); h = s.report(xx); y = s.unpack(xx)[0][0, s.o[s.p]]
        print(f"solved law {law}: |R| {r:.1e}  Delta {h['Delta']:.10f}  A {h['A']:.7f}  h3 {abs(y[1] / y[0]):.4f}  tails {h['tail_j']:.0e} {h['tail_mu']:.0e}  {time.time() - t0:.0f} s", flush=True)
        if "out" in kw: np.savez(f"{kw['out']}_n{n}_{law.replace('/', '-')}.npz", M=M, J=J, a=A, e=e, x=xx, D=D)
        if r < 1e-9: break
