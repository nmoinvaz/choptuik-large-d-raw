"""lsgrid.py STATE.npz --half=H1,H2 [--n=7] [--out=PREFIX]: ls.py's reduced map g(t1, t2) on an n by n grid about the state, its winding number round
the edge and the cells where both components change sign. ls.py: Lyapunov-Schmidt on the two weak directions of the series system. With U, V the left and right vectors of the two
smallest singular values of the column-scaled Jacobian at the start, solve R(z) = U g, V^T D (z - z0) = t for z and g at each t (a regular system), then Newton
with a trust radius on g(t) = 0 in the two numbers t"""
import sys, time
import numpy as np
from conv_v import ConvV
kw = dict((v[2:].split("=", 1) + [""])[:2] for v in sys.argv[1:] if v.startswith("--")); a = [v for v in sys.argv[1:] if not v.startswith("--")]
z = np.load(a[0]); M, J, A, e = int(z["M"]), int(z["J"]), float(z["a"]), float(z["e"]); z0 = z["x"]; s = ConvV(M, J, A, e); N = len(z0); t0 = time.time()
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
H = [float(v) for v in kw["half"].split(",")]; n = int(kw.get("n", 7)); ax = [np.linspace(-H[0], H[0], n), np.linspace(-H[1], H[1], n)]
x0, g0, m0, Hi0 = inner(np.zeros(2), z0, U.T @ R, bordered(z0)); Hi0 = bordered(x0)
done = {}; order = sorted(((i, j) for i in range(n) for j in range(n)), key=lambda p: (max(abs(p[0] - n // 2), abs(p[1] - n // 2)), np.arctan2(p[1] - n // 2, p[0] - n // 2)))
cache = {(n // 2, n // 2): Hi0}
for i, j in order:
    t = np.array([ax[0][i], ax[1][j]])
    if (i, j) == (n // 2, n // 2): done[i, j] = (x0, g0, m0, t)
    else:
        near = min(done, key=lambda p: (abs(p[0] - i) + abs(p[1] - j))); xn, gn, _, tn = done[near]
        Hi = cache.get(near);
        if Hi is None: Hi = bordered(xn)
        dt = t - tn; x, g, m, Hi = inner(t, xn + Hi[:N, N:] @ dt / D, gn + Hi[N:, N:] @ dt, Hi); done[i, j] = (x, g, m, t); cache[i, j] = Hi
        while len(cache) > 4: cache.pop(next(iter(cache)))
    x, g, m, t = done[i, j]; h = s.report(x); Y = s.unpack(x)[0][0, s.o[s.p]]
    print(f"point {i} {j}: t {t[0]:+.3f} {t[1]:+.3f}  g {g[0]:+.3e} {g[1]:+.3e}  strong miss {m:.1e}  Delta {h['Delta']:.8f}  A {abs(Y[0]):.5f}  h3 {abs(Y[1] / Y[0]):.4f}  {time.time() - t0:.0f} s", flush=True)
    if "out" in kw: np.savez(f"{kw['out']}_{i}_{j}.npz", M=M, J=J, a=A, e=e, x=x, g=g, miss=m, t=t)
edge = [(i, 0) for i in range(n)] + [(n - 1, j) for j in range(1, n)] + [(i, n - 1) for i in range(n - 2, -1, -1)] + [(0, j) for j in range(n - 2, -1, -1)]
ang = [np.arctan2(done[p][1][1], done[p][1][0]) for p in edge]; step = np.angle(np.exp(1j * np.diff(ang))); bad = max(done[p][2] for p in done)
print(f"winding of g round the edge {step.sum() / (2 * np.pi):+.3f}, largest turn between edge points {np.abs(step).max():.2f} rad; largest strong miss on the grid {bad:.1e}; points with miss above 1e-13: {sum(done[p][2] > 1e-13 for p in done)}")
As = [abs(s.unpack(done[p][0])[0][0, s.o[s.p]][0]) for p in done]; Ds = [2 * np.pi / done[p][0][s.n] for p in done]
print(f"the grid covers A {min(As):.4f} to {max(As):.4f}, Delta {min(Ds):.6f} to {max(Ds):.6f}")
for i in range(n - 1):
    for j in range(n - 1):
        c = np.array([done[i + a, j + b][1] for a in (0, 1) for b in (0, 1)])
        if (c[:, 0].min() < 0 < c[:, 0].max()) and (c[:, 1].min() < 0 < c[:, 1].max()): print(f"cell {i} {j}: both components change sign; centre t {(ax[0][i] + ax[0][i + 1]) / 2:+.3f} {(ax[1][j] + ax[1][j + 1]) / 2:+.3f}")
