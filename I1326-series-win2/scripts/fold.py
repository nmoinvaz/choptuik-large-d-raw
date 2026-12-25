"""fold.py STATE.npz [--out=PREFIX] [--mutate=planted]: is a minimum of |R| a fold in D? The two smallest singular values of the column-scaled Jacobian and |u.R|/|R|;
then D = 2 + 1/e is freed with the state's component along v held (v.(w - w0) = tau, w = scaled z), which is regular at a fold, and tau is stepped both ways"""
import sys, time
import numpy as np
from conv_v import ConvV
kw = dict((v[2:].split("=", 1) + [""])[:2] for v in sys.argv[1:] if v.startswith("--")); a = [v for v in sys.argv[1:] if not v.startswith("--")]
z = np.load(a[0]); M, J, A, e0 = int(z["M"]), int(z["J"]), float(z["a"]), float(z["e"]); z0 = z["x"]; t0 = time.time()
def S(e): return ConvV(M, J, A, e)
def dRde(x, e): h = 1e-6 * e; return (S(e + h).res(x) - S(e - h).res(x)) / (2 * h)
def show(tag, x, e):
    s = S(e); h = s.report(x); Y = s.unpack(x)[0][0, s.o[s.p]]
    print(f"   {tag}: D {2 + 1 / e:.6f}  Delta {h['Delta']:.8f}  A {abs(Y[0]):.5f}  h3 {abs(Y[1] / Y[0]):.4f}  |R| {np.linalg.norm(s.res(x)):.2e}  {time.time() - t0:.0f} s", flush=True)
R, Jm = S(e0).res(z0, True); D = np.linalg.norm(Jm, axis=0); D = np.maximum(D, 1e-8 * D.max()); U, sv, Vt = np.linalg.svd(Jm / D)
u, v = U[:, -1], Vt[-1]; del U, Vt
show("start", z0, e0)
print(f"singular values of the scaled Jacobian: largest {sv[0]:.3e}, three smallest {sv[-3]:.3e} {sv[-2]:.3e} {sv[-1]:.3e}; |u.R|/|R| {abs(u @ R) / np.linalg.norm(R):.6f}  {time.time() - t0:.0f} s", flush=True)
g = dRde(z0, e0); dD = -(u @ R) / (u @ g) * (-1 / e0 ** 2)          # dD/de = -1/e^2
print(f"linear forecast: D moves by {dD:+.3e} (u.R {u @ R:+.3e}, u.dR/dD {(u @ g) * (-e0 ** 2):+.3e})", flush=True)
def solve(x, e, tau, it=20, tol=1e-12):
    for k in range(it):
        s = S(e); R, Jm = s.res(x, True); p = v @ (D * (x - z0)) - tau; F = np.hypot(np.linalg.norm(R), p * 1e-6)
        if np.linalg.norm(R) < tol and abs(p) < 1e-8 * max(1, abs(tau)): return x, e, True
        g = dRde(x, e); H = np.zeros((len(R) + 1, len(x) + 1)); H[:len(R), :-1] = Jm / D; H[:len(R), -1] = g; H[-1, :-1] = v
        d = np.linalg.solve(H, -np.append(R, p)); lam = 1.0
        while True:
            y, f = x + lam * d[:-1] / D, e + lam * d[-1]; G = np.hypot(np.linalg.norm(S(f).res(y)), (v @ (D * (y - z0)) - tau) * 1e-6)
            if G < (1 - 0.1 * lam) * F or lam < 1 / 256: break
            lam /= 2
        print(f"      it {k}: |R| {np.linalg.norm(S(f).res(y)):.2e}  D {2 + 1 / f:.6f}  damping {lam:.3g}  {time.time() - t0:.0f} s", flush=True)
        if not G < F: return x, e, np.linalg.norm(S(e).res(x)) < 10 * tol
        x, e = y, f
        if abs(2 + 1 / e - (2 + 1 / e0)) > 5: print("D ran off by more than 5", flush=True); return x, e, False
    return x, e, np.linalg.norm(S(e).res(x)) < tol
x, e, ok = solve(z0, e0, 0.0); show("pinned at tau = 0" + ("" if ok else " (not solved)"), x, e)
if not ok: sys.exit(1)
if "out" in kw: np.savez(f"{kw['out']}_tau0.npz", M=M, J=J, a=A, e=e, x=x)
base = np.linalg.norm(D * x); tau = float(kw.get("tau", 1e-4)) * base
for sign in (1, -1):
    xs, es, t = x, e, tau * sign
    for n in range(3):
        y, f, ok = solve(xs, es, t)
        show(f"tau {t:+.3e}" + ("" if ok else " (not solved)"), y, f)
        if not ok: break
        if "out" in kw: np.savez(f"{kw['out']}_tau{sign:+d}_{n}.npz", M=M, J=J, a=A, e=f, x=y)
        moved = abs(2 + 1 / f - (2 + 1 / es)); xs, es = y, f; t *= 4 if moved < 0.05 else 2
