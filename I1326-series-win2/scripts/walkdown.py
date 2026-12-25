"""walkdown.py STATE.npz DIR D,D,...: conv_walk.py's steps toward smaller D (it only goes up). Secant predictor in e, Newton, |R| < 1e-10, a failed step halved"""
import os, sys, time
import numpy as np
from conv_v import ConvV, newton
z = np.load(sys.argv[1]); M, J, A = int(z["M"]), int(z["J"]), float(z["a"]); os.makedirs(sys.argv[2], exist_ok=True)
stops = [1 / (float(d) - 2) for d in sys.argv[3].split(",")]; hist = [(float(z["e"]), z["x"])]; h = 0.04 * hist[0][0]
while stops:
    e0, x0 = hist[-1]; en = min(e0 + h, stops[0]); q = ConvV(M, J, A, en); t0 = time.time(); p = x0
    if len(hist) > 1: ep, xp = hist[-2]; p = x0 + (x0 - xp) * (en - e0) / (e0 - ep)
    x, r, st = newton(q, p, it=25); r = np.linalg.norm(q.res(x)); D = 2 + 1 / en
    if r > 1e-10: h /= 2; print(f"  e {en:.4e}: |R| {r:.1e}, step halved to {h:.2e}", flush=True); assert h > 1e-5; continue
    rep = q.report(x); Y = q.unpack(x)[0][0, q.o[q.p]]; miss = np.abs(x - p).max() / np.abs(x).max()
    print(f"D {D:.8g}: |R| {r:.1e}  Delta {rep['Delta']:.10f}  A {rep['A']:.7f}  h3 {abs(Y[1] / Y[0]):.4f}  tails {rep['tail_j']:.0e} {rep['tail_mu']:.0e}  predictor missed {miss:.1e}  {time.time() - t0:.0f} s", flush=True)
    np.savez(os.path.join(sys.argv[2], f"D{D:.8g}.npz"), M=M, J=J, a=A, e=en, x=x, D=D); hist.append((en, x))
    if miss < 0.05: h *= 1.7
    if abs(en - stops[0]) < 1e-15: stops.pop(0)
