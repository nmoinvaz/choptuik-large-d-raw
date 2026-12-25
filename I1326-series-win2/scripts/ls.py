"""ls.py STATE.npz [--out=FILE] [--delta=0.1] [--it=30]: Lyapunov-Schmidt on the two weak directions of the series system. With U, V the left and right vectors of the two
smallest singular values of the column-scaled Jacobian at the start, solve R(z) = U g, V^T D (z - z0) = t for z and g at each t (a regular system), then Newton
with a trust radius on g(t) = 0 in the two numbers t"""
import sys, time
import numpy as np
from conv_v import ConvV
kw = dict((v[2:].split("=", 1) + [""])[:2] for v in sys.argv[1:] if v.startswith("--")); a = [v for v in sys.argv[1:] if not v.startswith("--")]
z = np.load(a[0]); M, J, A, e = int(z["M"]), int(z["J"]), float(z["a"]), float(z["e"]); z0 = z["x"]; s = ConvV(M, J, A, e)
if "lift" in kw: old = s; M, J = (int(v) for v in kw["lift"].split(":")); s = ConvV(M, J, A, e); z0 = s.lift(old, z0)
N = len(z0); t0 = time.time()
R, Jm = s.res(z0, True); D = np.linalg.norm(Jm, axis=0); D = np.maximum(D, 1e-8 * D.max()); Us, sv, Vt = np.linalg.svd(Jm / D); U, V = Us[:, -2:].copy(), Vt[-2:].T.copy(); del Us, Vt
print(f"|R| {np.linalg.norm(R):.2e}  singular values: smallest {sv[-1]:.2e} {sv[-2]:.2e}, next {sv[-3]:.2e}  {time.time() - t0:.0f} s", flush=True)
def bordered(x):
    Jm = s.res(x, True)[1]; H = np.zeros((N + 2, N + 2)); H[:N, :N] = Jm / D; H[:N, N:] = -U; H[N:, :N] = V.T; return np.linalg.inv(H)
def miss(x, g, t): return np.concatenate([s.res(x) - U @ g, V.T @ (D * (x - z0)) - t])
def inner(t, x, g, Hi):
    F = miss(x, g, t); n = np.linalg.norm(F); fresh = False
    for k in range(40):
        if n < 3e-14: break
        d = -Hi @ F; lam = 1.0
        while True:
            y, h = x + lam * d[:N] / D, g + lam * d[N:]; G = miss(y, h, t); m = np.linalg.norm(G)
            if m < n or lam < 1 / 16: break
            lam /= 2
        if not m < n:
            if fresh or n < 2e-13: break
            Hi = bordered(x); fresh = True; continue
        slow = m > 0.3 * n; x, g, F, n = y, h, G, m; fresh = False
        if slow and n > 2e-13: Hi = bordered(x); fresh = True
    return x, g, n, Hi
def show(tag, t, x, g):
    h = s.report(x); Y = s.unpack(x)[0][0, s.o[s.p]]
    print(f"{tag}: |g| {np.linalg.norm(g):.3e}  |R| {np.linalg.norm(s.res(x)):.3e}  t {t[0]:+.4e} {t[1]:+.4e}  Delta {h['Delta']:.8f}  A {abs(Y[0]):.5f}  h3 {abs(Y[1] / Y[0]):.4f}  {time.time() - t0:.0f} s", flush=True)
t = np.array([float(v) for v in kw.get("shift", "0,0").split(",")]); x, g, n, Hi = inner(t, z0 + V @ t / D, U.T @ R, bordered(z0)); Hi = bordered(x); show("start", t, x, g); print(f"   strong miss at the start {n:.1e}", flush=True); delta = float(kw.get("delta", 0.1))
for it in range(int(kw.get("it", 30))):
    if np.linalg.norm(g) < float(kw.get("tol", 1e-13)): break
    Mg = Hi[N:, N:]; dt = -np.linalg.solve(Mg, g); want = np.linalg.norm(dt)
    print(f"   dg/dt singular values {' '.join(f'{v:.2e}' for v in np.linalg.svd(Mg, compute_uv=False))}; the 2 by 2 Newton step is {want:.2e}, radius {delta:.1e}", flush=True)
    if want > delta: dt *= delta / want
    y, h, m, H2 = inner(t + dt, x + Hi[:N, N:] @ dt / D, g + Mg @ dt, Hi)
    if m < 1e-12 and np.linalg.norm(h) < np.linalg.norm(g):
        good = np.linalg.norm(h - g - Mg @ dt) < 0.25 * np.linalg.norm(Mg @ dt); t, x, g = t + dt, y, h; Hi = bordered(x); show(f"it {it}", t, x, g); delta = delta * 2 if good else delta
        if "out" in kw: np.savez(kw["out"], M=M, J=J, a=A, e=e, x=x)
    else:
        print(f"   it {it}: refused (inner miss {m:.1e}, |g| {np.linalg.norm(h):.3e})  {time.time() - t0:.0f} s", flush=True); delta = min(delta, np.linalg.norm(dt)) / 4
        if delta < 1e-9: break
show("end", t, x, g)
