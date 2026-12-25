"""lmfree.py IN.npz M:J [--it=40] [--out=]: the series equations alone by Levenberg-Marquardt (column scaled) from a stored state lifted to (M, J)"""
import sys, time
import numpy as np
from conv_v import ConvV
kw = dict(v[2:].split("=", 1) for v in sys.argv[1:] if v.startswith("--")); args = [v for v in sys.argv[1:] if not v.startswith("--")]
z0 = np.load(args[0]); t = ConvV(int(z0["M"]), int(z0["J"]), float(z0["a"]), float(z0["e"])); M, J = (int(v) for v in args[1].split(":")); s = ConvV(M, J, float(kw.get("a", t.a)), t.e); z = s.lift(t, z0["x"]); mu = 1e-4; t0 = time.time()
R, Jm = s.res(z, True); F = np.linalg.norm(R)
for it in range(int(kw.get("it", 40))):
    D = np.linalg.norm(Jm, axis=0); D = np.maximum(D, 1e-8 * D.max())
    while True:
        Qh, Rh = np.linalg.qr(np.concatenate([Jm / D, mu * np.eye(len(z))])); dz = np.linalg.solve(Rh, -(Qh[:len(R)].T @ R)) / D; G = np.linalg.norm(s.res(z + dz))
        if G < F or mu > 1e2: break
        mu *= 8
    if not G < F: break
    z = z + dz; F = G; mu = max(mu / 4, 1e-12); R, Jm = s.res(z, True); h = s.report(z); Y = s.unpack(z)[0][0, s.o[s.p]]
    print(f"   it {it}: |R| {F:.1e}  step {np.abs(dz).max():.1e}  mu {mu:.0e}  Delta {h['Delta']:.8f}  A {abs(Y[0]):.5f}  h3 {abs(Y[1] / Y[0]):.4f}  tails {h['tail_j']:.0e} {h['tail_mu']:.0e}  {time.time() - t0:.0f} s", flush=True)
    if "out" in kw: np.savez(kw["out"], M=M, J=J, a=s.a, e=s.e, x=z)
    if F < float(kw.get("tol", 1e-13)): break
if "out" in kw: np.savez(kw["out"], M=M, J=J, a=s.a, e=s.e, x=z)
